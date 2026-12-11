from pathlib import Path
from sys import argv


POPUP = (
    "Restart required to install updates. We'll restore all 40 tabs. "
    "Your expense report will be blank. We saved the tab, "
    "which we assumed was the part that took an hour."
)


def main(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(POPUP.encode("utf-8"))


if __name__ == "__main__":
    main(Path(argv[1]) if len(argv) > 1 else Path("/output"))
