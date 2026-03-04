from __future__ import annotations

import os
from typing import Any, Dict, List

import gradio as gr
from dotenv import load_dotenv

from agent import chat_with_agent


load_dotenv()

HistoryItem = Dict[str, str]


def normalize_history(history: Any) -> List[HistoryItem]:
    """Normalisiert unterschiedliche Gradio-History-Formate auf role/content."""
    normalized: List[HistoryItem] = []

    if not history:
        return normalized

    for item in history:
        if isinstance(item, dict):
            role = item.get("role")
            content = item.get("content")
            if role in {"user", "assistant"} and isinstance(content, str):
                normalized.append({"role": role, "content": content})
            continue

        if isinstance(item, (list, tuple)) and len(item) == 2:
            user_msg, assistant_msg = item
            if user_msg:
                normalized.append({"role": "user", "content": str(user_msg)})
            if assistant_msg:
                normalized.append({"role": "assistant", "content": str(assistant_msg)})

    return normalized


async def gradio_chat(message: str, history: Any) -> str:
    """Adapter zwischen Gradio ChatInterface und Pydantic-AI-Backend."""
    if not os.getenv("OPENAI_API_KEY"):
        return (
            "OPENAI_API_KEY ist nicht gesetzt. "
            "Bitte trage deinen Schlüssel in der `.env` ein."
        )

    normalized_history = normalize_history(history)
    answer, _ = await chat_with_agent(message, normalized_history)
    return answer


chat_ui = gr.ChatInterface(
    fn=gradio_chat,
    title="Pydantic AI Chatbot",
    description="Chatbot mit Pydantic AI (openai:gpt-5-mini) und Gradio.",
)


if __name__ == "__main__":
    chat_ui.launch()
