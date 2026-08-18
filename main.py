#
# Task 3: Develop the User Interface
# --------------------------------------------
# Create a main script (e.g., main.py) that:
#
# Presents a text-based menu with the options:
#   (A) Add a new task.
#   (C) Mark a task as completed.
#   (D) Delete a task.
#   (L) List all tasks.
#   (Q) Quit.
#
# Implements the menu loop so that after each operation the menu is shown again until 
# the user chooses to quit.
#
# For each menu option, prompts the user for necessary input and calls the corresponding 
# function from todolist.py.
#
# # Before quitting, prompts the user to save the current task list to a file.
# #
#
from os import strerror
from datetime import date
#import task

from mypackage import todolist
from mypackage import task
from mypackage import task_file


task_list = []  # create a blank list that will hold the task

if task_file.CHECK_if_file_exist():
    print("MAIN: TASK_file Exist")
    task_file.LOAD_task_file(task_list)
else:
    print("TASK_file DOESNOT Exist")
    task_list = []  # create a blank list that will hold the task


def USR_menu():
    MENU_selection = 0
    CONT_display_Menu = True
    VALID_Selection = False     # Assume End_user will enter an incorrect selection
#
    

    while CONT_display_Menu:

        print(
        """
        +================================+
        |  Menu:
        |
        | (A) Add a new task.
        | (C) Mark a task as completed.
        | (D) Delete a task.      
        | (L) List all tasks.
        | (S) Save task to file
        | (Q) Quit.
        |
        |     Enter your choice :
        +================================+
        """)
    #
    # Verify that valid menu Selection was entered
    #
        while not VALID_Selection:
            
            try:
                MENU_selection = input("Enter your choice : ")  
                #
            # Run function associated with the end user's choice
            #
                if MENU_selection.upper() == "A":
                    title = input("Please enter a task title: ")
                    due_date = input("please enter due date: ")

                    todolist.add_task(task_list, title, due_date)
                    break   # 
#                
                elif MENU_selection.upper() == "C":
                    index = int(input("Enter index of task to mark as complete: "))
                    todolist.complete_task(task_list, index)
                    break
#
                elif  MENU_selection.upper() == "D":
                    index = int(input("Enter index of task to be deleted: "))
                    todolist.delete_task(task_list, index)
                    break   # 

                elif  MENU_selection.upper() == "L":
                    todolist.list_tasks(task_list)
                    break

                elif  MENU_selection.upper() == "S":
                    print("Saving task to file: task.csv ")
                    print()
                    task_file.SAVE_task(task_list)
                    CONT_display_Menu = False
                    return False

                elif  MENU_selection.upper() == "Q":
                    print("Thank you for using the Personal To-Do List Manager ")
                    print()
                    CONT_display_Menu = False
                    return False
                else:
                    print("    [", MENU_selection, "]Invalid menu selection, Enter valid option> ")
                   
            except ValueError:
                print("    Invalid numeric selection, Enter a valid selection> ")
                        



# --------------------------------------------------
#       Main Body of the Personal To-Do List Manager 
# --------------------------------------------------
#
DISPLAY_Menu = True


#
# Display menu Personal To-Do List Manager 
#
while DISPLAY_Menu:
    
    DISPLAY_Menu = USR_menu()
