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
def route(s: S): return "safe_tool" if s["messages"][-1].tool_calls else END
    
g = StateGraph(S)
g.add_node("agent", agent)
g.add_node("safe_tool", ToolNode(safe_tools))
g.add_edge(START, "agent")
g.add_conditional_edges("agent", route)
g.add_edge("safe_tool", "agent")

graph = g.compile()

with open(f"{agent_tool.SOURCE_DIR}AGENT.md", "r") as f:
    system_message = f.read()
try:
    while True:
        print("\n<<<NEW SESSION>>>\n")
        user_message = input("send> ")
        graph.invoke(
            {
                "messages": [
                    (
                        "system",
                        system_message,
                    ),
                    (
                        "user",
                        user_message,
                    )
                ]
            })
except KeyboardInterrupt:
    print("\nGoodbye")
