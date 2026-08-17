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

def ADD_new_task():
    print("ADD_new_task")

def MARK_Complete():
    print("MARK_complete")

def DELETE_task():
     print("DELETE_task")

def LIST_task():
    print("LIST_task")

def CHECK_if_file_exist():
    try:
        TASK_file = open('task.txt', "rt")
        char = TASK_file.read(1)
        if char != '':
            return True
        TASK_file.close()
        print("\n\nFile exist: ", TASK_file)
    except IOError as e:
        print("\n    CHECK FILE: I/O error occurred: ", strerror(e.errno))
        return False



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
                    ADD_new_task()
                    break   # 
                elif MENU_selection.upper() == "C":
                    MARK_Complete()
                    break
                elif  MENU_selection.upper() == "D":
                    DELETE_task()
                    break   # 

                elif  MENU_selection.upper() == "L":
                    LIST_task()
                    break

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

# check if task file exist
if CHECK_if_file_exist() != True:
    print("\n    Main Body: I/O error occurred: ")


#
  
#
# Display menu Personal To-Do List Manager 
#
while DISPLAY_Menu:
    
    DISPLAY_Menu = USR_menu()
