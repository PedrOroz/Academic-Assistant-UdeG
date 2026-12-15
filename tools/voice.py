"""Voz — después del MVP. No implementar todavía.

Decisión del 10 de diciembre de 2026: primero el loop mínimo de
texto con Bedrock, Gmail/Drive y el RAG. Cuando eso funcione, la voz
se suma con Amazon Polly (texto a voz) y Amazon Transcribe
(voz a texto). Estas funciones existen solo para dejar el punto de
integración marcado y evitar que la voz se cuele antes de tiempo.
"""


def speak(_text: str):
    raise NotImplementedError("Voz después del MVP: usar Amazon Polly (texto a voz).")


def listen(_audio):
    raise NotImplementedError("Voz después del MVP: usar Amazon Transcribe (voz a texto).")
