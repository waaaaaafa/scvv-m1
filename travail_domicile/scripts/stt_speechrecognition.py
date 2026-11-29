"""STT en ligne : micro puis reconnaissance via l'API Google."""
from pathlib import Path

import speech_recognition as sr

SORTIE = Path("travail_domicile/audio/recordings/recording.wav")
SORTIE.parent.mkdir(parents=True, exist_ok=True)

reconnaisseur = sr.Recognizer()

with sr.Microphone() as source:
    reconnaisseur.adjust_for_ambient_noise(source, duration=1)
    print("Speak in French...")
    audio = reconnaisseur.listen(source, timeout=10, phrase_time_limit=8)

print("Processing audio...")
try:
    texte = reconnaisseur.recognize_google(audio, language="fr-FR")
    print("Recognized text:", texte)
except sr.UnknownValueError:
    print("Speech was not understood.")
except sr.RequestError as erreur:
    print("Service unavailable:", erreur)

SORTIE.write_bytes(audio.get_wav_data())
print("Recording saved successfully!")