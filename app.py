import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="HOKM CLUB API", version="0.1.0")
app.mount("/webapp", StaticFiles(directory="webapp", html=True), name="webapp")

@app.get("/")
async def home():
    return {"name": "HOKM CLUB", "status": "starter", "webapp": "/webapp/"}

@app.get("/health")
async def health():
    return {"ok": True}

# TODO production:
# - Validate Telegram.WebApp.initData signature on every authenticated request.
# - Use WebSockets for realtime play.
# - Store authoritative game state in Redis/PostgreSQL.
# - Never trust card, turn, score or wallet values sent by the client.
