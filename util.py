import os

def __init__():
    pass

def validate_path(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")
    return True

def write_to_json_file(json_data, output_path="output.json"):
    with open(output_path, "w", encoding="utf-8") as json_file:
        json_file.write(json_data)
    print(f"Extracted invoice JSON written to {output_path}")