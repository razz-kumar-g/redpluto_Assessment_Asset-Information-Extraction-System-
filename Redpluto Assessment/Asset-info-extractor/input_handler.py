import json
import os
from logger import log

# Required fields for validation
REQUIRED_FIELDS = ["model_number", "asset_classification_name"]

def validate_input(data):
    # Check for missing required fields
    missing = [field for field in REQUIRED_FIELDS if not data.get(field)]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    return data

def load_input(mode=None, json_input=None):
    # If JSON string is provided via CLI, use it directly
    if json_input:
        log("Input mode: CLI JSON string")
        return validate_input(json_input)

    # If no mode specified, prompt user to choose
    if mode is None:
        print("\nChoose input mode:")
        print("1. Static JSON file (input.json)")
        print("2. Manual interactive input")
        choice = input("Enter 1 or 2: ").strip()
        mode = "static" if choice == "1" else "interactive"

    # Load input from static JSON file
    if mode == "static":
        input_path = "input.json"
        if os.path.exists(input_path):
            try:
                with open(input_path) as f:
                    data = json.load(f)
                log("Input mode: Static JSON")
                return validate_input(data)
            except Exception as e:
                log(f"Failed to load or validate input.json: {e}. Switching to interactive input.")
        else:
            log("input.json not found. Switching to interactive input.")
        mode = "interactive"

    # Prompt user for interactive input
    log("Input mode: Interactive")
    model_number = input("Enter model number: ").strip()
    asset_classification_name = input("Enter asset classification name: ").strip()
    manufacturer = input("Enter manufacturer (optional): ").strip()
    asset_classification_guid2 = input("Enter asset classification GUID (optional): ").strip()

    # Return validated input dictionary
    return validate_input({
        "model_number": model_number,
        "asset_classification_name": asset_classification_name,
        "manufacturer": manufacturer,
        "asset_classification_guid2": asset_classification_guid2
    })