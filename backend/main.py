from fastapi import FastAPI

app=FastAPI()
@app.get("/narendra/")
def read_route():
  return{"hi narendra": "welcome to fastapi"}