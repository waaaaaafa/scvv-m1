"""Fonctions communes du TP01."""
import numpy as np
import soundfile as sf


def load_audio_mono(filename):
    """Charge un WAV, le convertit en mono float32 et affiche ses métadonnées."""
    info = sf.info(filename)
    audio, sr = sf.read(filename)
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)
    audio = np.asarray(audio, dtype=np.float32)
    if len(audio) == 0:
        raise ValueError(f"Fichier audio vide : {filename}")

    print(f"Fichier   : {filename}")
    print(f"Format    : {info.format} / {info.subtype}")
    print(f"Fréquence : {sr} Hz")
    print(f"Canaux    : {info.channels}")
    print(f"Durée     : {len(audio) / sr:.2f} s")
    print(f"Amplitude maximale : {np.max(np.abs(audio)):.4f}")
    print(f"Fréquence de Nyquist : {sr / 2:.0f} Hz")
    print("-" * 40)
    return audio, sr