"""STT hors-ligne avec Vosk (modèle français léger)."""
import json

import pyaudio
from vosk import KaldiRecognizer, Model, SetLogLevel

SetLogLevel(-1)
FREQUENCE = 16000
DUREE = 5
BLOC = 4000

modele = Model("travail_domicile/models/vosk-model-small-fr-0.22")
reconnaisseur = KaldiRecognizer(modele, FREQUENCE)

pa = pyaudio.PyAudio()
flux = pa.open(format=pyaudio.paInt16, channels=1, rate=FREQUENCE,
               input=True, frames_per_buffer=BLOC)

print("Speak in French...")
for _ in range(int(FREQUENCE / BLOC * DUREE)):
    reconnaisseur.AcceptWaveform(flux.read(BLOC, exception_on_overflow=False))

flux.stop_stream()
flux.close()
pa.terminate()

print("Processing audio...")
texte = json.loads(reconnaisseur.FinalResult())["text"]
print("Recognized text:", texte)