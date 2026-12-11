
import json
import os

FILE_PATH = "habits.json"


def initialize_data():
    if not os.path.exists(FILE_PATH):
        data = {
            "habits": [],
            "records": []
        }
        save_data(data)


def load_data():
    initialize_data()

    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid JSON structure.")

        if not isinstance(data.get("habits"), list):
            raise ValueError("Invalid habits data.")

        if not isinstance(data.get("records"), list):
            raise ValueError("Invalid records data.")

        return data

    except json.JSONDecodeError:
        raise ValueError("JSON file is corrupted.")

    except OSError:
        raise OSError("Unable to read the JSON file.")


def save_data(data):
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(data, file, indent=4)

    except OSError:
        raise OSError("Unable to save data.")