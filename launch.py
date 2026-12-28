from pathlib import Path
import subprocess, platform, argparse

ROOT_PATH = Path(__file__).resolve().parent

parse = argparse.ArgumentParser(description='launch the agent at the command line')
mxg = parse.add_mutually_exclusive_group()
mxg.add_argument("-s", "--session", nargs="?", help="start with a persistent session.")
mxg.add_argument("-q", "--question", help="start with a single-turn communication.")
mxg.add_argument("-i", "--interaction", action="store_const",
                 const=True, default=None,
                 help="start with a non-persistent session.")
args = parse.parse_args()

Interpreter = f"{ROOT_PATH}/venv/{'Scripts' if platform.system() == 'Windows' else 'bin'}/python"

try:
    if args.interaction:
        subprocess.run([Interpreter, f"{ROOT_PATH}/src/agint.py"])
    elif args.question:
        subprocess.run([Interpreter, f"{ROOT_PATH}/src/agent.py", args.question])
    else:
        session = args.session if args.session else "main"
        subprocess.run([Interpreter, f"{ROOT_PATH}/src/agese.py", session])
except KeyboardInterrupt: ...
