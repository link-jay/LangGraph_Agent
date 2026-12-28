from graph import *
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.memory import MemorySaver

config = {"configurable": {"thread_id": "thread-1"}}

with MemorySaver() as saver:
    graph = g.compile(saver)
    try:
        while True:
            user_message = input("send> ")
            graph.invoke(
                {"messages": [
                    SystemMessage(content=combined_system_message),
                    ("user", user_message),
                ]},
                config=config,
            )
    except KeyboardInterrupt, EOFError:
        print("\nGoodbye")
