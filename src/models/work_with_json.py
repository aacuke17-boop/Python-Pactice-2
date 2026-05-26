import json
import os

json_users = "storage/users.json"
json_questions = "storage/questions.json"
json_results = "storage/results.json"


def save_users(data):
    with open(json_users, 'w') as f:
        json.dump(data, f, indent=4)


def save_tests(data):
    with open(json_questions, 'w') as f:
        json.dump(data, f, indent=4)

def save_results(data):
    with open(json_results, 'w') as f:
        json.dump(data, f, indent=4)


def load_users():
    if os.path.exists(json_users):
        with open(json_users, 'r') as f:
            return json.load(f)
    else:
        return {}


def load_tests():
    if os.path.exists(json_questions):
        with open(json_questions, 'r') as f:
            return json.load(f)
    else:
        return {}

def load_results():
    if os.path.exists(json_results):
        with open(json_results, 'r') as f:
            return json.load(f)
    else:
        return {}