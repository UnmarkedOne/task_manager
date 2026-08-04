import json
from pathlib import Path

class TaskManager:
    def __init__(self):
        self.tasks = []

    def menu(self):
        print("\nThis is a simple To-Do-List app.")
        if self.tasks:
            print("Here are your tasks:")

        while True:
            print("\nHere are all the things you can do in this app:")
            print("\n1. Add task"
            "\n2. View tasks"
            "\n3. Complete task"
            "\n4. Edit task"
            "\n5. Delete task"
            "\n6. Exit")

            action = int(input("\nEnter the number of the action to do it: "))

            if action == 1:
                self.add_task()
            elif action == 2:
                self.view_tasks()
            elif action == 3:
                self.complete_task()
            elif action == 4:
                self.edit_task()
            elif action == 5:
                self.delete_task()
            elif action == 6:
                break
            else:   
                print("\nPlease, enter a number from 1 to 6.")

    def add_task(self):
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
            task = {'task_description': description, 'difficulty': difficulty, 'completed': False}
            self.tasks.append(task)
            break

    def view_tasks(self):
        pass

    def delete_task(self):
        while True:
            print("\nThese are your tasks:\n")
            for task in self.tasks:
                print(f"{task}")
            task_to_delete = input("Enter the description of the task to delete it: ")
            for task in self.tasks:
                if task_to_delete == task['task_description']:
                    self.tasks.remove(task)
                    print("Task removed successfully!")
                    break
            else:
                print("There is no task found to delete, maybe you spelled it wrong.")
                action = input("Enter 'q' to quit or anything else to continue: ").rstrip().lower()
                if action == 'q':
                    break
                else:
                    continue


    def edit_task(self):
        while True:
            print("\nThese are your tasks:\n")
            for task in self.tasks:
                print(f"{task}")
            ask = input("\nEnter the description of the task to pick it: ")
            for task in self.tasks:
                if ask == task['task_description']:
                    print("\nYou successfully picked the task.")
                    chose = input("\nWhich part would you like to edit? (Enter only 'description', 'difficulty' or 'q' to quit): ").rstrip().lower()
                    if chose == 'description':
                        new_description = input("\nSet a new description for the task: ")
                        task['task_description'] = new_description
                        print("\nNew description set successfully!")
                        break
                    elif chose == 'difficulty':
                        new_difficulty = input("\nSet a new difficulty: ")
                        available_difficulty = ['easy', 'medium', 'hard']
                        if new_difficulty == 'q':
                            break
                        elif new_difficulty not in available_difficulty:
                            print("\nEnter only 'easy', 'medium', 'hard' or 'q' to quit.")
                            continue
                        elif new_difficulty in available_difficulty:
                            print("\nYou successfully set a new difficulty!")
                            task['difficulty'] = new_difficulty
                            break
                    elif chose == 'q':
                        break
                    else:
                        print("\nEnter only 'difficulty', 'description' or 'q' to quit.")
                        continue
            else:
                print("Task not found.")
                continue

    def finish_task(self):
        pass
                        