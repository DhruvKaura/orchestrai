from fastapi import APIRouter, HTTPException
from app.core.auth import create_access_token

router = APIRouter()

# dummy user (for now)
FAKE_USER = {
    "username": "admin",
    "password": "admin"
}


@router.post("/login")
def login(data: dict):
    if data["username"] != FAKE_USER["username"] or data["password"] != FAKE_USER["password"]:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": data["username"]})
    return {"access_token": token}