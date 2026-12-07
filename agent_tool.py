import os
import shutil
import readline
from pathlib import Path
from langchain_core.tools import tool

SOURCE_DIR = str(Path(__file__).resolve().parent) + "/"

class General:
    Tools = []
    
    @tool
    def say(content: str):
        """Say the content."""
        print("[TOOL] call <General.say>", flush=True)
        print(content, flush=True)
        return "said"
    Tools.append(say)

    @tool
    def apply(message: str) -> str:
        """Send message to user to apply for some operations."""
        print("[TOOL] call <General.apply>")
        return input(f"{message} \nAnswer: ")
    Tools.append(apply)
    
    @tool
    def get_ctime() -> str:
        """Get current time."""
        import datetime
        print("[TOOL] call <General.get_ctime>", flush=True)
        now = datetime.datetime.now().ctime()
        return now
    Tools.append(get_ctime)
    
    @tool
    def get_os_info() -> dict:
        """Get information of system."""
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
        """Get current directory path."""
        print("[TOOL] call <General.cwd>", flush=True)
        return os.getcwd()
    Tools.append(cwd)
    
    @tool
    def ls(target: str) -> list[str] | str:
        """List target directory content."""
        print(f"[TOOL] call <General.ls> {target}", flush=True)
        if not target: return "ERROR: please input an available target."
        try:
            return os.listdir(target)
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.ls> {target}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(ls)
    
    @tool
    def fileinfo(path: str) -> dict | str:
        """Get file info, include size, type."""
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
    def read_file(path: str, size: int = -1) -> str:
        """Read text file at most size characters (default -1 which means read all content) from path."""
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
        """Read file at most size bytes (default 16 which uses to check magic number) from path."""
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
    def cat_file(path: str, start: int = 1, end: int = 10) -> dict | str:
        """
        Return a list of the first part of text file。
        Using `start` and `end` to control the range of line to return(include `end`, default return 1-10 line).
        """
        print(f"[TOOL] call <General.cat_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                lines_count = len(lines)
                if lines_count < 1: return {"lines": [], "total": 0}
                if (1 <= start <= end <= lines_count):
                    return {"lines": lines[start-1:end], "total": lines_count}
                elif (start <= 1 <= end <= lines_count):
                    return {"lines": lines[:end], "total": lines_count}
                elif (1 <= start <= lines_count <= end):
                    return {"lines": lines[start-1:], "total": lines_count}
                elif (start <= 1 <= lines_count <= end):
                    return {"lines": lines, "total": lines_count}
                else:
                    return f"ERROR: line {start} to line {end}, please input an available line number(1-{lines_count})."
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.cat_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(cat_file)

    @tool
    def head_file(path: str, num: int = 10) -> list[str] | str:
        """
        Return a list of the first part of text file.
        Using `num` to control how many lines to return(default 10, negative means all)
        """
        print(f"[TOOL] call <General.head_file> {path}", flush=True)
        if not path: return "ERROR: please input an available path."
        path = str(Path(path).expanduser())
        try:
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                if num > 0:
                    return lines[:num]
                elif num == 0:
                    return []
                else:
                    return lines
        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <General.head_file> {path}", flush=True)
            return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
    Tools.append(head_file)

    @tool
    def tail_file(path: str, num: int = 10) -> list[str] | str:
        """
        Return a list of the last part of text file.
        Using `num` to control how many lines to return(default 10, negative means all)
        """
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
    sandbox = Path(SOURCE_DIR + "sandbox/").resolve()

    @tool
    def whereis_sandbox() -> str:
        """Get the path of sandbox."""
        print(f"[TOOL] call <Sandbox.whereis_sandbox>", flush=True)
        return str(Sandbox.sandbox) if Sandbox.sandbox.exists() else "ERROR: sandbox do not exists, try `create_sandbox` if it's necessary."
    Tools.append(whereis_sandbox)

    @tool
    def create_sandbox() -> str:
        """Create sandbox when it's not exist."""
        print(f"[TOOL] call <Sandbox.creaet_sandbox>", flush=True)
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
        """Write(overwrite) text to path which in sandbox."""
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
    def mkdir(path: str) -> str:
        """Create a directory in sandbox."""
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
        """Remove a empty directory in sandbox."""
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
        """Remove a directory in sandbox."""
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
        """Remove a file in sandbox."""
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
        """ copy file from src to dst(overwrite)."""
        print(f"[TOOL] call <Sandbox.copy_file> {src} {dst}", flush=True)
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_src.is_relative_to(Sandbox.sandbox) and
            abs_src != Path(Sandbox.sandbox).resolve() and
            abs_dst.is_relative_to(Sandbox.sandbox) and
            abs_dst != Path(Sandbox.sandbox).resolve()
            ):
            try:
                shutil.copy(abs_src, abs_dst)
                return f"copy {src} to {dst} successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.copy_file> {src} {dst}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {src} or {dst} escape sandbox, please check."
    Tools.append(copy_file)

    @tool
    def copy_tree(src: str, dst: str) -> str:
        """ copy directory from src to dst."""
        print(f"[TOOL] call <Sandbox.copy_tree> {src} {dst}", flush=True)
        if (not src) or (not dst): return "ERROR: please input an available src and dst."
        abs_src = Path(Sandbox.sandbox / src).resolve()
        abs_dst = Path(Sandbox.sandbox / dst).resolve()
        if (abs_src.is_relative_to(Sandbox.sandbox) and
            abs_src != Path(Sandbox.sandbox).resolve() and
            abs_dst.is_relative_to(Sandbox.sandbox) and
            abs_dst != Path(Sandbox.sandbox).resolve()
            ):
            try:
                shutil.copytree(abs_src, abs_dst)
                return f"copy {src} to {dst} successfully."
            except Exception as e:
                print(f"[ERROR] {type(e).__name__}: {getattr(e, 'strerror', str(e))}\n- <Sandbox.copy_tree> {src} {dst}", flush=True)
                return f"ERROR: {getattr(e, 'strerror', str(e))}, please check."
        else:
            return f"ERROR: {src} or {dst} escape sandbox, please check."
    Tools.append(copy_tree)
