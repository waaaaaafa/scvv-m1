"""TTS neuronal avec edge-tts (voix neuronales Microsoft, accès en ligne)."""
import asyncio
from pathlib import Path

import edge_tts

TEXTE = "Bonjour, ceci est un test de synthèse vocale neuronale avec edge-tts."
VOIX = "fr-FR-DeniseNeural"
SORTIE = Path("travail_domicile/audio/generated/edge_tts_output.mp3")
SORTIE.parent.mkdir(parents=True, exist_ok=True)


async def generer():
    communication = edge_tts.Communicate(TEXTE, VOIX)
    await communication.save(str(SORTIE))


asyncio.run(generer())
print("Neural speech generated successfully!")