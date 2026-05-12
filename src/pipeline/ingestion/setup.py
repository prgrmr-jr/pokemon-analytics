from pathlib import Path

def create_folders(required_folders: list[str]):
    for folder in required_folders:
        folder_path = Path(__file__).resolve().parents[3] / folder

        if not folder_path.exists():
            folder_path.mkdir(parents=True, exist_ok=True)
            print(f"Created folder: {folder_path}")

        else:
            print(f"Folder already exists: {folder_path}")