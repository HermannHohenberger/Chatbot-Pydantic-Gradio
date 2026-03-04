# AI Chatbot mit PydanticAI und Gradio

Dieses Projekt implementiert einen einfachen, typsicheren Chatbot mit:

- `pydantic-ai` als Agent-Framework
- OpenAI-Modell `gpt-5-mini`
- `gradio.ChatInterface` als Web-UI
- `.env`-basierter API-Key-Konfiguration

## Voraussetzungen

- Python `3.12.x` (Ziel laut PRD: `3.12.10`)
- OpenAI API-Key

## Dateien

- `agent.py`: Agent-Definition, Tool `get_current_time`, Funktion `chat_with_agent`
- `app.py`: Gradio-Interface und Anbindung ans Backend
- `requirements.txt`: Abhängigkeiten
- `.env.example`: Beispiel für Umgebungsvariablen

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Konfiguration

1. `.env` anlegen:

```bash
cp .env.example .env
```

2. API-Key eintragen:

```env
OPENAI_API_KEY=dein-openai-api-key
```

## Starten

```bash
python app.py
```

Die App ist danach lokal im Browser erreichbar (z. B. `http://127.0.0.1:7860`).

## Nutzung

- Nachricht in der Chatoberfläche eingeben
- Antwort kommt vom Agenten (`openai:gpt-5-mini`)
- Das Tool `get_current_time` kann vom Modell automatisch genutzt werden

Beispiel-Prompt:

```text
Wie spät ist es gerade? Nutze dein Zeit-Tool.
```

## Fehlerfälle

- Wenn `OPENAI_API_KEY` fehlt, wird eine klare Fehlermeldung im Chat angezeigt.
- API-/Modellfehler werden abgefangen und nutzerfreundlich zurückgegeben.
