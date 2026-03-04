from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List, Tuple

from pydantic_ai import Agent, RunContext


SYSTEM_PROMPT = "Du bist ein hilfreicher technischer Assistent."


@dataclass
class ChatDependencies:
    """
    Placeholder für zukünftige Abhängigkeiten.

    Aktuell wird keine externe Ressource benötigt, aber die Struktur erlaubt dir,
    später z.B. Datenbank- oder API-Clients typsicher zu ergänzen.
    """


_agent: Agent[ChatDependencies, str] | None = None


def get_agent() -> Agent[ChatDependencies, str]:
    """Erzeugt den Agenten lazy beim ersten Zugriff."""
    global _agent
    if _agent is not None:
        return _agent

    current_agent = Agent[ChatDependencies, str](
        "openai:gpt-5-mini",
        deps_type=ChatDependencies,
        instructions=SYSTEM_PROMPT,
    )

    @current_agent.tool
    async def get_current_time(ctx: RunContext[ChatDependencies]) -> str:
        """Gibt die aktuelle lokale Zeit als formatierten String zurück."""
        now = datetime.now()
        return now.strftime("%Y-%m-%d %H:%M:%S")

    _agent = current_agent
    return current_agent


HistoryItem = Dict[str, str]


async def chat_with_agent(
    prompt: str, history: List[HistoryItem] | None = None
) -> Tuple[str, List[HistoryItem]]:
    """
    Führt einen einzelnen Chat-Turn mit dem Agenten aus.

    :param prompt: Aktuelle Nutzereingabe.
    :param history: Bisheriger Chatverlauf im Format
        [{'role': 'user'|'assistant', 'content': '<nachricht>'}, ...].
    :return: Tuple aus Antwort-Text und aktualisiertem Verlauf.
    """
    if history is None:
        history = []

    try:
        # Für den Anfang verwenden wir nur den aktuellen Prompt.
        # Die History wird aktuell nur für die UI gepflegt.
        deps = ChatDependencies()
        agent = get_agent()
        result = await agent.run(prompt, deps=deps)
        answer: str = result.output

        new_history = history + [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": answer},
        ]
        return answer, new_history
    except Exception:
        error_message = (
            "Entschuldigung, es gab ein Problem bei der Kommunikation mit dem Modell. "
            "Bitte versuche es später erneut."
        )
        new_history = history + [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": error_message},
        ]
        return error_message, new_history

