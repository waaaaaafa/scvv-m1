"""TP01 - Méthode B : enregistrement direct sur PC."""
from pathlib import Path

import sounddevice as sd
import soundfile as sf

SR_PC = 16000      # fréquence demandée (Hz)
DUREE = 5.0        # secondes
SORTIE = Path("tp01/audio/record_pc.wav")
SORTIE.parent.mkdir(parents=True, exist_ok=True)

print("Périphériques audio disponibles :")
print(sd.query_devices())
print("Enregistrement : parlez maintenant.")

audio = sd.rec(int(DUREE * SR_PC), samplerate=SR_PC, channels=1, dtype="float32")
sd.wait()
sf.write(str(SORTIE), audio.flatten(), SR_PC, subtype="PCM_16")
print("Fichier sauvegardé :", SORTIE)