"""STT hors-ligne avec faster-whisper (modèle tiny, CPU, int8)."""
import sys
from pathlib import Path

from faster_whisper import WhisperModel

audio = Path(sys.argv[1] if len(sys.argv) > 1
             else "travail_domicile/audio/recordings/recording.wav")

modele = WhisperModel("tiny", device="cpu", compute_type="int8")

segments, info = modele.transcribe(str(audio), beam_size=5)
print(f"Detected language: {info.language} ({info.language_probability:.2f})")

texte = " ".join(segment.text.strip() for segment in segments)
print("Recognized text:", texte)