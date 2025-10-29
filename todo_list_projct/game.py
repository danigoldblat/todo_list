todo_list=[]
def add_task(tasks: list, task: str) -> None:
    tasks.append(task)
    print(tasks)

def get_user_choice() -> str:
     
    
    user_input=int(input("""
    1.Add a task
    2.Presenting a task
    3.exit
          """))
    tasks=todo_list
    if user_input==1:
        task=input("Enter a new task")
        add_task(tasks,task)
        return True
    if user_input==2:
        show_all_tasks(todo_list)
        return True

    if user_input==3:
        print(1111)
        return False
# print(get_user_choice(True))


    

def show_all_tasks(tasks: list) -> None: 
        
        for i in range(len(tasks)):
             print({'task':tasks[i],'index':i+1})



# get_user_choice()    
# add_task(todo_list,task)
# show_all_tasks(tasks)