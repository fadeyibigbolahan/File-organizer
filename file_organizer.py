import os
import shutil
from pathlib import Path

def organize_files(directory_to_organize):
    """
    Organizes files in a specified directory into folders based on file extensions.
    """
    # Define file type categories
    FILE_CATEGORIES = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
        "PDFs": [".pdf"],
        "Documents": [".docx", ".doc", ".txt", ".rtf", ".xlsx", ".pptx"],
        "Audio": [".mp3", ".wav", ".aac", ".flac"],
        "Videos": [".mp4", ".mov", ".avi", ".mkv"],
        "Archives": [".zip", ".rar", ".tar", ".gz"],
        "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c"],
    }

    # Create a 'Miscellaneous' folder for unknown types
    MISC_DIR = "Miscellaneous"

    # Convert to Path object for easier handling
    base_dir = Path(directory_to_organize)

    # Check if the directory exists
    if not base_dir.exists():
        print(f"The directory {directory_to_organize} does not exist.")
        return

    # Create category folders and move files
    for file_path in base_dir.iterdir():
        if file_path.is_file():
            file_extension = file_path.suffix.lower()
            moved = False

            # Find the right category for the file
            for category, extensions in FILE_CATEGORIES.items():
                if file_extension in extensions:
                    target_dir = base_dir / category
                    target_dir.mkdir(exist_ok=True)  # Create dir if it doesn't exist
                    shutil.move(str(file_path), str(target_dir / file_path.name))
                    print(f"Moved: {file_path.name} -> {category}/")
                    moved = True
                    break

            # If no category was found, move to Miscellaneous
            if not moved:
                misc_dir = base_dir / MISC_DIR
                misc_dir.mkdir(exist_ok=True)
                shutil.move(str(file_path), str(misc_dir / file_path.name))
                print(f"Moved: {file_path.name} -> {MISC_DIR}/")

    print("\nFile organization complete!")

if __name__ == "__main__":
    # **IMPORTANT: Change this path to a test directory first!**
    # Do not run it on your main Downloads folder without testing.
    target_directory = "/path/to/your/test/organize_me_folder"
    organize_files(target_directory)