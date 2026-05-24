from fastapi import FastAPI
from api.routes import extraction, chat, notification

app = FastAPI(title="DinoInsure Agents Service")

app.include_router(extraction.router, prefix="/api")
app.include_router(chat.router, prefix="/api")
app.include_router(notification.router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok", "service": "agents"}