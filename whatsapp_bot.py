"""
Module principal du bot WhatsApp
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import urllib.parse
from config import CHROME_PROFILE_DIR, TIMEOUT_CHARGEMENT, DELAI_ENTRE_MESSAGES


class WhatsAppBot:
    def __init__(self):
        """Initialise le bot WhatsApp"""
        print("🚀 Initialisation du navigateur Chrome...")
        options = webdriver.ChromeOptions()
        options.add_argument(f"--user-data-dir={CHROME_PROFILE_DIR}")
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.driver.get("https://web.whatsapp.com")
        print("📱 Veuillez scanner le QR code si nécessaire...")
        
    def attendre_chargement(self, timeout=TIMEOUT_CHARGEMENT):
        """Attend que WhatsApp Web soit chargé"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
                )
            )
            print("✅ WhatsApp Web chargé avec succès!")
            return True
        except:
            print("❌ Timeout: WhatsApp Web n'a pas chargé")
            return False
    
    def envoyer_message_numero(self, numero, message):
        """Envoie un message à un numéro de téléphone"""
        try:
            msg_encoded = urllib.parse.quote(message)
            url = f"https://web.whatsapp.com/send?phone={numero}&text={msg_encoded}"
            
            self.driver.get(url)
            time.sleep(3)
            
            zone_texte = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
                )
            )
            
            time.sleep(1)
            zone_texte.send_keys(Keys.ENTER)
            print(f"✅ Message envoyé à {numero}")
            time.sleep(DELAI_ENTRE_MESSAGES)
            return True
            
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            return False
    
    def envoyer_message_nom(self, nom_contact, message):
        """Envoie un message en cherchant par nom"""
        try:
            search_box = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
                )
            )
            search_box.click()
            time.sleep(1)
            search_box.clear()
            search_box.send_keys(nom_contact)
            time.sleep(2)
            
            contact = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, f'//span[@title="{nom_contact}"]')
                )
            )
            contact.click()
            time.sleep(1)
            
            zone_texte = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
                )
            )
            
            lignes = message.split('\n')
            for i, ligne in enumerate(lignes):
                zone_texte.send_keys(ligne)
                if i < len(lignes) - 1:
                    zone_texte.send_keys(Keys.SHIFT + Keys.ENTER)
            
            time.sleep(1)
            zone_texte.send_keys(Keys.ENTER)
            print(f"✅ Message envoyé à {nom_contact}")
            time.sleep(DELAI_ENTRE_MESSAGES)
            return True
            
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            return False
    
    def envoyer_messages_multiples(self, destinataires):
        """Envoie des messages à plusieurs destinataires"""
        total = len(destinataires)
        succes = 0
        
        for i, dest in enumerate(destinataires, 1):
            print(f"\n📤 [{i}/{total}] Envoi en cours...")
            contact = dest.get('contact')
            message = dest.get('message')
            
            if contact.isdigit():
                resultat = self.envoyer_message_numero(contact, message)
            else:
                resultat = self.envoyer_message_nom(contact, message)
            
            if resultat:
                succes += 1
        
        print(f"\n📊 Résultat: {succes}/{total} messages envoyés")
    
    def fermer(self):
        """Ferme le navigateur"""
        print("\n👋 Fermeture du navigateur...")
        self.driver.quit()