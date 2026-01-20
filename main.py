from fastapi import FastAPI
from .database import engine, Base
from .routers import researchers

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Register routers
app.include_router(researchers.router)

@app.get("/")
def read_root():
    return {"message": "Researcher API is running"}