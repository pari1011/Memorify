import json

FILE_PATH = "data/memories.json"


def load_memories():

    with open(FILE_PATH, "r") as file:
        data = json.load(file)

    return data


def save_memories(data):

    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)