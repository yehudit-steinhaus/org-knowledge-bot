"""גרסה 2: OpenAI Agents SDK. לולאת הסוכן כבר מוכנה."""
import sys

from agents import Agent, ModelSettings, Runner, function_tool, set_tracing_disabled

import config
from search_tool import INSTRUCTIONS, QUESTION, search

set_tracing_disabled(True)  # לא לשלוח תיעוד של השיחות ל-OpenAI


@function_tool
def search_docs(query: str) -> str:
    """מחפש קטעים רלוונטיים במסמכי המוסד."""
    return search(query)


agent = Agent(
    name="netivot",
    model=config.LLM_MODEL,
    model_settings=ModelSettings(temperature=0),
    instructions=INSTRUCTIONS,
    tools=[search_docs],
)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    question = " ".join(sys.argv[1:]) or QUESTION
    print(Runner.run_sync(agent, question, max_turns=10).final_output)
