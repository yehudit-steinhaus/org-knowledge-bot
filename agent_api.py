"""גרסה 1: API רגיל. את לולאת הסוכן כותבים לבד."""
import json
import sys

from openai import OpenAI

import config
from search_tool import INSTRUCTIONS, QUESTION, search

# 1. מתארים למודל את ה-Tool
TOOLS = [{
    "type": "function",
    "function": {
        "name": "search_docs",
        "description": "מחפש קטעים רלוונטיים במסמכי המוסד.",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "מה לחפש"}},
            "required": ["query"],
        },
    },
}]


# 2. מריצים את ה-Tool שהמודל ביקש, ומטפלים בשגיאות
def run_tool(call):
    try:
        if call.function.name != "search_docs":
            raise ValueError(f"אין Tool בשם {call.function.name}")
        result = search(json.loads(call.function.arguments)["query"])
    except Exception as error:  # לא מפילים את הלולאה, מחזירים את השגיאה למודל
        result = f"שגיאה: {error}"
    return {"role": "tool", "tool_call_id": call.id, "content": result}


# 3. לולאת הסוכן
def ask(question):
    client = OpenAI()
    messages = [
        {"role": "system", "content": INSTRUCTIONS},
        {"role": "user", "content": question},
    ]
    for _ in range(10):
        response = client.chat.completions.create(
            model=config.LLM_MODEL, temperature=0, tools=TOOLS, messages=messages
        )
        message = response.choices[0].message
        if not message.tool_calls:  # המודל לא ביקש Tool, כלומר זו התשובה
            return message.content
        messages.append(message)
        messages.extend(run_tool(call) for call in message.tool_calls)
    return "הסוכן נעצר: יותר מדי סיבובים."


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(ask(" ".join(sys.argv[1:]) or QUESTION))
