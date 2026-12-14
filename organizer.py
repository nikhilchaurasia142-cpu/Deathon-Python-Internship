from pathlib import Path
import shutil

# Change this to the folder you want to organize.
# Example on Android may look like:
# /storage/emulated/0/Download
TARGET_FOLDER = Path.home() / "Downloads"

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".aac", ".m4a"]
}

def choose_folder():
    entered = input(
        "Enter folder path to organize (press Enter for default "
        + str(TARGET_FOLDER) + "): "
    ).strip()
    return Path(entered).expanduser() if entered else TARGET_FOLDER

def category_for(file_path):
    extension = file_path.suffix.lower()
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Others"

def organize_folder(folder):
    if not folder.exists() or not folder.is_dir():
        print("Folder not found. Check the path and try again.")
        return

    files = [p for p in folder.iterdir() if p.is_file()]
    if not files:
        print("No files found in this folder.")
        return

    print("\nFiles that will be moved:")
    for file_path in files:
        print(f"{file_path.name} -> {category_for(file_path)}/")

    confirm = input("\nType YES to move these files: ").strip()
    if confirm != "YES":
        print("Cancelled. No files were moved.")
        return

    moved = 0
    for file_path in files:
        category = category_for(file_path)
        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file_path.name
        # Avoid overwriting a file with the same name.
        counter = 1
        while destination.exists():
            destination = destination_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        shutil.move(str(file_path), str(destination))
        moved += 1

    print(f"\nDone! Organized {moved} files in {folder}")

if __name__ == "__main__":
    selected_folder = choose_folder()
    organize_folder(selected_folder)
