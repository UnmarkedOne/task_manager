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

    def complete_task(self):
        pass

    def edit_task(self):
        pass

    def delete_task(self):
        pass
                        