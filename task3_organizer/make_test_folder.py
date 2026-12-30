"""Create test_folder with 10 small files, so real files are never at risk."""
from pathlib import Path

FOLDER = Path(__file__).parent / "test_folder"
NAMES = [
    "photo.JPG", "logo.png", "notes.pdf", "essay.docx", "main.py",
    "page.html", "song.mp3", "clip.mp4", "backup.zip", "mystery.xyz",
]


def main():
    (FOLDER / "Documents").mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        (FOLDER / name).write_text(f"Test file: {name}\n", encoding="utf-8")
    # This file has the same name as one above, to test name clashes.
    (FOLDER / "Documents" / "notes.pdf").write_text("Older notes\n", encoding="utf-8")
    print(f"Created {len(NAMES)} files in {FOLDER}")


if __name__ == "__main__":
    main()