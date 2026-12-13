import sys, os
from pathlib import Path
from graph import *
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.sqlite import SqliteSaver

def DB(DIR = Path(os.getcwd())):
    if (db := (DIR / ".session.db")).exists():
        return db
    if DIR == DIR.parent:
        return f"{agent_tool.ROOT_PATH}/.session.db"
    return DB(DIR.parent)

session = sys.argv[1] if len(sys.argv) > 1 else "main"

with SqliteSaver.from_conn_string(db := DB()) as saver:
    graph = g.compile(saver)
    print(f"[WELCOME] <{session}> in {db} has loaded.")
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
