
import subprocess
import sys

def run_script(script):

    result = subprocess.run([sys.executable, script])

    if result.returncode != 0:
        print(f"\nError while running {script}")
        sys.exit(result.returncode)


if __name__ == "__main__":
    run_script("ingest.py")
    run_script("answer.py")
