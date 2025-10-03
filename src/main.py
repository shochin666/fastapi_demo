from fastapi import FastAPI

from schemas.user import User

app = FastAPI()


@app.get("/{user_id}")
async def get_user(user_id: str):
    return {"message": "Hello World", "user_id": user_id}


@app.post("/user", response_model=User)
async def create_user(user: User):
    return user
