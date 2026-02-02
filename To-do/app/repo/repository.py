from itertools import count




class TaskRepository:
    def __init__(self, db: list):
        self.db = db
        last_id = db[-1]["id"] if db else 0 #если список не пустой берём последний id, а если пустой, то last_id = 0
        self.counter = count(start=last_id + 1) #счётчик, который будет начинать не с 1 а с last_id + 1

    async def get_tasks(self):
        return self.db
    
    async def add_task(self, task: dict):

        new_id = next(self.counter) # каждый раз он будет выдавать следующий id
        
        task["id"] = new_id # присвоение id задаче

        self.db.append(task)
        return task
    
    async def update_task(self, id: int, task: dict):
        for i in range(len(self.db)): # проходимся по списку через индексы
            if self.db[i]["id"] == id: # проверка на совпадение id
                task["id"] = id # перезапись
                self.db[i] = task 
                return task
        return None
    
    async def delete_task(self, id: int):
        for i in range(len(self.db)): # поиск по списку опять
            if self.db[i]["id"] == id: # проверка на совпадение id
                return self.db.pop(i)
        return None