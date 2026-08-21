#
# Task 4: Data Persistence
# Enhance your program to save tasks to a file (e.g., tasks.txt or tasks.csv) and load them on startup:
# When the program starts, check if the file exists using the os module. If it exists, load the tasks and reconstruct the Task objects.
# When the user chooses to save (or upon exiting), write the tasks to the file in a structured format (e.g., comma-separated values).
# Use try/except blocks to handle potential file I/O errors, providing user-friendly error messages.

from os import strerror
from mypackage.task import Task
from datetime import datetime

#from mypackage import Task


def CHECK_if_file_exist():
#    print("\nModule:task_file.py  Function:CHECK_if_file_exist()")

    try:
        TASK_file = open('task.csv', "rt") # open file for read 

        char = TASK_file.read(1)        # read the first char from the first line of file to verify it is not an empty file

        if char != '':                  # check if file is NOT empty
            return True
        TASK_file.close()               # close form after 
        print("\n\nFile exist: ", TASK_file)

    except IOError as e:                    # trap and report IO error messages when reading the file
        print("\n    CHECK FILE: I/O error occurred: ", strerror(e.errno))
        return False


def SAVE_task_list(task_list):
#    print("\nModule:task_file.py  Function:SAVE_task()")
#    print("       type(task_list): ", type(task_list))      ## Verify that a list of TASK was passed to the procedure

    try:                                # trap any error on file open
        file = open('task.csv', 'w')    #  Open file in write mode

    except IOError as e:                # trap for IO errors and display error message
        print("I/O error occurred: ", strerror(e.errno))
        return

  
    try:
    #    print("       \nModule:task_file.py  Function:SAVE_task() - process file line by line")

        for task in task_list:          # read through task_list line by line

            SAVE_task = (f"{task.completed}, {task.title}, {task.due_date}\n")  # Create a string with title, due date & completed
    #                                                                           # status that will be saved to the .csv file
#           print("     SAVE_task: ", repr(SAVE_task)) 
            
            file.write(SAVE_task)       # Write title, due date & completed state to .cvs as a comm delimite data

    except IOError as e:                # trap and report error messages
        print("I/O error occurred: ", strerror(e.errno))
    finally:
        file.close()                    # Close the open file regadless of if error oe success




def LOAD_task_file(task_list):
#    print("\nMODULE:task_file.py  Function:LOAD_task_file()")
#    print("       type(task_list): ", type(task_list))         # Verify that a list of TASK was passed to the procedure

    line_counter = 0    # counter to count the number of line in the .csv 

    try:
#        print("     LOAD_task_file(): open task.csv")
        stream = open('task.csv', 'rt')         # open task list saved file
        line = stream.readline()                # read first line in the file

        while line.strip != '':
            if line == "\n" or line == '':   # Is the line contain only a new-line char. (\n) or it a blank line exit load process
                break

            line_counter += 1 
            line = line.rstrip("\n")        # remove unwanted "\n" from input stream
            TASK_line = line.split(",")     # Since the save file is a comma delimited file use the .split method to create a string 
        #                                   # that contains 3 item in the line delimited by the commas
    
            date_value = datetime.strptime(TASK_line[2], " %Y-%m-%d %H:%M:%S") # conver date string to date

            if TASK_line[0] == "True":      # Convert the completed value form the file to be boolean
                TASK_line[0] = True
            else:
                TASK_line[0] = False

            t = Task(TASK_line[1],date_value, TASK_line[0])       # create a new task instance from data that was read in

#            # print("       type(t):", type(t))
#            # print("       t.title: ", t.title)

            task_list.append(t)     # Append that newly create task to task_list that is in memeory

            line = stream.readline()    # Read the next line in the stream

        stream.close()      # Close .csv file one it is not needed
#        print("       Lines in file:     ", line_counter)

    except IOError as e:            # trap for IO errors and display error message
        print("I/O error occurred:", strerror(e.errno))
    except Exception as exc:
        print("      Unexpected error:", exc)
       

    return task_list
