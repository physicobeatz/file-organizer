# File Organizer

A simple Python script that automatically sorts files in a folder into categorized subfolders based on their extension.

## What it does

Given a target folder, the script:

1. Scans every file at the top level of that folder.
2. Checks each file's extension against a built-in category map.
3. Moves the file into the matching subfolder (creating it if it doesn't exist).
4. Handles errors gracefully — a locked or unreadable file is reported and skipped without crashing the script.
5. Prints a summary of every move and any skipped files.

### Category mapping

| Extensions | Subfolder |
|---|---|
| `.mp3` `.wav` `.flac` | `Audio/` |
| `.jpg` `.jpeg` `.png` `.gif` | `Images/` |
| `.pdf` `.docx` `.txt` | `Documents/` |
| `.zip` `.rar` | `Archives/` |
| anything else | `Other/` |

If a file with the same name already exists in the destination, a numeric suffix is appended automatically (e.g. `report_1.pdf`) so nothing is ever overwritten.

---

## Requirements

- Python 3.9 or later (uses built-in `pathlib` and `shutil` — no third-party packages needed).

---

## How to run

### As a command-line argument

```bash
python organizer.py "C:\Users\You\Downloads"
```

### Interactive mode (prompted)

```bash
python organizer.py
# Enter the folder path to organize: C:\Users\You\Downloads
```

---

## Example output

```
==================================================
  Organizer complete — C:\Users\You\Downloads
==================================================

Moved 5 file(s):

  song.mp3          →  Audio/
  photo.jpg         →  Images/
  report.pdf        →  Documents/
  backup.zip        →  Archives/
  setup.exe         →  Other/

==================================================
```
