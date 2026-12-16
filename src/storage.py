import json


def read_records(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("file must contain a list")
    return data