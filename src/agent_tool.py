import os
import shutil
import readline
from pathlib import Path
from functools import wraps
from langchain_core.tools import tool

ROOT_PATH = str(Path(__file__).resolve().parent.parent)

def TOOL_WRAP(func_name, *log_arg):
    def wrapper1(func):
        @wraps(func)
        def wrapper2(*args, **kwargs):
            print(f"[TOOL] call <{func_name}> {' '.join([kwargs.get(k, '') for k in log_arg])}")
            try:
                return func(*args, **kwargs)
            except Exception as e:
                error_message = f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}"
                error_func_info = f"- <{func_name}> {' '.join([kwargs.get(k, '') for k in log_arg])}"
                print(error_message + "\n" + error_func_info, flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        return wrapper2
    return wrapper1

class General:
    Tools = []
    
    @tool
    @TOOL_WRAP("General.say")
    def say(content: str):
        """Send a report or answer to the user."""
        print(content, flush=True)
        return "said"
    Tools.append(say)

    @tool
    @TOOL_WRAP("General.apply")
    def apply(message: str) -> str:
        """Ask the user to confirm an operation. Returns the user's answer as text."""
        return input(f"{message} \nAnswer: ")
    Tools.append(apply)
    
    @tool
    @TOOL_WRAP("General.get_ctime")
    def get_ctime() -> str:
        """Get current local time."""
        import datetime
        now = datetime.datetime.now().ctime()
        return now
    Tools.append(get_ctime)
    
    @tool
    @TOOL_WRAP("General.get_os_info")
    def get_os_info() -> dict:
        """Get system info: system, release, version, machine."""
        import platform
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine()
        }
    Tools.append(get_os_info)
    
    @tool
    @TOOL_WRAP("General.cwd")
    def cwd() -> str:
        """Get the current working directory."""
        return os.getcwd()
    Tools.append(cwd)
    
    @tool
    @TOOL_WRAP("General.ls", "path")
    def ls(path: str) -> list[str] | str:
        """List entry names of a directory."""
        if not path: return "ERROR: please input an available path."
        return os.listdir(path)
    Tools.append(ls)
    
    @tool
    @TOOL_WRAP("General.fileinfo", "path")
    def fileinfo(path: str) -> dict | str:
        """Get size (bytes) and type (file / directory / link) of a path."""
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        file_st = os.stat(path)
        file_size = file_st.st_size
        file_type = {
            "File": os.path.isfile(path),
            "Directory": os.path.isdir(path),
            "Link": False if not os.path.islink(path) else str(Path(path).resolve(strict=False)),
        }
        return {
            "size": file_size,
            "type": file_type,
        }
    Tools.append(fileinfo)
    
    @tool
    @TOOL_WRAP("General.count_line", "path")
    def count_line(path: str) -> str:
        """Returns the number of lines in the file."""
        count = 0
        last = b""
        path = str(Path(path).expanduser())
        with open(path, "rb") as f:
            while (buf := f.read(1 << 20)):
                count += buf.count(b"\n")
                last = buf[-1:]
        if last and last != b"\n":
            count += 1
        return f"{path}: total {count} lines."
    Tools.append(count_line)

    @tool
    @TOOL_WRAP("General.read_file", "path")
    def read_file(path: str, size: int = -1) -> str:
        """Read a UTF-8 text file, at most `size` characters (-1 = whole file)."""
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read(size)
        except UnicodeDecodeError:
            return f"ERROR: {path} is not a text file, please check and use `read_binfile` if it's necessary."
    Tools.append(read_file)
    
    @tool
    @TOOL_WRAP("General.read_binfile", "path")
    def read_binfile(path: str, size: int = 16) -> bytes:
        """Read at most `size` raw bytes (default 16), mainly to check a magic number."""
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        with open(path, "rb") as f:
            return f.read(size)
    Tools.append(read_binfile)
    
    @tool
    @TOOL_WRAP("General.cat_file", "path")
    def cat_file(path: str, start: int = None, end: int = None) -> dict | str:
        """Read lines `start`-`end` (1-based, inclusive; default 1-10)."""
        if not path: return "ERROR: please input an available path."
        start = 1 if not start else start; end = start + 9 if not end else end
        if start > end or start < 1 or end < 1: return "ERROR: please input an available start and end."
        from collections import deque
        path = str(Path(path).expanduser())
        window_size = end - start + 1
        window = deque(maxlen=window_size)
        with open(path, "r", encoding="utf-8") as f:
            for i in range(end):
                window.append(f.readline())
        return list(window)
    Tools.append(cat_file)
    
    @tool
    @TOOL_WRAP("General.head_file", "path")
    def head_file(path: str, num: int = 10) -> list[str] | str:
        """Read the first `num` lines (default 10, negative = whole file)."""
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        with open(path, "r", encoding="utf-8") as f:
            if num > 0:
                return [f.readline() for i in range(num)]
            elif num == 0:
                return []
            else:
                return f.readlines()
    Tools.append(head_file)

    @tool
    @TOOL_WRAP("General.tail_file", "path")
    def tail_file(path: str, num: int = 10) -> list[str] | str:
        """Read the last `num` lines (default 10, negative = whole file)."""
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                if num > 0:
                    return lines[-num:]
                elif num == 0:
                    return []
                else:
                    return lines
        except IndexError:
            return lines
    Tools.append(tail_file)

