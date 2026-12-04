import os
import readline
from pathlib import Path
from langchain_core.tools import tool

SOURCE_DIR = str(Path(__file__).resolve().parent) + "/"

class General:
    Tools = []
    
    @tool
    def apply(message: str) -> str:
        """Send message to user to apply for some operations."""
        print("[TOOL] call <General.apply>")
        return input(f"{message} \nAnswer: ")
    Tools.append(apply)
    
    @tool
    def get_os_info() -> dict:
        """Get information of system."""
        print("[TOOL] call <General.get_os_info>")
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
    Tools.append(get_os_info)
    
    @tool
    def ls(target: str) -> list[str] | str:
        """List target directory content."""
        print(f"[TOOL] call <General.ls> {target}")
        try:
            return os.listdir(target)
        except FileNotFoundError:
            return f"{target} not found, please check."
        except NotADirectoryError:
            return f"{target} not a directory, please check."
    Tools.append(ls)
    
    @tool
    def cwd() -> str:
        """Get current directory path."""
        print("[TOOL] call <General.cwd>")
        return os.getcwd()
    Tools.append(cwd)
    
    @tool
    def fileinfo(path: str) -> dict | str:
        """Get file info, include size and type."""
        print(f"[TOOL] call <General.fileinfo> {path}")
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
    Tools.append(fileinfo)
    
    @tool
    def read_file(path: str, size: int = -1) -> str:
        """Read file at most size characters (default -1 which means read all content) from path."""
        print(f"[TOOL] call <General.read_file> {path}")
        try:
            with open(path) as f:
                return f.read(size)
        except FileNotFoundError:
            return f"{path} not found, please check."
        except IsADirectoryError:
            return f"{path} is a directory, please check."
    Tools.append(read_file)
    
    @tool
    def get_ctime() -> str:
        """Get current time."""
        import datetime
        print("[TOOL] call <General.get_ctime>")
        now = datetime.datetime.now().ctime()
        return now
    Tools.append(get_ctime)
    
    @tool
    def say(content: str):
        """Say the content."""
        print("[TOOL] call <General.say>")
        print(content)
        return "said"
    Tools.append(say)

class Sandbox:
    Tools = []
    sandbox = Path(SOURCE_DIR + "sandbox/").resolve()

    @tool
    def whereis_sandbox() -> str:
        """Get the path of sandbox."""
        print(f"[Tool] call <Sandbox.whereis_sandbox>")
        return str(Sandbox.sandbox) if Sandbox.sandbox.exists() else "sandbox do not exsits, try `create_sandbox` if it's necessary."
    Tools.append(whereis_sandbox)

    @tool
    def create_sandbox() -> str:
        """Create sandbox when it's not exsit."""
        print(f"[Tool] call <Sandbox.creaet_sandbox>")
        if Sandbox.sandbox.exists():
            return "sandbox already exsits, do not repeat the action."
        try:
            os.mkdir(str(Sandbox.sandbox))
            return f"sandbox create successfully."
        except FileNotFoundError:
            return f"some thing error, try to check it."
    Tools.append(create_sandbox)

    @tool
    def write_file(path: str, text: str) -> str:
        """Write text to path which in sandbox."""
        print(f"[Tool] call <Sandbox.write_file> {path}")
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                with open(abs_path, "w") as f:
                    return f"writed {f.write(text)} characters."
            except FileNotFoundError:
                return f"{path} not found, please check."
        else:
            return f"{path} escape sandbox, please check."
    Tools.append(write_file)

    @tool
    def mkdir(path: str) -> str:
        """Create a directory in sandbox."""
        print(f"[Tool] call <Sandbox.mkdir> {path}")
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.mkdir(abs_path)
                return f"{path} create successfully."
            except FileNotFoundError:
                return f"{path} not found, please check."
        else:
            return f"{path} escape sandbox, please check."
    Tools.append(mkdir)

    @tool
    def rmdir(path: str) -> str:
        """Remove a directory in sandbox."""
        print(f"[TOOL] call <Sandbox.rmdir> {path}")
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.rmdir(abs_path)
                return f"{path} remove successfully."
            except FileNotFoundError:
                return f"{path} not found, please check."
        else:
            return f"{path} escape sandbox, please check."
    Tools.append(rmdir)

    @tool
    def remove_file(path: str) -> str:
        """Remove a file in sandbox."""
        print(f"[TOOL] call <Sandbox.remove_file> {path}")
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.remove(abs_path)
                return f"{path} remove successfully."
            except FileNotFoundError:
                return f"{path} not found, please check."
        else:
            return f"{path} escape sandbox, please check."
    Tools.append(remove_file)
