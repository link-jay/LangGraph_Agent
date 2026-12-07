import os
import dotenv
import readline
from langgraph.graph import StateGraph, START, END, add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated

import agent_tool
safe_tools = [*agent_tool.General.Tools, *agent_tool.Sandbox.Tools]

class S(TypedDict):
    # messages: list[BaseMessage]
    messages: Annotated[list, add_messages]

dotenv.load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("DEEPSEEK_MODEL","deepseek-flash"),
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL","https://api.deepseek.com"),
    temperature=0.7
).bind_tools(safe_tools)

def agent(s: S): return {"messages": [llm.invoke(s["messages"])]}
def route(s: S): return "Safe_tool" if s["messages"][-1].tool_calls else "Final"
    
def final(s: S):
    if s["messages"][-2].name != "say":
        print(f"[FINAL]\n{s['messages'][-1].content}")
    return {}

g = StateGraph(S)
g.add_node("Agent", agent)
g.add_node("Safe_tool", ToolNode(safe_tools))
g.add_node("Final", final)

g.add_edge(START, "Agent")
g.add_conditional_edges("Agent", route)
g.add_edge("Safe_tool", "Agent")
g.add_edge("Final", END)

graph = g.compile()

with open(f"{agent_tool.SOURCE_DIR}AGENT.md", "r", encoding="utf-8") as f:
    system_message = f.read()
    tool_list = {
        "General_tool": [func.name for func in agent_tool.General.Tools],
        "Sandbox_tool": [func.name for func in agent_tool.Sandbox.Tools],
    }
    combined_system_message = f"{system_message}\n{tool_list}"
try:
    while True:
        print("\n<<<NEW SESSION>>>\n")
        user_message = input("send> ")
        graph.invoke(
            {
                "messages": [
                    (
                        "system",
                        combined_system_message,
                    ),
                    (
                        "user",
                        user_message,
                    )
                ]
            })
except KeyboardInterrupt, EOFError:
    print("\nGoodbye")
