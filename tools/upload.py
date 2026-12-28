import subprocess
import sys


PROJECT_FILES = (
    "boot.py",
    "main.py",
    "config.py",
)


def run(command):
    result = subprocess.run(command)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tools/upload.py PORT")

    port = sys.argv[1]
    mpremote = "mpremote"

    if not os.path.exists("config.py"):
        raise SystemExit("Missing config.py. Copy config.example.py to config.py first.")

    for filename in PROJECT_FILES:
        run([mpremote, "connect", port, "fs", "cp", filename, ":" + filename])

    run([mpremote, "connect", port, "fs", "mkdir", ":lib"])
    run([mpremote, "connect", port, "fs", "cp", "lib/led.py", ":lib/led.py"])

    run([mpremote, "connect", port, "reset"])


if __name__ == "__main__":
    main()
