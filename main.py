from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Gaurav Patrekar is Testing FastAPI"}

@app.get("/applications/{application_id}")
async def read_applications(application_id: str):
    return {"application_id": application_id}

@app.get("/users")
async def read_users():
    return ["Rick", "Morty"]

@app.post("/users")
async def create_user(name: str):
    return {"name": name}