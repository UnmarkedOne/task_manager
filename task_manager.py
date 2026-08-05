import json
from pathlib import Path
from random import randint

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.path = Path("tasks.json")
        self.load()

    def menu(self):
        print("\nThis is a simple To-Do-List app.")
        if self.tasks:
            print("Here are your tasks:")

        while True:
            print("\nHere are all the things you can do in this app:")
            print("\n1. Add task"
            "\n2. View tasks"
            "\n3. Edit task"
            "\n4. Delete task"
            "\n5. Exit")

            try:
                action = input("\nEnter the number of the action to do it or 'q' to quit: ")
                if action == 'q':
                    break
                action = int(action)

                if action == 1:
                    self.add_task()
                elif action == 2:
                    self.view_tasks()
                elif action == 3:
                    self.edit_task()
                elif action == 4:
                    self.delete_task()
                elif action == 5:
                    break
                else:   
                    print("\nPlease, enter a number from 1 to 5.")
            except ValueError:
                print("\nEnter a number or 'q' to quit.")
                continue

    def add_task(self):
        if len(self.tasks) >= 100:
            print("\nThere is no space left for new tasks, delete some.")
            return
        while True:
            print("\nTo add a new task you should give for it a nice description and a difficulty.")
            description = input("\nGive that task a simple description: ")
            difficulty = input("\nSet a difficulty (enter only 'easy', 'medium', 'hard' or 'q' to quit): ").rstrip().lower()
            available_difficulty = ['easy', 'medium', 'hard']
            if difficulty == 'q':
                break
            elif difficulty not in available_difficulty:
                print("\nEnter only 'easy', 'medium', 'hard' or 'q' to quit.")
                continue
            while True:
                new_id = randint(100, 999)
                is_free = True
                for task in self.tasks:
                    if new_id == task['id']:
                        is_free = False
                        break
                if is_free:
                    task_id = new_id
                    break
            task = {'id': task_id, 'task_description': description, 'difficulty': difficulty}
            self.tasks.append(task)
            print("\nYou successfully added a task!")
            self.save()
            break

    def show_tasks(self):
        print("\nThese are your tasks:")
        for task in self.tasks:
            print(f"\n[{task['id']}] {task['task_description']} | Difficulty: {task['difficulty']}")

    def view_tasks(self):
        if self.tasks:
            self.show_tasks()
            return
        print("\nYou have no tasks.")
        return
    
    def delete_task(self):
        while True:
            if not self.tasks:
                print("\nYou have no tasks to delete.")
                return
            self.view_tasks()
            task_to_delete = input("\nEnter the id of the task to delete it or 'q' to quit: ")
            if task_to_delete == 'q':
                break
            try:
                task_to_delete = int(task_to_delete)
                for task in self.tasks:
                    if task_to_delete == task['id']:
                        self.tasks.remove(task)
                        print("\nTask removed successfully!")
                        self.save()
                        break
                else:
                    print("There is no task found to delete, maybe you spelled it wrong.")
                    action = input("\nEnter 'q' to quit: ").rstrip().lower()
                    if action == 'q':
                        break
                    continue
            except ValueError:
                print("\nEnter a number or 'q' to quit.")

    def edit_task(self):
        while True:
            if not self.tasks:
                print("\nYou have no tasks to edit.")
                return
            self.view_tasks()
            try:
                ask = input("\nEnter id of the task you want to pick: ")
                if ask == 'q':
                    break
                ask = int(ask)
            except ValueError:
                print("\nEnter a number.")
                continue
            for task in self.tasks:
                if ask == task['id']:
                    print("\nYou successfully picked the task.")
                    chose = input("\nWhich part would you like to edit? (Enter only 'description', 'difficulty' or 'q' to quit): ").rstrip().lower()
                    if chose == 'description':
                        new_description = input("\nSet a new description for the task: ")
                        if new_description == 'q':
                            return
                        task['task_description'] = new_description
                        print("\nNew description set successfully!")
                        self.save()
                        break
                    elif chose == 'difficulty':
                        new_difficulty = input("\nSet a new difficulty: ")
                        available_difficulty = ['easy', 'medium', 'hard']
                        if new_difficulty == 'q':
                            return
                        elif new_difficulty not in available_difficulty:
                            print("\nEnter only 'easy', 'medium', 'hard' or 'q' to quit.")
                            continue
                        print("\nYou successfully set a new difficulty!")
                        task['difficulty'] = new_difficulty
                        self.save()
                        break
                    elif chose == 'q':
                        return
                    else:
                        print("\nEnter only 'difficulty', 'description' or 'q' to quit.")
                        continue
            else:
                print("Task not found.")
                continue

    def load(self):
        if self.path.exists():
            try:
                self.tasks = json.loads(self.path.read_text())
            except json.JSONDecodeError:
                self.tasks = []

    def save(self):
        self.path.write_text(json.dumps(self.tasks, indent=4))

taskmanager = TaskManager()
taskmanager.menu()