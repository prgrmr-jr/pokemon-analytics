import pandas as pd
from pathlib import Path

def load_csv(file_name: str) -> pd.DataFrame:
    file_path = Path(__file__).resolve().parents[3] / "data" / "raw" / file_name
    if not file_path.exists():
        print(f"File not found: {file_path}")
        raise FileNotFoundError(
            f"{file_path} does not exist"
        )
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully loaded file: {file_name}")
        print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
        return df

    except Exception as e:
        print("Failed to load CSV")
        raise e