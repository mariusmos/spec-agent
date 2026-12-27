from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv()


@tool
def read_spec(filename: str) -> str:
    """Read a specification file from the current folder."""
    print(f">>> Python is running read_spec({filename!r})")
    path = Path(filename).resolve()
    if path.parent != Path.cwd() or path.suffix != ".md":
        return "Error: only .md files in the current folder are allowed."
    return path.read_text(encoding="utf-8") if path.exists() else "Error: file not found."


agent = create_agent(
    model="anthropic:claude-haiku-5-5",
    tools=[read_spec],
    system_prompt="You review specifications. List ambiguous and contradictory rules, citing rule IDs.",
)

if __name__ == "__main__":
    result = agent.invoke({"messages": [{"role": "user", "content": "Review spec.md"}]})
    for message in result["messages"]:
        message.pretty_print()