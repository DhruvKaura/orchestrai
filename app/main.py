from fastapi import FastAPI
from app.core.database import engine, Base
from app.models.job import Job
from app.api import job

from app.api import auth
from fastapi.security import HTTPBearer
from fastapi.openapi.utils import get_openapi

app = FastAPI()
app.include_router(job.router)
app.include_router(auth.router)


security = HTTPBearer()

# Create tables on startup
@app.on_event("startup")
async def startup_event():
    try:
        Base.metadata.create_all(bind=engine)
        print("Database tables created successfully")
    except Exception as e:
        print(f"Error creating database tables: {e}")
        raise

@app.get("/")
def root():
    return {"message": "AI Sheets Engine Running"}


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="AI Sheets Engine",
        version="1.0.0",
        description="AI Automation Backend",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }

    openapi_schema["security"] = [{"BearerAuth": []}]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi