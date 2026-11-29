import os
import readline
from langchain_core.tools import tool

agent_tools = []

@tool
def tool_apply(message: str) -> str:
    """Send message to user to apply for some operations"""
    print("[TOOL] call <tool_apply>")
    return input(f"{message} \nAnswer: ")
agent_tools.append(tool_apply)

@tool
def tool_get_os_info() -> dict:
    """get information of system"""
    print("[TOOL] call <tool_get_os_info>")
    os_info = {}
    if os.name == "posix":
        try:
            f = open("/etc/os-release")
            while (line := f.readline()):
                 line_slice = line.split("=")
                 match line_slice[0]:
                     case "NAME":
                         os_info["NAME"] = line_slice[1][:-1]
                     case "ID":
                         os_info["ID"] = line_slice[1][:-1]
            f.close()
        except FileNotFoundError:
            os_info["NAME"] = os.name
    else:
        os_info["NAME"] = os.name
    return os_info
agent_tools.append(tool_get_os_info)

@tool
def tool_ls(target: str) -> list[str] | str:
    """list target directory content"""
    print(f"[TOOL] call <tool_ls> {target}")
    try:
        dir_list = os.listdir(target)
    except FileNotFoundError:
        return f"{target} not found, please check."
    except NotADirectoryError:
        return f"{target} not a directory, please check."
    return dir_list
agent_tools.append(tool_ls)

@tool
def tool_cwd() -> str:
    """get current directory path"""
    print("[TOOL] call <tool_cwd>")
    return os.getcwd()
agent_tools.append(tool_cwd)

@tool
def tool_fileinfo(path: str) -> dict | str:
    """get file info, include size and type"""
    print(f"[TOOL] call <tool_fileinfo> {path}")
    try:
        if (os.name == "posix"):
            file_type = os.popen(f"file {path}").read()
        else:
            file_type = "It's not posix system, can't get type directly."
        file_size = os.path.getsize(path)
    except FileNotFoundError:
        return f"{path} not found, please check."
    return {
        "size": file_size,
        "type": file_type
    }
agent_tools.append(tool_fileinfo)

@tool
def tool_read_file(path: str, size: int = -1) -> str:
    """Read file at most size characters (default -1 which means read all content) from path"""
    print(f"[TOOL] call <tool_read_file> {path}")
    try:
        with open(path) as f:
            return f.read(size)
    except FileNotFoundError:
        return f"{path} not found, please check."
    except IsADirectoryError:
        return f"{path} is a directory, please check."
agent_tools.append(tool_read_file)

@tool
def tool_get_ctime() -> str:
    """get current time"""
    import datetime
    print("[TOOL] call <tool_get_ctime>")
    now = datetime.datetime.now().ctime()
    return now
agent_tools.append(tool_get_ctime)

@tool
def tool_say(content: str):
    """say the content"""
    print("[TOOL] call <tool_say>")
    print(content)
agent_tools.append(tool_say)

