def validate_columns(df, required_columns):
    missing = [c for c in required_columns if c not in df.columns]

    if missing:
        print(f"Schema validation failed: Expected columns {required_columns}, but found {df.columns}")
        return False

    print("Schema validation passed")
    return True