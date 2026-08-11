#there is implementationg CRUD operations


from fastapi import FastAPI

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

#reading a data
@app.get("/")
async def GettingStudentData():
  return Students


#post 
@app.get("/{student_id}")
async def InsertingStudentData(new_studentdata:dict):
    Students.append(new_studentdata)
    return {'msg':"data is inserted",'new_studentdata':new_studentdata}
  
  
@app.put("/{student_data}")
async def updateData(student_id:int,new_studentdata:dict):
  for index,student in enumerate(Students):
    if student['id'] == student_id:
      Students[index] = new_studentdata
      return {'msg' : "Successfull",'newdata':new_studentdata}
        


