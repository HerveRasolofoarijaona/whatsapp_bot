"""
Script principal pour utiliser le bot WhatsApp
"""

from whatsapp_bot import WhatsAppBot
from config import CONTACTS, MESSAGES_TYPES


def exemple_simple():
    """Exemple d'envoi simple"""
    bot = WhatsAppBot()
    
    if bot.attendre_chargement():
        # Envoyer à un contact par son nom
        bot.envoyer_message_nom("Nom du Contact", "Bonjour ! 👋")
        
    bot.fermer()


def exemple_multiple():
    """Exemple d'envoi multiple"""
    bot = WhatsAppBot()
    
    if bot.attendre_chargement():
        destinataires = [
            {
                'contact': 'Contact1',
                'message': 'Message pour contact 1'
            },
            {
                'contact': '33612345678',
                'message': 'Message par numéro'
            },
        ]
        
        bot.envoyer_messages_multiples(destinataires)
        
    bot.fermer()


def exemple_avec_config():
    """Exemple utilisant la configuration"""
    bot = WhatsAppBot()
    
    if bot.attendre_chargement():
        # Utiliser les contacts de config.py
        numero = CONTACTS.get("ami1")
        message = MESSAGES_TYPES.get("bonjour")
        
        if numero and message:
            bot.envoyer_message_numero(numero, message)
        
    bot.fermer()


def menu_interactif():
    """Menu interactif pour utiliser le bot"""
    print("\n" + "="*50)
    print("🤖 BOT WHATSAPP - MENU PRINCIPAL")
    print("="*50)
    print("\n1. Envoyer un message simple")
    print("2. Envoyer des messages multiples")
    print("3. Utiliser la configuration")
    print("4. Quitter")
    
    choix = input("\n👉 Votre choix (1-4): ")
    
    if choix == "1":
        exemple_simple()
    elif choix == "2":
        exemple_multiple()
    elif choix == "3":
        exemple_avec_config()
    elif choix == "4":
        print("👋 Au revoir!")
    else:
        print("❌ Choix invalide!")


if __name__ == "__main__":
    menu_interactif()