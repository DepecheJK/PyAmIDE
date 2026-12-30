# To-do list saved in a JSON file.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import json

FILE = "todo.json"
try:
    with open(FILE) as f:
        tasks = json.load(f)
except (OSError, ValueError):
    tasks = []


def save():
    with open(FILE, "w") as f:
        json.dump(tasks, f)


while True:
    print()
    for i, (done, text) in enumerate(tasks):
        print("%2d [%s] %s" % (i + 1, "x" if done else " ", text))
    c = input("text = new task, number = tick, -number = delete, Enter = quit: ")
    if not c:
        break
    try:
        n = int(c)
        if n > 0:
            tasks[n - 1][0] = not tasks[n - 1][0]
        elif n < 0:
            tasks.pop(-n - 1)
    except ValueError:
        tasks.append([False, c])
    except IndexError:
        print("No such number")
    save()
