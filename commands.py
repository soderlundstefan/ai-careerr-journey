from datetime import datetime
import storage
def add_todo(title):
    todos = storage.load_todos()
    todo = {
        "id": len(todos) + 1,
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    todos.append(todo)
    storage.save_todos(todos)
    print(f"已添加：[{todo['id']}] {title}")

def list_todos(show_all=False):
    todos = storage.load_todos()
    if not todos:
        print("暂无任务")
        return
        
    print(f"\n{'ID':<5} {'状态':<5} {'创建时间':<18} 任务")
    print("-"*50)
    for t in todos:
        if not show_all and t["done"]:
            continue
        status = "ok" if t["done"] else "no"
        print(f"{t['id']:<5} {status:<5} {t['created_at']:<18} {t['title']}")
    print()

def done_todo(todo_id):
    todos = storage.load_todos()
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = True
            storage.save_todos(todos)
            print(f"已完成: {t['title']}")
            return
    print(f"找不到 ID={todo_id} 的任务")

def delete_todo(todo_id):
    todos = storage.load_todos()
    new_todos = [t for t in todos if t["id"] != todo_id]
    if len(new_todos) == len(todos):
        print(f"找不到 ID={todo_id} 的任务")
        return
    storage.save_todos(new_todos)
    print(f"已删除 ID={todo_id} 的任务")

def clear_done():
    todos = storage.load_todos()
    new_todos = [t for t in todos if not t["done"]]
    removed = len(todos) - len(new_todos)
    storage.save_todos(new_todos)
    print(f"已清除 {removed} 条已完成任务")
