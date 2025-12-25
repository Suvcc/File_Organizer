from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".svg"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {
        ".py",
        ".js",
        ".ts",
        ".java",
        ".c",
        ".cpp",
        ".h",
        ".cs",
        ".go",
        ".rb",
        ".php",
        ".html",
        ".css",
        ".sql",
    },
    "Executables": {".exe", ".msi", ".bat", ".sh", ".app"},
    "Fonts": {".ttf", ".otf", ".woff", ".woff2"},
}

def get_unique_path(destination: Path) -> Path:
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent

    counter = 1
    while True:
        new_name = f"{stem} ({counter}){suffix}"
        new_path = parent / new_name
        if not new_path.exists():
            return new_path
        counter += 1

def getTarget():
    print("Enter the target folder path to Organize: ")
    return input("Ex: C:/Users/User/Downloads\n").strip()


def organize(target: str, dryRun:bool =False):
    movedCounter=0
    try:
        targetPath = Path(target)
        if not targetPath.exists():
            print("Path does not exist")
            return
        if not targetPath.is_dir():
            print("Path is not a directory")
            return
        
        
        for file in targetPath.iterdir():
            if file.is_dir():
                continue
            moved =False
            for category, extensions in CATEGORIES.items():
                if file.suffix.lower() in extensions:

                    destination = targetPath / category
                    
                    if dryRun:
                        print(f"[DRY-RUN] {file.name} → {category}/")
                    else:
                        destination.mkdir(exist_ok=True)
                        target_file = get_unique_path(destination / file.name)
                        file.rename(target_file)
                    movedCounter+=1
                    moved= True
                    break
            if not moved:
                destination = targetPath / "Others"
                if dryRun:
                    print(f"[DRY-RUN] {file.name} → Others/")
                else:
                    destination.mkdir(exist_ok=True)
                    target_file = get_unique_path(destination / file.name)
                    file.rename(target_file)
                movedCounter+=1
    except Exception as e:
        print(f"Error while organizing files: {e}")
        return
    
    if dryRun:
        print(f"[DRY-RUN] {movedCounter} files would be organized.")
    else:
        print(f"{movedCounter} files organized successfully.")


def main():
    targetFolder = getTarget()
    drytest = input("Wanna just test how the file would be organized? (yes / no): ").lower().strip()
    if(drytest=="no"):
        dry=False
    else:
        dry=True
    organize(targetFolder,dry)


if __name__ == "__main__":
    main()
