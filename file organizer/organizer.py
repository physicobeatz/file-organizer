"""
File Organizer — moves files in a folder into categorized subfolders.
Usage: python organizer.py <folder_path>
       or run interactively (will prompt for a path).
"""

import sys
import shutil
from pathlib import Path

# ---------------------------------------------------------------------------
# Extension → subfolder mapping
# ---------------------------------------------------------------------------
EXTENSION_MAP: dict[str, str] = {
    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".flac": "Audio",
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    # Documents
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
}


def resolve_destination(file: Path) -> str:
    """Return the subfolder name for a given file based on its extension."""
    return EXTENSION_MAP.get(file.suffix.lower(), "Other")


def organize(folder: Path) -> None:
    """
    Main organizer logic.

    Iterates over every file (non-recursively) in `folder`, determines the
    correct subfolder, creates it if needed, then moves the file into it.
    Errors for individual files are caught and reported without stopping the run.
    """
    if not folder.is_dir():
        print(f"Error: '{folder}' is not a valid directory.")
        sys.exit(1)

    moved: list[tuple[str, str]] = []   # (filename, destination subfolder)
    skipped: list[tuple[str, str]] = [] # (filename, reason)

    # Collect only files at the top level (not existing subfolders' contents)
    files = [item for item in folder.iterdir() if item.is_file()]

    if not files:
        print("No files found in the specified folder.")
        return

    for file in files:
        subfolder_name = resolve_destination(file)
        destination_dir = folder / subfolder_name

        try:
            # Create the subfolder if it doesn't exist yet
            destination_dir.mkdir(exist_ok=True)

            destination = destination_dir / file.name

            # Avoid overwriting: append a counter suffix if the name collides
            counter = 1
            while destination.exists():
                destination = destination_dir / f"{file.stem}_{counter}{file.suffix}"
                counter += 1

            shutil.move(str(file), str(destination))
            moved.append((file.name, subfolder_name))

        except PermissionError:
            skipped.append((file.name, "permission denied"))
        except OSError as exc:
            # Covers "file in use" (WinError 32) and other OS-level errors
            skipped.append((file.name, str(exc)))

    # ---------------------------------------------------------------------------
    # Summary report
    # ---------------------------------------------------------------------------
    print(f"\n{'='*50}")
    print(f"  Organizer complete: {folder}")
    print(f"{'='*50}")

    if moved:
        print(f"\nMoved {len(moved)} file(s):\n")
        for name, dest in moved:
            print(f"  {name}  ->  {dest}/")
    else:
        print("\nNo files were moved.")

    if skipped:
        print(f"\nSkipped {len(skipped)} file(s):\n")
        for name, reason in skipped:
            print(f"  {name}  [skipped]  {reason}")

    print(f"\n{'='*50}\n")


def main() -> None:
    # Accept the folder path from the command line or prompt interactively
    if len(sys.argv) > 1:
        folder_path = Path(sys.argv[1])
    else:
        raw = input("Enter the folder path to organize: ").strip()
        folder_path = Path(raw)

    organize(folder_path)


if __name__ == "__main__":
    main()
