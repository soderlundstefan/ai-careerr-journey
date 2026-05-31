import os
import json
DATA_FILE = "todos.json"
def load_todos():
    if not os.path.exists(DATA_FILE):
        return []

    if os.path.getsize(DATA_FILE) == 0:
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    # if not os.path.exists(DATA_FILE):
    #     return []
    # with open(DATA_FILE,"r",encoding="utf-8") as f:
    #     return json.load(f)
    
def save_todos(todos):
    with open(DATA_FILE,"w",encoding="utf-8") as f:
        json.dump(todos,f,ensure_ascii=False,indent=2)
