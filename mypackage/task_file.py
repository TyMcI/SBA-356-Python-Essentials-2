#
# Task 4: Data Persistence
# Enhance your program to save tasks to a file (e.g., tasks.txt or tasks.csv) and load them on startup:
# When the program starts, check if the file exists using the os module. If it exists, load the tasks and reconstruct the Task objects.
# When the user chooses to save (or upon exiting), write the tasks to the file in a structured format (e.g., comma-separated values).
# Use try/except blocks to handle potential file I/O errors, providing user-friendly error messages.

from os import strerror
from .task import Task


def CHECK_if_file_exist():
    try:
        TASK_file = open('task.txt', "rt") # open file
        char = TASK_file.read(1)
        if char != '':          # check if file is NOT empty
            return True
        TASK_file.close()
        print("\n\nFile exist: ", TASK_file)
    except IOError as e:
        print("\n    CHECK FILE: I/O error occurred: ", strerror(e.errno))
        return False


def SAVE_task(task_list):
    print("Module:task_file.py  Function:SAVE_task()")
    try:
        file = open('task.txt', 'wt')  # Open file in write mode
        
            #for index, x_task in task_list:
        for line in task_list:
            file.write(str(line) + "\n")

        file.close()
    except IOError as e:
        print("I/O error occurred: ", strerror(e.errno))


def LOAD_task_file():
    task_list = []  # create a blank list that will hold the task

    try:
        
        stream = open('task.txt', 'rt')
        line = stream.readline()
        while line != '':
            line_counter += 1
            line = stream.readline()
            task_list.append(line)
        
        stream.close()
        print("Lines in file:     ", line_counter)
    except IOError as e:
        print("I/O error occurred:", strerror(e.errno))

    #for index, x_task in task_list:
    for D_line in task_list:
        print (D_line)
    pass

    return 

