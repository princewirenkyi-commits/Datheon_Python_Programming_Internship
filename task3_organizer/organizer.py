"""Move the files of one folder into category folders, without losing any."""
import argparse
import shutil
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / "organizer_log.txt"
CATEGORIES = {
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".pdf": "Documents", ".docx": "Documents", ".txt": "Documents", ".xlsx": "Documents",
    ".py": "Code", ".html": "Code", ".css": "Code", ".js": "Code",
    ".mp3": "Audio", ".wav": "Audio",
    ".mp4": "Videos", ".mov": "Videos",
    ".zip": "Archives", ".rar": "Archives",
}


def choose_category(path):
    """photo.JPG -> Images. Unknown endings go to Other."""
    return CATEGORIES.get(path.suffix.lower(), "Other")


def free_name(target, planned):
    """notes.pdf -> notes_1.pdf if the name is taken or already planned."""
    new_name = target
    number = 1
    while new_name.exists() or new_name in planned:
        new_name = target.with_name(f"{target.stem}_{number}{target.suffix}")
        number += 1
    return new_name


def should_skip(path):
    """Skip hidden files and this script."""
    return path.name.startswith(".") or path.resolve() == Path(__file__).resolve()


def plan_moves(folder):
    """Decide where every file goes. Nothing is moved here."""
    files = sorted(path for path in folder.iterdir() if path.is_file())
    moves = []
    planned = set()
    skipped = 0
    for path in files:
        if should_skip(path):
            skipped += 1
            continue
        target = free_name(folder / choose_category(path) / path.name, planned)
        planned.add(target)
        moves.append((path, target))
    return moves, skipped


def write_log(source, target):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{time}  {source} -> {target}\n")


def move_files(moves):
    """Move the files. One locked file does not stop the rest."""
    moved = 0
    errors = 0
    for source, target in moves:
        try:
            target.parent.mkdir(exist_ok=True)
            shutil.move(source, target)
        except OSError as error:  # PermissionError is one kind of OSError
            print(f"Could not move {source.name}: {error}")
            errors += 1
        else:
            write_log(source, target)
            moved += 1
    return moved, errors


def print_plan(moves, folder):
    for source, target in moves:
        print(f"{source.name:<20} ->  {target.relative_to(folder)}")
        if source.name != target.name:
            print(f"{'':<24}({source.name} already exists)")


def main():
    parser = argparse.ArgumentParser(description="Tidy the files of one folder.")
    parser.add_argument("folder", type=Path, help="the folder to tidy")
    parser.add_argument("--preview", action="store_true", help="show the plan, move nothing")
    options = parser.parse_args()

    if not options.folder.is_dir():
        print(f"This folder does not exist: {options.folder}")
        return

    try:
        moves, skipped = plan_moves(options.folder)
    except PermissionError:
        print(f"You do not have permission to read: {options.folder}")
        return

    print_plan(moves, options.folder)
    if options.preview:
        print("Preview only. Nothing was moved.")
        print(f"Would move {len(moves)}   Skipped {skipped}   Errors 0")
    else:
        moved, errors = move_files(moves)
        print(f"Moved {moved}   Skipped {skipped}   Errors {errors}")


if __name__ == "__main__":
    main()