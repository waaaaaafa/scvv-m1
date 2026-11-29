# SCVV - Master 1 GSI

Université Akli Mohand Oulhadj - Bouira | Département d'Informatique
Encadrant : Dr. Gherbi Houcine | Année universitaire 2026-2027
Réalisé par : Haboul Ithar et Chaouche Wafaa

## Contenu

| Dossier | Description |
|---|---|
| [`travail_domicile/`](travail_domicile) | Étude et implémentation du TTS et du STT avec Python |
| [`tp01/`](tp01) | TP 01 : production, perception et numérisation de la parole |

## Travail à domicile : TTS et STT

| Script | Bibliothèque | Type |
|---|---|---|
| [`tts_pyttsx3.py`](travail_domicile/scripts/tts_pyttsx3.py) | pyttsx3 | TTS hors-ligne |
| [`tts_gtts.py`](travail_domicile/scripts/tts_gtts.py) | gTTS | TTS en ligne |
| [`tts_edge.py`](travail_domicile/scripts/tts_edge.py) | edge-tts | TTS neuronal |
| [`stt_speechrecognition.py`](travail_domicile/scripts/stt_speechrecognition.py) | SpeechRecognition | STT en ligne |
| [`stt_vosk.py`](travail_domicile/scripts/stt_vosk.py) | Vosk | STT hors-ligne |
| [`stt_faster_whisper.py`](travail_domicile/scripts/stt_faster_whisper.py) | faster-whisper | STT hors-ligne |

Rapport : [`travail_domicile/rapport/`](travail_domicile/rapport)

## Installation

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Exécution

Depuis la racine du dépôt :

```
python travail_domicile/scripts/tts_gtts.py
```

Le modèle Vosk (`vosk-model-small-fr-0.22`) est à télécharger sur
https://alphacephei.com/vosk/models et à placer dans `travail_domicile/models/`.

## Environnement

Windows 11, Python 3.11.