class Sandbox:
    Tools = []
    sandbox = Path(ROOT_PATH + "/sandbox/").resolve()

    @tool
    @TOOL_WRAP("Sandbox.whereis_sandbox")
    def whereis_sandbox() -> str:
        """Get the absolute path of the sandbox."""
        return str(Sandbox.sandbox) if Sandbox.sandbox.exists() else "ERROR: sandbox do not exists, try `create_sandbox` if it's necessary."
    Tools.append(whereis_sandbox)

    @tool
    @TOOL_WRAP("Sandbox.create_sandbox")
    def create_sandbox() -> str:
        """Create the sandbox directory if it does not exist."""
        if Sandbox.sandbox.exists():
            return "WARN: sandbox already exists, do not repeat the action."
        os.mkdir(str(Sandbox.sandbox))
        return f"sandbox create successfully."
    Tools.append(create_sandbox)

    @tool
    @TOOL_WRAP("Sandbox.write_file", "path")
    def write_file(path: str, text: str) -> str:
        """Create or overwrite a text file in the sandbox. Parent directories must already exist."""
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            with open(abs_path, "w", encoding="utf-8") as f:
                return f"wrote {f.write(text)} characters."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(write_file)

    @tool
    @TOOL_WRAP("Sandbox.modify_file", "path")
    def modify_file(path: str, content: dict[int, str]) -> str:
        """
        Modify an existing UTF-8 text file in the sandbox by whole-line replacement.
        Accept a dict - content: {line_number(1-based): new_line}.
        """
        if not path: return "ERROR: please input an available path."
        if not content: return "ERROR: please input an available content."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            with open(abs_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            for n in content:
                line_count = len(lines)
                if (num := int(n)) < 1 or num > line_count:
                    return f"ERROR: please input an available line number(total {line_count} lines)."
                lines[int(num)-1] = content[num]
            with open(abs_path, "w", encoding="utf-8") as f:
                for line in lines:
                    f.write(line)
                return f"{path} modified"
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(modify_file)

    @tool
    @TOOL_WRAP("Sandbox.mkdir", "path")
    def mkdir(path: str) -> str:
        """Create a directory in the sandbox, including missing parents."""
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            os.makedirs(abs_path)
            return f"{path} create successfully."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(mkdir)

    @tool
    @TOOL_WRAP("Sandbox.rmdir", "path")
    def rmdir(path: str) -> str:
        """Remove an empty directory in the sandbox."""
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            os.rmdir(abs_path)
            return f"{path} remove successfully."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmdir)

    @tool
    @TOOL_WRAP("Sandbox.rmtree", "path")
    def rmtree(path: str) -> str:
        """Remove a directory in the sandbox with everything inside it. Irreversible."""
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            shutil.rmtree(abs_path)
            return f"{path} remove successfully."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmtree)

    @tool
    @TOOL_WRAP("Sandbox.remove_file", "path")
    def remove_file(path: str) -> str:
        """Remove a single file in the sandbox."""
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            os.remove(abs_path)
            return f"{path} remove successfully."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(remove_file)

    @tool
    @TOOL_WRAP("Sandbox.copy_file", "src")
    def copy_file(src: str, dst: str) -> str:
        """Copy a file inside the sandbox; overwrites the destination if it exists."""
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_dst.is_relative_to(Sandbox.sandbox) and abs_dst != Path(Sandbox.sandbox).resolve()):
            shutil.copy(abs_src, abs_dst)
            return f"copy {src} to {dst} successfully."
        else:
            return f"ERROR: {dst} escape sandbox, please check."
    Tools.append(copy_file)

    @tool
    @TOOL_WRAP("Sandbox.copy_tree", "src")
    def copy_tree(src: str, dst: str) -> str:
        """Copy a directory inside the sandbox; the destination must not exist yet."""
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_dst.is_relative_to(Sandbox.sandbox) and abs_dst != Path(Sandbox.sandbox).resolve()):
            shutil.copytree(abs_src, abs_dst)
            return f"copy {src} to {dst} successfully."
        else:
            return f"ERROR: {dst} escape sandbox, please check."
    Tools.append(copy_tree)
