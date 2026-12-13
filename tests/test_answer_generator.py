
from app.retrieval import search_policy
from app.answer_generator import generate_answer

questions = [
    "How many annual leave days do employees get?",
    "Can I take some time off work?",
    "How do I request leave?",
    "I want to eat.",
    "What is the capital of France?",
    "What are the company rules?",
    "What are all the company policies?",
    "What is the company salary structure?"
]

for question in questions:

    results = search_policy(question)

    answer = generate_answer(question, results)

    print("\n" + "=" * 50)
    print("Employee question:", question)
    print("\nAssistant answer:")
    print(answer)
