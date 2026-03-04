# PRD: AI Chatbot mit Pydantic AI & Gradio

## 1. Überblick
Erstelle eine Chatbot-Anwendung basierend auf Python 3.12.10. 
Das Ziel ist ein typsicherer, modularer Agent, der über ein Web-Interface erreichbar ist.

## 2. Tech Stack
- **Framework:** Pydantic AI (pydantic_ai) Hi
- **Modell:** OpenAI 'gpt-5-mini'
- **Frontend:** Gradio (gradio.ChatInterface)
- **Validierung:** Pydantic (v2)
- **Environment Management:** Verwendung von `.env` Dateien für API-Keys

## 3. Funktionale Anforderungen
### A. Backend (Pydantic AI Agent)
- Erstelle einen `Agent` mit dem Modell `openai:gpt-5-mini`.
- Nutze `RunContext` oder Dependency Injection, falls der Agent Zugriff auf externe Zustände benötigt.
- Implementiere eine asynchrone Funktion `chat_with_agent(prompt: str, history: list)`, die `agent.run()` aufruft.

### B. Dateistruktur
1. `requirement.txt`: Alle Abhängigkeiten (pydentic-ai, openai, gradio, python-dotenv).
2. `.env.example`: Vorlage für den API Key.
3. `agent.py`: Hier wird der Pydantic AI Agent definiert.
   - Der Agent soll ein System-Prompt erhalten (z.B. "Du bist ein hilfreicher technischer Assistent").
   - Implementiere ein einfaches Tool (z.B. `get_current_time`), um die Funtion-Calling-Fähigkeit zu demonstrieren.
   - Der Code muss vollständig async sein.
4. `app.py`: Die Gradio Benutzeroberfläche.
   - Importiere den Agenten aus `agent.py`.
   - Nutze `gr.ChatInterface` für eine saubere Chat-UI.
   - Die Kommunikation zwischen Gradio und Pydantic AI muss synchton erfolgen und Streaming unterstützen (falls Pydantic AI das nativ anbietet, sonst normale Response).

### C. Frontend (Gradio)
- Nutze `gr.ChatInterface`, um eine einfache, responsive Weboberfläche zu erzeugen.
- Das Interface muss die asynchrone Backend-Funktion korrekt anbinden.
- Zeige den Chatverlauf flüssig an.

## 4. Code-Struktur Vorgaben
- Trenne die Logik: Eine Datei `agent.py` für die Pydantic-AI Logik und `app.py` für das Gradio-Interface.
- Verwende Type-Hints konsequent (Python 3.12 Standard).
- Fehlerbehandlung: Fange API-Fehler von OpenAI sauber ab und gib eine nutzerfreundliche Nachricht im Gradio-Chat aus.

## 5. Sicherheit & Umgebung
- Lade den OpenAI API-Key über eine `.env` Datei (`OPENAI_API_KEY`).
- Keine Hardcodierung von Keys.

Bitte erstelle den vollständigen Code für alle Dateien.