"""CodeArena - Entry point for running the server."""

import subprocess
import sys


def main() -> None:
    """Start the CodeArena server using uvicorn."""
    print("=" * 60)
    print("  ____                  _     _       ____  _     _       ")
    print(" / ___| _ __   ___  ___| | __| |     |  _ \\(_) __| | ___  ")
    print(" \\___ \\| '_ \\ / _ \\/ __| |/ _` |_____| |_) | |/ _` |/ _ \\ ")
    print("  ___) | | | |  __/\\__ \\ | (_| |_____|  _ <| | (_| |  __/ ")
    print(" |____/|_| |_|\\___||___/_|\\__,_|     |_| \\_\\_|\\__,_|\\___| ")
    print("=" * 60)
    print(f"  Version: 1.0.0")
    print(f"  Starting server at http://0.0.0.0:8080")
    print("=" * 60)

    subprocess.run(
        [
            sys.executable, "-m", "uvicorn",
            "server.app:app",
            "--host", "0.0.0.0",
            "--port", "8080",
            "--reload",
        ],
        cwd="/data/user/work/codearena",
    )


if __name__ == "__main__":
    main()
