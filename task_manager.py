from colorss import red, blue, yellow, green
from random import randint
import json
FILE_NAME = "tasks_data.json"
print(green("--Task manager--"))

def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            tasks = json.load(f)
            return tasks
    except FileNotFoundError:
        return []
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

def add_task():
    new_id = 1 if len(tasks) == 0 else tasks[-1]["id"] + 1
    flag = False
    while True: # добавление приоритетности
        priorety_value = input("Введите приоритетность задачи от 1 до 3: ")
        if priorety_value not in ["1", "2", "3"]:
            print(red("Введено неверное значение, попробуйте еще раз"))
            continue
        else:
            break
    while True: # добавление содержания задачи
        title = input("Введите название задачи: ")
        if title == "":
            print(red("Введите что то в название задачи"))
            continue
        else:
            break
    tasks.append({"id":new_id,
                  "priority":int(priorety_value),
                  "task":title})
    save_tasks(tasks)
    print(green(f"☑ Добавлена задача id:{new_id}"))

def show_tasks():
    if len(tasks) == 0:
        print(f"{red("--")} Задачи еще не добавленны")
    else:
        sortedd = [i for i in tasks if i["priority"] == 3] + [i for i in tasks if i["priority"] == 2] + [i for i in tasks if i["priority"] == 1]
        print("\n" * 3)
        for taskl in sortedd:
            print(f"No.:{yellow(taskl["id"])}\nВажность: {"★ " * taskl["priority"]}\nЗадача: {taskl["task"]}")

def delete_task():
    id_to_delete = input("Введите id задачи которую хотите удалить: ").strip()
    while not id_to_delete.isdigit():
        id_to_delete = input(red("Введите id задачи целым числом: ")).strip()

    id_to_delete = int(id_to_delete)
    ind_to_delete = None

    for cur_ind, task_dict in enumerate(tasks):
        if task_dict["id"] == id_to_delete:
            ind_to_delete = cur_ind
            break
    if ind_to_delete == None:
        print(red("Задача не найдена"))
    else:
        deleted = tasks.pop(ind_to_delete)
        save_tasks(tasks)
        print(green(f"☑ Задача id:{deleted["id"]} успешно удалена!"))


tasks = load_tasks()
while True:
    chose = input("\nВыберете действие:\n1. Просмотреть задачи\n2. Добавить задачу\n3. Удалить задачу\n0. Выход\n> ")

    if chose == "1":
        show_tasks()
    elif chose == "2":
        add_task()
    elif chose == "3":
        delete_task()
    elif chose == "0":
        break
    else:
        print(red("ОШИБКА (Введите номер действия)"))