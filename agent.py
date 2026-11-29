import os
import dotenv
import datetime
from langgraph.graph import StateGraph, START, END, add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated

@tool
def tool_ls(target: str) -> str:
    """list target directory content"""
    dir_list = os.listdir()
    print("[NODE]", dir_list)
    return dir_list

@tool
def tool_get_ctime() -> str:
    """get current time"""
    now = datetime.datetime.now().ctime()
    print("[NODE]", now)
    return now

@tool
def tool_say(content: str) -> str:
    """say the content"""
    print(content)
    return f"ok: {content}"

class S(TypedDict):
    # messages: list[BaseMessage]
    messages: Annotated[list, add_messages]

dotenv.load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("DEEPSEEK_MODEL","deepseek-v4-pro"),
    openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
    openai_api_base=os.getenv("DEEPSEEK_BASE_URL","https://api.deepseek.com"),
    temperature=0.7
).bind_tools([tool_ls, tool_get_ctime, tool_say])

def agent(s: S): return {"messages": [llm.invoke(s["messages"])]}
def route(s: S): return "tool" if s["messages"][-1].tool_calls else END

g = StateGraph(S)
g.add_node("agent", agent)
g.add_node("tool", ToolNode([tool_ls, tool_get_ctime, tool_say]))
g.add_edge(START, "agent")
g.add_conditional_edges("agent", route)
g.add_edge("tool", "agent")
# g.add_edge("tool", END)

graph = g.compile()

if __name__ == "__main__":
    graph.invoke(
        {
            "messages": [
                (
                    "system",
                    "你不仅仅是一个会执行命令的agent，注意用户的需求，考虑是否需要在命令执行完后使用tool_say函数告诉用户结果",
                ),
                (
                    "user",
                    "当前目录下有哪些文件?",
                ),
                (
                    "user",
                    "你能做哪些事?",
                )
            ]
        })
