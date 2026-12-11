from pathlib import Path
import subprocess
import platform
import argparse

ROOT_PATH = Path(__file__).resolve().parent

parse = argparse.ArgumentParser()
mxg = parse.add_mutually_exclusive_group()
mxg.add_argument("-s", "--session", nargs="?")
mxg.add_argument("-q", "--question")
args = parse.parse_args()

Interpreter = f"{ROOT_PATH}/venv/{'Scripts' if platform.system() == 'Windows' else 'bin'}/python"

if args.question:
    subprocess.run([Interpreter, f"{ROOT_PATH}/src/agent.py", args.question])
else:
    session = args.session if args.session else "main"
    subprocess.run([Interpreter, f"{ROOT_PATH}/src/agese.py", session])
