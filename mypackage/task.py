#
#
# Task 1: Define the Task Class
# ------------------------------
# Create a new module (e.g., task.py) and define a class Task with the following:
#
#  Attributes:
#   title: A short description of the task.
#   due_date: An optional due date (as a datetime.date object or a string).
#   completed: A boolean status indicating whether the task is complete.
#
# Initializer:
#   __init__(self, title, due_date=None, completed=False) to set up the attributes.
# 
# Methods:
#   __str__(self): Returns a well-formatted string representation of the task, 
#       e.g., "[-] Submit assignment (due 2025-03-10)", where [X] indicates a completed task.
# #
#

from datetime import date
import time

class Task:

    def __init__(self, title, due_date=None, completed=False):          # this us used to crete instanced of the TASK
        self.title = title                  # this section assign value to the attributes of the class
        self.due_date = due_date
        self.completed = completed


    def __str__(self):      # Returns a well-formatted string representation of the task, 
    #                       # e.g., "[-] Submit assignment (due 2025-03-10)", where [X] indicates a completed task.
       
        if self.completed == True:       # Convert boolean completed state to eith True==> [X] or False ==> [-]
            status = "X"
        else:
            status = "-"

        RETURN_String = f"[{status}], {self.title}, (due:{str(self.due_date)})"     # Display a formated string that represent the task
       
        return RETURN_String    




