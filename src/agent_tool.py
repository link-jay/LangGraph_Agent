import os
import shutil
import readline
from pathlib import Path
from langchain_core.tools import tool

ROOT_PATH = str(Path(__file__).resolve().parent.parent)

class General:
    Tools = []
    
    @tool
    def say(content: str):
        """Send a report or answer to the user."""
        print("[TOOL] call <General.say>", flush=True)
        print(content, flush=True)
        return "said"
    Tools.append(say)

    @tool
    def apply(message: str) -> str:
        """Ask the user to confirm an operation. Returns the user's answer as text."""
        print("[TOOL] call <General.apply>", flush=True)
        return input(f"{message} \nAnswer: ")
    Tools.append(apply)
    
    @tool
    def get_ctime() -> str:
        """Get current local time."""
        import datetime
        print("[TOOL] call <General.get_ctime>", flush=True)
        now = datetime.datetime.now().ctime()
        return now
    Tools.append(get_ctime)
    
    @tool
    def get_os_info() -> dict:
        """Get system info: system, release, version, machine."""
        print("[TOOL] call <General.get_os_info>", flush=True)
        import platform
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine()
        }
    Tools.append(get_os_info)
    
    @tool
    def cwd() -> str:
        """Get the current working directory."""
        print("[TOOL] call <General.cwd>", flush=True)
        return os.getcwd()
    Tools.append(cwd)
    
    @tool
    def ls(path: str) -> list[str] | str:
        """List entry names of a directory."""
        print(f"[TOOL] call <General.ls> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        try:
            return os.listdir(path)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.ls> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(ls)
    
    @tool
    def fileinfo(path: str) -> dict | str:
        """Get size (bytes) and type (file / directory / link) of a path."""
        print(f"[TOOL] call <General.fileinfo> {path}", flush=True)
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
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.fileinfo> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        return {
            "size": file_size,
            "type": file_type,
        }
    Tools.append(fileinfo)
    
    @tool
    def count_line(path: str) -> str:
        """Returns the number of lines in the file."""
        print(f"[TOOL] call <General.count_line> {path}", flush=True)
        count = 0
        last = b""
        path = str(Path(path).expanduser())
        try:
            with open(path, "rb") as f:
                while (buf := f.read(1 << 20)):
                    count += buf.count(b"\n")
                    last = buf[-1:]
            if last and last != b"\n":
                count += 1
            return f"{path}: total {count} lines."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.count_line> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(count_line)

    @tool
    def read_file(path: str, size: int = -1) -> str:
        """Read a UTF-8 text file, at most `size` characters (-1 = whole file)."""
        print(f"[TOOL] call <General.read_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read(size)
        except UnicodeDecodeError:
            return f"ERROR: {path} is not a text file, please check and use `read_binfile` if it's necessary."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.read_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(read_file)
    
    @tool
    def read_binfile(path: str, size: int = 16) -> bytes:
        """Read at most `size` raw bytes (default 16), mainly to check a magic number."""
        print(f"[TOOL] call <General.read_binfile> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "rb") as f:
                return f.read(size)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.read_binfile> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(read_binfile)
    
    @tool
    def cat_file(path: str, start: int = None, end: int = None) -> dict | str:
        """Read lines `start`-`end` (1-based, inclusive; default 1-10)."""
        print(f"[TOOL] call <General.cat_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        start = 1 if not start else start; end = start + 9 if not end else end
        if start > end or start < 1 or end < 1: return "ERROR: please input an available start and end."
        from collections import deque
        path = str(Path(path).expanduser())
        window_size = end - start + 1
        window = deque(maxlen=window_size)
        try:
            with open(path, "r", encoding="utf-8") as f:
                for i in range(end):
                    window.append(f.readline())
            return list(window)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.cat_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(cat_file)
    
    @tool
    def head_file(path: str, num: int = 10) -> list[str] | str:
        """Read the first `num` lines (default 10, negative = whole file)."""
        print(f"[TOOL] call <General.head_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                if num > 0:
                    return [f.readline() for i in range(num)]
                elif num == 0:
                    return []
                else:
                    return f.readlines()
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.head_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(head_file)

    @tool
    def tail_file(path: str, num: int = 10) -> list[str] | str:
        """Read the last `num` lines (default 10, negative = whole file)."""
        print(f"[TOOL] call <General.tail_file> {path}", flush=True)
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
        except UnicodeDecodeError:
            return f"ERROR: {path} is not a text file, please check."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.tail_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(tail_file)

class Sandbox:
    Tools = []
    sandbox = Path(ROOT_PATH + "/sandbox/").resolve()

    @tool
    def whereis_sandbox() -> str:
        """Get the absolute path of the sandbox."""
        print(f"[TOOL] call <Sandbox.whereis_sandbox>", flush=True)
        return str(Sandbox.sandbox) if Sandbox.sandbox.exists() else "ERROR: sandbox do not exists, try `create_sandbox` if it's necessary."
    Tools.append(whereis_sandbox)

    @tool
    def create_sandbox() -> str:
        """Create the sandbox directory if it does not exist."""
        print(f"[TOOL] call <Sandbox.create_sandbox>", flush=True)
        if Sandbox.sandbox.exists():
            return "WARN: sandbox already exists, do not repeat the action."
        try:
            os.mkdir(str(Sandbox.sandbox))
            return f"sandbox create successfully."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.creaet_sandbox>", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(create_sandbox)

    @tool
    def write_file(path: str, text: str) -> str:
        """Create or overwrite a text file in the sandbox. Parent directories must already exist."""
        print(f"[TOOL] call <Sandbox.write_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                with open(abs_path, "w", encoding="utf-8") as f:
                    return f"wrote {f.write(text)} characters."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.write_file> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(write_file)

    @tool
    def modify_file(path: str, content: dict[int, str]) -> str:
        """
        Modify an existing UTF-8 text file in the sandbox by whole-line replacement.
        Accept a dict - content: {line_number(1-based): new_line}.
        """
        print(f"[TOOL] call <Sandbox.modify_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        if not content: return "ERROR: please input an available content."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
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
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.modify_file> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(modify_file)

    @tool
    def mkdir(path: str) -> str:
        """Create a directory in the sandbox, including missing parents."""
        print(f"[TOOL] call <Sandbox.mkdir> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.makedirs(abs_path)
                return f"{path} create successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.mkdir> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(mkdir)

    @tool
    def rmdir(path: str) -> str:
        """Remove an empty directory in the sandbox."""
        print(f"[TOOL] call <Sandbox.rmdir> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            try:
                os.rmdir(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.rmdir> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmdir)

    @tool
    def rmtree(path: str) -> str:
        """Remove a directory in the sandbox with everything inside it. Irreversible."""
        print(f"[TOOL] call <Sandbox.rmtree> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox) and abs_path != Path(Sandbox.sandbox).resolve():
            try:
                shutil.rmtree(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.rmtree> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(rmtree)

    @tool
    def remove_file(path: str) -> str:
        """Remove a single file in the sandbox."""
        print(f"[TOOL] call <Sandbox.remove_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        abs_path = Path(Sandbox.sandbox / path).resolve()
        if abs_path.is_relative_to(Sandbox.sandbox):
            try:
                os.remove(abs_path)
                return f"{path} remove successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.remove_file> {path}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {path} escape sandbox, please check."
    Tools.append(remove_file)

    @tool
    def copy_file(src: str, dst: str) -> str:
        """Copy a file inside the sandbox; overwrites the destination if it exists."""
        print(f"[TOOL] call <Sandbox.copy_file> {src} {dst}", flush=True)
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_dst.is_relative_to(Sandbox.sandbox) and abs_dst != Path(Sandbox.sandbox).resolve()):
            try:
                shutil.copy(abs_src, abs_dst)
                return f"copy {src} to {dst} successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.copy_file> {src} {dst}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {dst} escape sandbox, please check."
    Tools.append(copy_file)

    @tool
    def copy_tree(src: str, dst: str) -> str:
        """Copy a directory inside the sandbox; the destination must not exist yet."""
        print(f"[TOOL] call <Sandbox.copy_tree> {src} {dst}", flush=True)
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_dst.is_relative_to(Sandbox.sandbox) and abs_dst != Path(Sandbox.sandbox).resolve()):
            try:
                shutil.copytree(abs_src, abs_dst)
                return f"copy {src} to {dst} successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.copy_tree> {src} {dst}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {dst} escape sandbox, please check."
    Tools.append(copy_tree)
