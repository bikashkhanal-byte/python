import json

FILE = "task.json"

def load_task():
    try:
        with open(FILE , "r") as f:
            return json.load(f)
    except:
        return{}

def save_task(tasks):
    with open(FILE , "w") as f:
        return json.dump(tasks , f , indent = 4)
    