"""TTS en ligne avec gTTS (service Google Text-to-Speech)."""
from pathlib import Path

from gtts import gTTS

TEXTE = "Bonjour, ceci est un test de synthèse vocale avec gTTS."
SORTIE = Path("travail_domicile/audio/generated/gtts_output.mp3")
SORTIE.parent.mkdir(parents=True, exist_ok=True)

tts = gTTS(text=TEXTE, lang="fr")
tts.save(str(SORTIE))
print("Audio generated successfully!")