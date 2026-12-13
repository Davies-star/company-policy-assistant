
from fastapi import FastAPI
from pydantic import BaseModel

from app.retrieval import search_policy
from app.answer_generator import generate_answer


app = FastAPI(
    title="Company Policy Assistant",
    description="An assistant that answers questions using company policy documents.",
    version="1.0.0"
)


# Define the structure of an employee's question
class QuestionRequest(BaseModel):
    question: str


# Homepage
@app.get("/")
def home():
    return {
        "message": "Welcome to the Company Policy Assistant!",
        "status": "Running"
    }


# Ask the assistant a question
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        return {
            "answer": "Please enter a question."
        }

    # Find relevant policy information
    results = search_policy(question)

    # Generate the answer
    answer = generate_answer(question, results)

    return {
        "question": question,
        "answer": answer
    }
