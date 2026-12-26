import os
import dotenv
from langgraph.graph import StateGraph, START, END, add_messages
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated

import agent_tool
safe_tools = [*agent_tool.General.Tools, *agent_tool.Sandbox.Tools]

dotenv.load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("DEEPSEEK_MODEL","deepseek-flash"),
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL","https://api.deepseek.com"),
    temperature=0.7
).bind_tools(safe_tools)

with open(f"{agent_tool.ROOT_PATH}/AGENT.md", "r", encoding="utf-8") as f:
    system_message = f.read()
    tool_list = {
        "General_tool": [func.name for func in agent_tool.General.Tools],
        "Sandbox_tool": [func.name for func in agent_tool.Sandbox.Tools],
    }
    combined_system_message = f"{system_message}\n{tool_list}"

class S(TypedDict):
    messages: Annotated[list, add_messages]

def agent(s: S): return {"messages": [llm.invoke(s["messages"])]}
def route(s: S):
    if s["messages"][-1].tool_calls:
        if s["messages"][-1].content:
            print(f"[MESSAGE]\n{s['messages'][-1].content}", flush=True)
        return "Safe_tool"
    elif not s["messages"][-1].tool_calls and s["messages"][-1].content:
        return "Final"
    elif (not s["messages"][-1].tool_calls) and (not s["messages"][-1].content):
        return "Nil"

def nil(s: S):                  # It's hard to test. Actually, IT SHOULD NOT HAPPEN.
    print(f"[ERROR] return nothing", flush=True)
    return {"messages": ["[ERROR] You return nothing, it should not happen. Return a report without tool_calls to end."]}

def final(s: S):
    print(f"[FINAL]\n{s['messages'][-1].content}", flush=True)
    return {}

g = StateGraph(S)
g.add_node("Agent", agent)
g.add_node("Safe_tool", ToolNode(safe_tools))
g.add_node("Nil", nil)
g.add_node("Final", final)

g.add_edge(START, "Agent")
g.add_conditional_edges("Agent", route)
g.add_edge("Safe_tool", "Agent")
g.add_edge("Nil", "Agent")
g.add_edge("Final", END)
