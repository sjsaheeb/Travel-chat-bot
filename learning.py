import json
import os

FILE_PATH = "data/learned.json"

def load_learned_data():
    if not os.path.exists(FILE_PATH):
        return {}

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_learned_data(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)


def learn_new_response(user_input, response):
    data = load_learned_data()
    data[user_input.lower()] = response
    save_learned_data(data)


def get_learned_response(user_input):
    data = load_learned_data()
    return data.get(user_input.lower())