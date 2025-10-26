class Task:
    def __init__(self,task_id,tittle,description,due_date,status="TO DO",priority='medium',assigned_to=None):
        self.task_id=task_id
        self.tittle=tittle
        self.description=description
        self.assigned=None
        self.status="TO DO"
        self.priorty=priority
        self.due_date=due_date
    def update_status(self,new_status):
        if new_status is  ["TO DO","in progress","DONE"]:
            self.status=new_status
        else:
            print("invalid status")
    def update_priority(self,new_priority): 
        if new_priority is["LOW""MEDIUM""HIGH"]:
            self.priority=new_priority
        else:
            print("invalid priority")
    def assign_to(self,user):
        user.add_task(self)
    def display_info(self) :
        print(f"task_id:{self.task_id}tittle:{self.tittle}")
class user:
    def __init__(self,user_id,name,email,task_list):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.task_list = task_list
    def add_task(self,task):
        self.task_list.append(task)
    def remove_task(self,task_id):
        self.task_list = [t for t in self.task_list if t.task_id!=task_id]
        print(f"removed task{task_id}from user{self.name}")
class Taskmanager:
    def __init__(self,task,user):
        self.task=task
        self.user=user
    
    def create_task(self,task_id,tittle,description,due_date,priority="medium"):
        if task_id in self.tasks:
            print("Task ID already exists")
            return
        task = Task(task_id,tittle,description,due_date,priority)
        self.tasks[task_id] = task
    def delete_task(self,task_id):
        if task_id in self.tasks:
            tasks = self.tasks[task_id]
            if task.assigned_to:
                
                task.assigned_to.remove_task(task_id)
            del self.tasks[task_id]
        else:
            print("Task not found") 
    def get_task(self,task_id):
        return self.tasks.get(task_id,None)
    def list_all_tasks(self):
        return [task.display_info() for task in self.tasks.value()]
    def list_tasks_by_user(self,user_id):
        user = self.users.get(user_id)
        if user:
             return[task.display_info() for task in user.task_list]
        return[]
    def list_tasks_by_status(self,status):
        return [task.display_info() for task in self.tasks.values() if task.status == status]
    def create_user(self,user_id,name,email):
        if user_id in self.users:
            print("User ID already exists")
            return
        users = user(user_id,name,email)
        self.users[user_id] = User
    def assign_task_to_user(self,task_id)

    



             
             
        
    
    
        
        

        
         
    


