from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel,Field
from typing import List,Optional

app=FastAPI(title="Fast API Model")

tasks=[]
counter_id=1

class TaskCreate(BaseModel):
    task:str=Field(...,min_length=3,max_length=50)
    description:str=Field(None,max_length=200)
    completed:bool=False
class TaskResponse(TaskCreate):
    id:int

@app.post("/tasks",response_model=TaskResponse,status_code=status.HTTP_201_CREATED)
def create_task(task:TaskCreate):
    global counter_id
    new_task=task.model_dump()
    new_task["id"]=counter_id
    tasks.append(new_task)
    counter_id+=1
    return new_task


    

     


    





