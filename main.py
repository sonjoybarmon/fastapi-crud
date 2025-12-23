from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Tea(BaseModel):
    id: int
    name: str
    price: float
    description: str = None


teas: List[Tea] = []

@app.get("/")
def read_root():
    return {"message": "Welcome to the Tea Shop"}

@app.get("/teas")
def read_teas():
    return teas

@app.post("/teas")
def create_tea(tea: Tea):
    teas.append(tea)
    return tea


# @app.put("/teas/{id}")
# def update_tea(id: int, tea: Tea):
#     for tea in teas:
#         if tea.id == id:
#             tea.name = tea.name
#             tea.price = tea.price
#             tea.description = tea.description
#             return tea
#     return {"message": "Tea not found"}


@app.put('/teas/{id}')
def update_tea(id: int, tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == id:
            teas[index] = tea
            return tea
    return {"message": "Tea not found"}



@app.delete('/teas/{id}')
def delete_tea(id: int):
    for index, tea in enumerate(teas):
        if tea.id == id:
            del teas[index]
            return {"message": "Tea deleted"}
    return {"message": "Tea not found"}
