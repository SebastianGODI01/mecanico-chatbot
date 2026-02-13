from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.triage import simple_triage
from app.memory import get_history, add_message, clear_history
from app.llm_client import gemini_explain_and_ask


app = FastAPI(title="Asistente Mecánico - Diagnóstico Inicial")

# Static files y templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/history")
def api_history():
    return {"messages": get_history()}


@app.post("/api/chat")
async def api_chat(payload: dict):
    user_text = (payload.get("message") or "").strip()
    if not user_text:
        return JSONResponse(
            {"reply": "Escribe el síntoma o lo que está pasando con el auto."},
            status_code=400
        )

    # Guardar mensaje del usuario
    add_message("user", user_text)

    # 1) Primero: reglas (triage)
    triage_reply = simple_triage(user_text)

    # 2) Router: si es urgente, NO usar Gemini
    if "🔴" in triage_reply:
        final_reply = triage_reply
    else:
        # 3) Gemini complementa: explica + pregunta
        gemini_reply = gemini_explain_and_ask(triage_reply, user_text)
        final_reply = f"{triage_reply}\n\n—\n\n📌 Asistente (Gemini):\n{gemini_reply}"

    # Guardar respuesta final
    add_message("assistant", final_reply)

    return {"reply": final_reply}


@app.post("/api/clear")
def api_clear():
    clear_history()
    return {"ok": True}
