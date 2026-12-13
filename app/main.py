
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.retrieval import search_policy
from app.answer_generator import generate_answer


app = FastAPI(
    title="Company Policy Assistant",
    description="An assistant that answers questions using company policy documents.",
    version="1.0.0"
)


# Define the structure of an employee's question
class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


# Handle invalid requests
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={"error": "Question must contain between 1 and 1000 characters."}
    )


# Homepage
@app.get("/")
def home():
    return {
        "message": "Welcome to the Company Policy Assistant!",
        "status": "Running"
    }


# Health check
@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# Ask the assistant a question
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    if not question.strip():
        return JSONResponse(
            status_code=422,
            content={"error": "Question cannot be empty."}
        )

    try:
        # Find relevant policy information
        results = search_policy(question.strip())

        # Generate the answer
        response = generate_answer(question, results)

        response["question"] = question

        return response

    except Exception:
        return JSONResponse(
            status_code=500,
            content={"error": "An internal error occurred while processing your question."}
        )
