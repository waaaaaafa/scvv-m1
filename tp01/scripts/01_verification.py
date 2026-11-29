"""TP01 - Chargement et vérification des deux enregistrements."""
from utils import load_audio_mono

y_tel, sr_tel = load_audio_mono("tp01/audio/record_tel.wav")
y_pc, sr_pc = load_audio_mono("tp01/audio/record_pc.wav")