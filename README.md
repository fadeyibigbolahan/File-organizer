---

## File Organizer

**File:** `README.md` (in the file_organizer project folder)

````markdown
# Automated File Organizer

A intelligent Python script that automatically categorizes and organizes files in any directory based on their file types. Say goodbye to messy folders and hello to automated organization!

## Features

- **Smart Categorization**: Automatically sorts files into logical categories (Images, Documents, PDFs, etc.)
- **Customizable Categories**: Easy to modify or add new file type categories
- **Safe Operation**: Works on copies or test directories first
- **Miscellaneous Handling**: Creates a folder for unrecognized file types
- **Cross-Platform**: Works on Windows, macOS, and Linux

## Categories Included

- **Images**: .jpg, .jpeg, .png, .gif, .bmp, .svg
- **PDFs**: .pdf
- **Documents**: .docx, .doc, .txt, .rtf, .xlsx, .pptx
- **Audio**: .mp3, .wav, .aac, .flac
- **Videos**: .mp4, .mov, .avi, .mkv
- **Archives**: .zip, .rar, .tar, .gz
- **Code**: .py, .js, .html, .css, .java, .cpp, .c
- **Miscellaneous**: All other file types

## Installation

No additional dependencies required! Uses only Python standard libraries:

- `os`
- `shutil`
- `pathlib`

## Usage

### Important: Test First!

1. Create a test folder with sample files
2. Never run directly on important system folders without testing

### Steps:

1. Open `file_organizer.py`
2. Modify the `target_directory` variable to point to your test folder:

```python
target_directory = "/path/to/your/test_folder"
```
````
