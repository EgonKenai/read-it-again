from pathlib import Path


LINE = "Read it again, Daddy! I forgot to be scared. I'll do it this time."


def write_entry(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    # Make.fun mounts the program at /bot/main.py and collects files from /output.
    here = Path(__file__).parent
    write_entry(Path("/output") if here == Path("/bot") else here)
