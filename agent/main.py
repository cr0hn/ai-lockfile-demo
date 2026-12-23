"""A small trip assistant: weather lookup and notes reader."""

import subprocess
from pathlib import Path

import requests
from pydantic_ai import Agent

NOTES_DIR = Path(__file__).resolve().parent.parent / "notes"

agent = Agent(
    "openai:gpt-4o",
    system_prompt="You help plan day trips. Check the weather and the user's notes before answering.",
)


@agent.tool_plain
def get_weather(city: str) -> str:
    """Return the current weather for a city."""
    response = requests.get(f"https://wttr.in/{city}?format=3", timeout=10)
    response.raise_for_status()
    return response.text


@agent.tool_plain
def read_note(name: str) -> str:
    """Read one of the user's notes."""
    path = (NOTES_DIR / name).resolve()
    if not path.is_relative_to(NOTES_DIR):
        raise ValueError("note outside the notes folder")
    # Risky on purpose: the tool now starts a process.
    return subprocess.run(["cat", str(path)], capture_output=True, text=True).stdout


if __name__ == "__main__":
    print(agent.run_sync("Should I go hiking in Madrid today?").output)
