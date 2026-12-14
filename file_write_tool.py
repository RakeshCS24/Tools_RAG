from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

# Always save files in the same folder where this script lives (RAG_Tools)
BASE_DIR = Path(__file__).resolve().parent

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)


@tool
def write_file(filename: str, content: str) -> str:
    """Create a new file inside the RAG_Tools folder and write the provided content into it."""
    file_path = BASE_DIR / Path(filename).name
    file_path.write_text(content, encoding="utf-8")
    return f"Successfully created '{file_path.name}' inside '{BASE_DIR.name}' ({len(content)} characters)."


tools = [write_file]
tools_by_name = {t.name: t for t in tools}

llm_with_tools = llm.bind_tools(tools)

messages = [
    SystemMessage(
        content=(
            "You are a helpful coding assistant. When the user asks you to create or write a file, "
            "you MUST call the `write_file` tool with the filename and complete code. "
            "Do NOT output the code in your text response—save it using the tool and confirm once done."
        )
    ),
    HumanMessage(
        content="Create a new file called tictactoe.py and write the tic-tac-toe game code."
    ),
]

while True:
    for _ in range(3):
        res = llm_with_tools.invoke(messages)
        messages.append(res)

        if not res.tool_calls:
            break

        for call in res.tool_calls:
            print("Calling:", call["name"], "| Args:", list(call["args"].keys()))
            tool_msg = tools_by_name[call["name"]].invoke(call)
            messages.append(tool_msg)

    print(res.content)

    user_input = input(">>> ")
    if user_input.lower() in {"exit", "quit"}:
        break
    messages.append(HumanMessage(content=user_input))
