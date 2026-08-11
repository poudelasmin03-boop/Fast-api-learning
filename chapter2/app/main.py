from fastapi import FastAPI

app  = FastAPI()

@app.get("/")
def home():
  return {'nessage':'hello fastapi course'}