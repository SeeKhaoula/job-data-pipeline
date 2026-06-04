from pathlib import Path

REGISTRY_FILE = Path("metadata/processed_files.txt")


def get_processed_files():

    if not REGISTRY_FILE.exists():
        return []

    with open(REGISTRY_FILE, "r") as file:
        return [line.strip() for line in file if line.strip()]


def mark_as_processed(filepath):

    processed_files = get_processed_files()

    if filepath in processed_files:
        return

    with open(REGISTRY_FILE, "a") as file:
        file.write(filepath + "\n")