"""Genera la narración del video 1 de Apetini, una línea por archivo, con las voces de Edge."""
import asyncio
from pathlib import Path
import edge_tts

LINEAS = [
    "Viernes, siete de la noche. Tienes la mejor comida de Santiago... y nadie lo sabe.",
    "La gente busca dónde comer, no encuentra tu menú ni tus precios, y se va al lugar de siempre.",
    "Y tu tarjeta de sellos de papel termina perdida en una cartera.",
    "Con Apetini, tu menú con fotos y precios, tu ubicación y tus sellos están en una sola app.",
    "Te encuentran por presupuesto, vuelven por los sellos, y tú cambias tu menú cuando quieras.",
    "Misma cocina. Misma gente. Más clientes.",
    "¿Tienes un local? Comenta Apetini y te mostramos la demo.",
]
VOCES = ["es-MX-JorgeNeural", "es-MX-DaliaNeural"]
OUT = Path("out/apetini"); OUT.mkdir(parents=True, exist_ok=True)

async def main():
    for v in VOCES:
        for i, t in enumerate(LINEAS, 1):
            await edge_tts.Communicate(t, v, rate="+5%").save(str(OUT / f"{v}_{i}.mp3"))
            print(v, i)

asyncio.run(main())
