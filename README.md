# HOKM CLUB — starter project

A Persian-first Telegram Hokm game starter using:
- Python + FastAPI backend
- Telegram Bot API webhook/polling entry point
- Telegram Mini App frontend
- In-memory room/game state for the prototype

## What is included
- A Hokm card engine: deck, deal, legal-play validation, trick winner, hand scoring.
- A simple Mini App table UI scaffold.
- Telegram `/start` bot entry point with a Web App button.
- Clear TODOs for production multiplayer, persistence, authentication and ad delivery.

## Important
This is a development starter, not a production-ready gambling or cash-prize platform.
It does not take deposits or pay cash. Keep the first release free-to-play and use non-cash
advertising. Before adding paid competitions or prizes, obtain jurisdiction-specific legal advice.

## Run locally
1. Install Python 3.11+
2. `python -m venv .venv`
3. Activate the environment
4. `pip install -r requirements.txt`
5. Set `BOT_TOKEN` and `WEBAPP_URL` in environment variables.
6. `uvicorn app:app --reload`

For local UI preview, open `webapp/index.html` in a browser. Telegram WebApp features
are gracefully optional during local preview.

## Telegram setup
- Create a bot using BotFather and set `BOT_TOKEN`.
- Host the webapp over HTTPS and set `WEBAPP_URL`.
- Configure a webhook or use the included polling script.
- Do not share your bot token with anyone.

## Next development milestones
1. Replace in-memory rooms with Redis/PostgreSQL.
2. Add signed Telegram WebApp initData validation on the backend.
3. Add WebSocket events and authoritative server-side turn handling.
4. Add matchmaking, private invite links, reconnect handling and bot players.
5. Add admin dashboard and ad campaign management.
6. Add automated tests and deployment configuration.
