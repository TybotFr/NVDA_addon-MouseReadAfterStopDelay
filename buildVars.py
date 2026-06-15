# -*- coding: UTF-8 -*-

# Configuration du build pour l'add-on NVDA
# Ce fichier centralise les informations. Ne modifiez plus sconstruct ou manifest.ini.

addon_info = {
    # Nom interne de l'add-on (pas d'espaces ni de caractères spéciaux)
    "addon_name": "mouseReadAfterStopDelay",
    
    # Résumé affiché à l'utilisateur dans le gestionnaire d'add-ons
    "addon_summary": " Lecture du contenu sous le pointeur après un arrêt",
    
    # Description complète
    "addon_description": "Énonce le contenu sous le pointeur de la souris uniquement après un temps d'arrêt. Le délai est réglable dans les paramètres de NVDA.",
    
    # Version de votre add-on
    "addon_version": "2026.06.3",
    
    # Auteur(s)
    "addon_author": "Thibaud NÉDEY - Tybot.Fr <contact@tybot.fr>",
    
    # URL de votre site ou du dépôt GitHub
    "addon_url": "https://github.com/TybotFr/NVDA_addon-MouseReadAfterStopDelay",
    
    # Versions de NVDA prises en charge
    "addon_minimumNVDAVersion": "2026.1.0",
    "addon_lastTestedNVDAVersion": "2026.1.1",
    
    # Canal de mise à jour (laisser sur None pour l'instant)
    "addon_updateChannel": None,

    # CORRECTION : Ajout du changelog requis pour la génération du manifest
    "addon_changelog": "changelog.md",

    # CORRECTION : Déclaration du fichier de documentation pour le bouton d'aide de NVDA
    "addon_docFileName": "readme.html",
}

import os.path

# Fichiers sources en Python
pythonSources = [os.path.join("addon", "globalPlugins", "*.py")]

# Fichiers contenant des chaînes de caractères traduisibles
i18nSources = pythonSources + ["buildVars.py"]

# Fichiers à ignorer
excludedFiles = []

# --- CONFIGURATION INTERNATIONALE ET TRADUCTIONS ---
# Configuration en français comme langue de base
baseLanguage = "fr"

# Liste des langues additionnelles (laisser vide)
availableLanguages = []

# --- DICTIONNAIRES, TABLES ET EXTENSIONS ---
brailleTables = []
symbolDictionaries = []
speechDictionaries = []

# Extensions pour le convertisseur Markdown en HTML (exigé à la ligne 123)
markdownExtensions = []