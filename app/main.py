
from fastapi import FastAPI

app = FastAPI(
    title="Company Policy Assistant",
    description="An AI assistant that answers questions using company policy documents.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Company Policy Assistant!",
        "status": "Running"
    }
