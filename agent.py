import os
import dotenv
import readline
from langgraph.graph import StateGraph, START, END, add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated

import agent_tool

class S(TypedDict):
    # messages: list[BaseMessage]
    messages: Annotated[list, add_messages]

dotenv.load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("DEEPSEEK_MODEL","deepseek-flash"),
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL","https://api.deepseek.com"),
    temperature=0.7
).bind_tools(agent_tool.agent_tools)

def agent(s: S):
    # print("[NODE] agent")
    return {"messages": [llm.invoke(s["messages"])]}
def route(s: S):
    # print("[NODE] route")
    return "tool" if s["messages"][-1].tool_calls else END

g = StateGraph(S)
g.add_node("agent", agent)
g.add_node("tool", ToolNode(agent_tool.agent_tools))
g.add_edge(START, "agent")
g.add_conditional_edges("agent", route)
g.add_edge("tool", "agent")
# g.add_edge("tool", END)

graph = g.compile()

with open("AGENT.md", "r") as f:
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
