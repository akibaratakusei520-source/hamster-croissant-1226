"""Write the wordless hamster-and-croissant picture to /output/entry.png."""
import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out / "entry.png")


if __name__ == "__main__":
    main()
