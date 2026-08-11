#http status
from fastapi import FastAPI,status

app = FastAPI()

Students =[
  {
    'id':1,
    "name":"Asmin Poudel",
    "PL":"Python"
  },
  {
    'id':2,
    "name":"Ramesh Thapa",
    "PL":"Java"
  },
 
]


@app.get('/',status_code=status.HTTP_200_OK)
async def proudcts():
   return {'status':"ok"}
 
 
 
@app.post('/',status_code=status.HTTP_201_CREATED)
async def proudcts(studentdata:dict):
   Students.append(studentdata)
   return {'status':"ok",'students':Students}
 