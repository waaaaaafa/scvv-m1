"""TP01 - Rééchantillonnage à 8 kHz, quantification 8/4/2 bits et SNR."""
from pathlib import Path

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import soundfile as sf

from utils import load_audio_mono

AUDIO = Path("tp01/audio")
FIG = Path("tp01/figures")
SOURCES = {"tel": "record_tel.wav", "pc": "record_pc.wav"}


def quantize_uniform(signal, bits):
    x = np.clip(np.asarray(signal, dtype=float), -1.0, 1.0)
    scale = 2 ** (bits - 1)
    q = np.clip(np.round(x * scale), -scale, scale - 1)
    return q / scale


def measure_snr(orig, recon):
    noise = orig - recon
    ps, pn = np.mean(orig ** 2), np.mean(noise ** 2)
    return float("inf") if pn == 0 else 10 * np.log10(ps / pn)


def specgram(y, sr, ax, titre):
    S = librosa.amplitude_to_db(np.abs(librosa.stft(y, n_fft=1024, hop_length=256)), ref=np.max)
    librosa.display.specshow(S, sr=sr, hop_length=256, x_axis="time", y_axis="hz", ax=ax)
    ax.set_title(titre)


resultats = []
for nom, fichier in SOURCES.items():
    y, sr = load_audio_mono(AUDIO / fichier)

    # Rééchantillonnage à 8 kHz (librosa applique un filtre anti-repliement)
    y8 = librosa.resample(y, orig_sr=sr, target_sr=8000)
    sf.write(AUDIO / f"record_{nom}_8kHz.wav", y8, 8000, subtype="PCM_16")
    fig, axes = plt.subplots(2, 1, figsize=(10, 7))
    specgram(y, sr, axes[0], f"{nom} - avant ({sr} Hz)")
    specgram(y8, 8000, axes[1], f"{nom} - après (8000 Hz)")
    plt.tight_layout()
    fig.savefig(FIG / f"resampling_{nom}.png", dpi=150)
    plt.close(fig)

    # Quantification uniforme (fichiers stockés en PCM 16 bits : simulation)
    for bits in (8, 4, 2):
        yq = quantize_uniform(y, bits)
        sf.write(AUDIO / f"{nom}_quant_{bits}bits.wav", yq, sr, subtype="PCM_16")
        snr = measure_snr(y, yq)
        resultats.append((nom, sr, bits, snr))
        print(f"{nom} | {sr} Hz | {bits} bits | SNR = {snr:.2f} dB")

    # Erreur de quantification à 4 bits
    yq = quantize_uniform(y, 4)
    t = np.arange(len(y)) / sr
    fig, axes = plt.subplots(2, 1, figsize=(11, 6))
    axes[0].plot(t, y, label="Original", linewidth=0.8)
    axes[0].plot(t, yq, label="Quantifié (4 bits)", alpha=0.75, linewidth=0.8)
    axes[0].set_title(f"{nom} : original et quantifié")
    axes[0].legend()
    axes[0].grid(True)
    axes[1].plot(t, y - yq, linewidth=0.7)
    axes[1].set_title("Erreur de quantification (4 bits)")
    axes[1].set_xlabel("Temps (s)")
    axes[1].grid(True)
    plt.tight_layout()
    fig.savefig(FIG / f"erreur_quant_{nom}.png", dpi=150)
    plt.close(fig)

print("Terminé.")