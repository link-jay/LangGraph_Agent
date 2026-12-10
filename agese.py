import sys
from graph import *
from langgraph.checkpoint.sqlite import SqliteSaver

session = sys.argv[1] if len(sys.argv) > 1 else "main"

with SqliteSaver.from_conn_string(f"{agent_tool.SOURCE_DIR}/session.db") as saver:
    graph = g.compile(saver)
    try:
        while True:
            user_message = input("send> ")
            graph.invoke({
                "messages": [
                    ("system", combined_system_message),
                    ("user", user_message),
                ]}, config={"thread_id": session})
    except KeyboardInterrupt, EOFError:
        print("\nGoodbye")
