#
#
# Task 2: Implement To-Do Manager Functions
# -----------------------------------------
# Create a new module (e.g., todolist.py) that includes functions to manage tasks:
#
#   add_task(task_list, title, due_date=None): Creates a new Task and adds it to the list. 
#       If due_date is provided as a string, parse it into a datetime.date (assume format “YYYY-MM-DD”). 
#       Use exception handling to catch parsing errors and inform the user.
#   complete_task(task_list, index): Marks the task at the given index as completed. If the 
#       index is invalid, handle the error gracefully.
#   delete_task(task_list, index): Removes the task at the given index. Include error 
#       handling for invalid indices.
#   list_tasks(task_list): Returns or prints a formatted list of tasks showing index, 
#       status, title, and due date. Indicate if a task is overdue by comparing the due date 
#       with today’s date.
# -----------------------------------------
#

#   add_task(task_list, title, due_date=None): 
#   ------------------------------------------
#   Creates a new Task and adds it to the list. 
#       If due_date is provided as a string, parse it into a datetime.date (assume format “YYYY-MM-DD”). 
#       Use exception handling to catch parsing errors and inform the user.

from datetime import datetime
from .task import Task

def add_task(task_list, title, due_date=None):
#    print("\nFUNCTION: add_task -->", task_list)
#    print("    type(task_list): ", type(task_list))

    #CONVERT_date = datetime.strptime(due_date, "%Y-%m-%d")
    CONVERT_date = due_date

    NEW_task = Task(title, CONVERT_date, False)     # Assume that task are not complete
    task_list.append (NEW_task)                     # append newly created task to task list   
    
        # print("    NEW_task:", NEW_task)
    print("\n    A new task has been successfully added: ", NEW_task, "]") 
       
        
    return task_list
    


#   complete_task(task_list, index): 
#   ------------------------------
#   Marks the task at the given index as completed. If the index is invalid, handle the error gracefully.
#
def complete_task(task_list, index):
#    print("FUNCTION: Mark complete_task --> ", index, task_list[index])

    task_list[index].completed = True
        #    print("    After compted set: ", task_list[index])
        #    print("    task_list: ", task_list)
        #    #print("    type(task_list): ", type(task_list))  

    print("\n    the task at index [", index ,"] has marked as completed: [", task_list[index], "]") 
    return task_list
    



#   delete_task(task_list, index): 
#   ------------------------------
#   Removes the task at the given index. Include error handling for invalid indices.
#
def  delete_task(task_list, index):
#    print("   FUNCTION: delete_task --> ", index, task_list[index])
    del task_list[index]        # use builtin del list item module to delete entry using index

        #    print("   FUNCTION: After delete_task --> ", task_list)
    
    list_tasks(task_list)
    print("\n    the task at index [", index ,"]has been successfully deleted.") 
    return task_list


#   list_tasks(task_list): 
#   -----------------------
#   Returns or prints a formatted list of tasks showing index, status, title, and due date. 
#       -   Indicate if a task  is overdue by comparing the due date with today’s date.
#
def list_tasks(task_list):
    # read through the task list one item at a time and 
    # display the index, status, title, and due date
    
    print("\n    Here is a list a listing of the task in the task list...")
    for idx, task in enumerate(task_list):          # read task_list line by line displaying the list index number and task info
        print ("     ", idx, " ", task)
