import os
from fastapi import FastAPI

app = FastAPI(title=os.getenv("APP_NAME", "FastAPI App"))

@app.get("/")
def root():
    return {"message": "API is running"}
@app.get("/health")
def health():
    return {"status": "ok"}
