import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.prompts import SYSTEM_INSTRUCTION

load_dotenv()

def gemini_explain_and_ask(triage_text: str, user_text: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "⚠️ Gemini no está configurado (falta GEMINI_API_KEY)."

    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    prompt = f"""
Contexto del usuario: {user_text}

Resultado del triage (reglas):
{triage_text}

Tarea:
1) Explica brevemente qué podría significar (sin asegurar diagnóstico).
2) Haz 2 a 4 preguntas concretas para continuar el diagnóstico inicial.
3) Si el triage sugiere riesgo, recalca la recomendación de seguridad.
Devuelve en español con viñetas.
"""

    try:
        client = genai.Client(api_key=api_key)
        resp = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.4,
                max_output_tokens=300,
            ),
        )
        return resp.text or "⚠️ Gemini no devolvió texto."
    except Exception as e:
        msg = str(e)
        if "429" in msg or "RESOURCE_EXHAUSTED" in msg or "quota" in msg.lower():
            return (
                "⚠️ Gemini no está disponible ahora (cuota/límite agotado).\n"
                "Continuaré solo con el diagnóstico por reglas."
            )
        if "404" in msg:
            return (
                "⚠️ Gemini: modelo no disponible con esta configuración.\n"
                "Revisa GEMINI_MODEL en .env (ej: gemini-2.0-flash)."
            )
        return f"⚠️ Gemini falló: {e}"
