import sys
from graph import *
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.sqlite import SqliteSaver

session = sys.argv[1] if len(sys.argv) > 1 else "main"

with SqliteSaver.from_conn_string(f"{agent_tool.ROOT_PATH}/session.db") as saver:
    graph = g.compile(saver)
    try:
        while True:
            user_message = input("send> ")
            graph.invoke(
                {"messages": [
                    SystemMessage(content=combined_system_message, id="__system"),
                    ("user", user_message),
                ]},
                config = {"configurable": {"thread_id": session}},
            )
    except KeyboardInterrupt, EOFError:
        print("\nGoodbye")
