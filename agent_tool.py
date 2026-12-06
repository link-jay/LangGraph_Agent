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
        import platform
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine()
        }
    Tools.append(get_os_info)
    
    @tool
    def ls(target: str) -> list[str] | str:
        """List target directory content."""
        print(f"[TOOL] call <General.ls> {target}")
        if not target: return "ERROR: please input an available target."
        try:
            return os.listdir(target)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.ls> {target}")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(ls)
    
    @tool
    def cwd() -> str:
        """Get current directory path."""
        print("[TOOL] call <General.cwd>")
        return os.getcwd()
    Tools.append(cwd)
    
    @tool
    def fileinfo(path: str) -> dict | str:
        """Get file info, include size, type."""
        print(f"[TOOL] call <General.fileinfo> {path}")
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            file_st = os.stat(path)
            file_size = file_st.st_size
            file_type = {
                "File": os.path.isfile(path),
                "Directory": os.path.isdir(path),
                "Link": False if not os.path.islink(path) else str(Path(path).resolve(strict=False)),
            }
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.fileinfo> {path}")
            return f"ERROR: {e.strerror}, please check."
        return {
            "size": file_size,
            "type": file_type,
        }
    Tools.append(fileinfo)
    
    @tool
    def read_file(path: str, size: int = -1) -> str:
        """Read file at most size characters (default -1 which means read all content) from path."""
        print(f"[TOOL] call <General.read_file> {path}")
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r") as f:
                return f.read(size)
        except UnicodeDecodeError:
            return f"ERROR: {path} is not a text file, please check and use `read_binfile` if it's necessary."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.read_file> {path}")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(read_file)
    
    @tool
    def read_binfile(path: str, size: int = 16) -> bytes:
        """Read file at most size bytes (default 16 which uses to check magic number) from path."""
        print(f"[TOOL] call <General.read_binfile> {path}")
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "rb") as f:
                return f.read(size)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.read_binfile> {path}")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(read_binfile)
    
    @tool
    def head_file(path: str, num: int = 10) -> list[str] | str:
        """Return a list of the first part of file, using `num` to control how many lines to return(default 10, negative means all)"""
        print(f"[TOOL] call <General.head_file> {path}")
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r") as f:
                lines = f.readlines()
                if num > 0:
                    return lines[:num]
                elif num == 0:
                    return []
                else:
                    return lines
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.head_file> {path}")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(head_file)

    @tool
    def tail_file(path: str, num: int = 10) -> list[str] | str:
        """Return a list of the last part of file, using `num` to control how many lines to return(default 10, negative means all)"""
        print(f"[TOOL] call <General.tail_file> {path}")
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r") as f:
                lines = f.readlines()
                if num > 0:
                    return lines[-num:]
                elif num == 0:
                    return []
                else:
                    return lines
        except IndexError:
            return lines
        except UnicodeDecodeError:
            return f"ERROR: {path} is not a text file, please check."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <General.tail_file> {path}")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(tail_file)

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
        print(f"[TOOL] call <Sandbox.whereis_sandbox>")
        return str(Sandbox.sandbox) if Sandbox.sandbox.exists() else "ERROR: sandbox do not exists, try `create_sandbox` if it's necessary."
    Tools.append(whereis_sandbox)

    @tool
    def create_sandbox() -> str:
        """Create sandbox when it's not exist."""
        print(f"[TOOL] call <Sandbox.creaet_sandbox>")
        if Sandbox.sandbox.exists():
            return "WARN: sandbox already exists, do not repeat the action."
        try:
            os.mkdir(str(Sandbox.sandbox))
            return f"sandbox create successfully."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.creaet_sandbox>")
            return f"ERROR: {e.strerror}, please check."
    Tools.append(create_sandbox)

    @tool
    def write_file(path: str, text: str) -> str:
        """Write text to path which in sandbox."""
        print(f"[TOOL] call <Sandbox.write_file> {path}")
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                with open(abs_path, "w") as f:
                    return f"wrote {f.write(text)} characters."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.write_file> {path}")
                return f"ERROR: {e.strerror}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(write_file)

    @tool
    def mkdir(path: str) -> str:
        """Create a directory in sandbox."""
        print(f"[TOOL] call <Sandbox.mkdir> {path}")
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.makedirs(abs_path)
                return f"{path} create successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.mkdir> {path}")
                return f"ERROR: {e.strerror}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(mkdir)

    @tool
    def rmdir(path: str) -> str:
        """Remove a empty directory in sandbox."""
        print(f"[TOOL] call <Sandbox.rmdir> {path}")
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            try:
                os.rmdir(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.rmdir> {path}")
                return f"ERROR: {e.strerror}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmdir)

    @tool
    def rmtree(path: str) -> str:
        """Remove a directory in sandbox."""
        print(f"[TOOL] call <Sandbox.rmtree> {path}")
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            import shutil
            try:
                shutil.rmtree(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.rmtree> {path}")
                return f"ERROR: {e.strerror}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmtree)

    @tool
    def remove_file(path: str) -> str:
        """Remove a file in sandbox."""
        print(f"[TOOL] call <Sandbox.remove_file> {path}")
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.remove(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {e.strerror}\n\t- <Sandbox.remove_file> {path}")
                return f"ERROR: {e.strerror}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(remove_file)
