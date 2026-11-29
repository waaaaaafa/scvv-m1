"""TTS hors-ligne avec pyttsx3 (voix SAPI5 de Windows)."""
from pathlib import Path

import pyttsx3

TEXTE = "Bonjour, ceci est un test de synthèse vocale avec pyttsx3."
SORTIE = Path("travail_domicile/audio/generated/pyttsx3_output.wav")
SORTIE.parent.mkdir(parents=True, exist_ok=True)

moteur = pyttsx3.init()

# Sélection d'une voix française parmi les voix installées
for voix in moteur.getProperty("voices"):
    if "french" in voix.name.lower() or "fr" in voix.id.lower():
        moteur.setProperty("voice", voix.id)
        break

moteur.setProperty("rate", 160)
moteur.save_to_file(TEXTE, str(SORTIE))
moteur.runAndWait()
print("Audio generated successfully!")