from fastapi import FastAPI,Path
from typing import Annotated
app = FastAPI()

StudentData = [
  {
    "id":1,
    "Name":"Asmin Poudel",
    "Programming-language":"Python"
  },
  {
      "id":2,
      "Name":"Ashok Thapa",
      "Programming-language":"Java"
  },
  {
       "id":3,
       "Name":"Ramesh karki",
       "Programming-language":"JS"
     }
]

##Basic path parameter
# @app.get('/student/{student_id}')
# async def student(student_id:int):
#   for student in StudentData:
#     if student["id"] == student_id:
#       return {'students':student}
    
#   return {'msg':"Not found"}





##Numerical parameter validation

@app.get('/student/{student_id}')
async def student(student_id: Annotated[int,Path(ge = 1)]):
  for student in StudentData:
    if student["id"] == student_id:
      return {'students':student}
    
  return {'msg':"Not found"}