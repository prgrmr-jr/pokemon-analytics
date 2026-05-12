from ingestion.setup import create_folders
from src.pipeline.ingestion.read_csv import load_csv
from src.pipeline.validation.schema_validator import validate_columns

def run_pipeline():

    # PHASE 1 - INGESTION
    required_folders = [
        "data/raw",
        "data/dropped",
        "data/cleaned",
        "logs",
        "insights"
    ]

    create_folders(required_folders)

    # CHECK FOR THE CSV FILE IN DATA RAW
    df = load_csv('team_bulbasaur.csv')

    # CHECK THE DATA STRUCTURE

    required_columns = [
        "ID",
        "Name",
        "Type 1",
        "Type 2",
        "HP",
        "Attack",
        "Defense",
        "Sp. Atk",
        "Sp. Def",
        "Speed",
        "Next_Evolution_ID",
    ]

    # CHECK COLUMNS
    validate_columns(df, required_columns)



if __name__ == "__main__":
    run_pipeline()