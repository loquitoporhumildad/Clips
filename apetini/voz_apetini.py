"""Genera la narración del video 1 de Apetini, una línea por archivo, con las voces de Edge.
Versión 2: más rápida y con gancho al inicio, solo con Dalia."""
import asyncio
from pathlib import Path
import edge_tts

LINEAS = [
    "¿Tu comida es buenísima... pero el local sigue vacío? Te digo por qué.",
    "La gente busca dónde comer, no ve tu menú ni tus precios, ¡y se va al de siempre!",
    "¿Y tu tarjeta de sellos de papel? Perdida en una cartera.",
    "Con Apetini tienes tu menú con fotos y precios, tu ubicación y tus sellos en una sola app.",
    "Te encuentran por presupuesto, vuelven por los sellos, ¡y cambias tu menú cuando quieras!",
    "Misma cocina, misma gente, ¡más clientes!",
    "¿Tienes un local? ¡Comenta Apetini y te mostramos la demo!",
]
VOCES = ["es-MX-DaliaNeural"]
OUT = Path("out/apetini"); OUT.mkdir(parents=True, exist_ok=True)

async def main():
    for v in VOCES:
        for i, t in enumerate(LINEAS, 1):
            await edge_tts.Communicate(t, v, rate="+20%", pitch="+6Hz").save(str(OUT / f"{v}_v2_{i}.mp3"))
            print(v, i)

asyncio.run(main())
