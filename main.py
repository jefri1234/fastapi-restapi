from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hola FastAPI"}

@app.get("/user/{user_id}")
def get_user(user_id:int):
    return {
        "user_id": user_id,
        "name": f"User {user_id}"
    }
