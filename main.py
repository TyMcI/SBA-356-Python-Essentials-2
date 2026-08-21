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
from datetime import date, datetime
#import task

from mypackage import todolist
from mypackage import task
from mypackage import task_file


task_list = []  # create a blank list that will hold the task



if task_file.CHECK_if_file_exist():     # run module to check if ther is an existing .csv. file
    task_list = task_file.LOAD_task_file(task_list)     #if the .csv fille exsite, load task into the task_list  list
else:
    task_list = []  # if the .csv DOESNOT exist, create a blank list that will hold the list of task


def USR_menu():
    MENU_selection = 0
    CONT_display_Menu = True
    VALID_Selection = False     # Assume End_user will enter an incorrect selection
#
    

    while CONT_display_Menu:

        print(              # Displat text menu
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
                if MENU_selection.upper() == "A":                   # convert menu selection uppercase. If "A", give options to add_task
                    title = input("Please enter a task title: ")
                    DATE_due = input("please enter due date in format [YYYY-MMM-DD]: ")

                    try:
                        due_date = datetime.strptime(DATE_due, "%Y-%m-%d")  # convert due Date string to date
                        # print(type(due_date)) 
                        # print("due_date: ", due_date)
                    except Exception as exc:
                            print("      Unexpected error:", exc)
                            continue

                    todolist.add_task(task_list, title, due_date)
                    break   # 
#                
                elif MENU_selection.upper() == "C":                 # convert menu selection uppercase. If "C", give options to mark
                                                                    # task as complete
                    index = int(input("Enter index of task to mark as complete: "))
                    todolist.complete_task(task_list, index)
                    break
#
                elif  MENU_selection.upper() == "D":                # convert menu selection uppercase. If "C", give options to delet an 
                                                                    # task list item
                    index = int(input("Enter index of task to be deleted: "))
                    todolist.delete_task(task_list, index)
                    break   # 

                elif  MENU_selection.upper() == "L":                # convert menu selection uppercase. If "L", give options to displat task_list
                    todolist.list_tasks(task_list)
                    break

                elif  MENU_selection.upper() == "S":                # convert menu selection uppercase. If "L", give options to save
                                                                    # task_list to a .csv file
                    print("Saving task to file: task.csv ")
                    print()
                    task_file.SAVE_task_list(task_list)
                    CONT_display_Menu = False
                    return False

                elif  MENU_selection.upper() == "Q":                   # Give option. to quit program
                    print("Thank you for using the Personal To-Do List Manager ")
                    print()
                    CONT_display_Menu = False
                    return False
                else:                                                   # if select is nat a valid one, infor end_user and give
                                                                        # option to try again
                    print("    [", MENU_selection, "]Invalid menu selection, Enter valid option> ")
                   
            except ValueError:
                print("    Invalid selection, Enter a valid selection> ")

            except IndexError:
                print("    Invalid Index value, Enter a valid index> ")

            except Exception as exc:
                print("    unknow error occured, Please review ", s)


                        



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
