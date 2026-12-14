from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
import requests

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

@tool
def get_weather(city: str) -> str:
    """Takes a city name and gives the weather."""
    url = f"https://wttr.in/{city}?format=3"
    res = requests.get(url=url, timeout=10)
    return res.text.strip()

tools = [get_weather]
tools_by_name = {t.name: t for t in tools}
llm_with_tools = llm.bind_tools(tools)

messages = [
    SystemMessage(
        content="You are a polite and helpful weather assistant. Give the weather of the asked city."
    )
]

while True:
    user_input = input(">>> ")
    if user_input.lower() in {"exit", "quit"}:
        break

    messages.append(HumanMessage(content=user_input))

    for _ in range(3):
        res = llm_with_tools.invoke(messages)
        messages.append(res)

        if not res.tool_calls:
            break

        for call in res.tool_calls:
            print("Calling", call["name"], call["args"])
            tool_msg = tools_by_name[call["name"]].invoke(call)
            messages.append(tool_msg)

    print(res.content)
