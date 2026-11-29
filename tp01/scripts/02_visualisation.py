"""TP01 - Onde temporelle, spectre et spectrogramme des deux enregistrements."""
from pathlib import Path

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

from utils import load_audio_mono

FIGURES = Path("tp01/figures")
FIGURES.mkdir(parents=True, exist_ok=True)


def plot_audio_analysis(y, sr, label, sortie):
    t = np.arange(len(y)) / sr
    window = np.hanning(len(y))
    Y = np.fft.rfft(y * window)
    freqs = np.fft.rfftfreq(len(y), d=1 / sr)
    amp_db = 20 * np.log10(2 * np.abs(Y) / (np.sum(window) + 1e-12) + 1e-12)

    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=256))
    S_db = librosa.amplitude_to_db(S, ref=np.max)

    fig, axes = plt.subplots(3, 1, figsize=(12, 10))
    axes[0].plot(t, y, linewidth=0.7)
    axes[0].set_title(f"{label} - onde temporelle")
    axes[0].set_xlabel("Temps (s)")
    axes[0].set_ylabel("Amplitude")
    axes[0].grid(True)

    axes[1].plot(freqs, amp_db, linewidth=0.7)
    axes[1].set_xlim(0, sr / 2)
    axes[1].set_title("Spectre d'amplitude")
    axes[1].set_xlabel("Fréquence (Hz)")
    axes[1].set_ylabel("Amplitude (dB)")
    axes[1].grid(True)

    img = librosa.display.specshow(S_db, sr=sr, hop_length=256,
                                   x_axis="time", y_axis="hz", ax=axes[2])
    axes[2].set_title("Spectrogramme (dB)")
    fig.colorbar(img, ax=axes[2], format="%+2.0f dB")

    plt.tight_layout()
    fig.savefig(sortie, dpi=150)
    plt.close(fig)
    print("Figure enregistrée :", sortie)


y_tel, sr_tel = load_audio_mono("tp01/audio/record_tel.wav")
y_pc, sr_pc = load_audio_mono("tp01/audio/record_pc.wav")

plot_audio_analysis(y_tel, sr_tel, "Téléphone", FIGURES / "analyse_tel.png")
plot_audio_analysis(y_pc, sr_pc, "PC", FIGURES / "analyse_pc.png")