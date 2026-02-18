from fastapi import FastAPI,Query
from typing import Annotated
from pydantic import BaseModel
# from enum import Enum

# app=FastAPI()
# class ModelName(str, Enum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"

# @app.get("/models/{model_name}")
# async def get_model(model_name: ModelName):
#     return {"model_name": model_name}



# @app.get('/')
# async def root():
#     return {"Message":4}

# @app.get('/items/{item_id}')
# async def read_item(item_id):
#     return {"item_id":item_id}


app=FastAPI()

class Item (BaseModel):
    name:str
    price:float
    description :str

items ={
    1:{"name":"laptop","price":100000,"description":"gaming"}
}
number:int=10

@app.get("/items/")
async def read_items(q):
    q.capitalize
    return q

@app.put("/items/{item_id}")
async def update_item(item_id:int,item:Item):
    items[item_id]=item.dict()
    
    return items[item_id]
