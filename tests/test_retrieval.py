
from app.retrieval import search_policy


questions = [
    "How many days of annual leave do I get after my probation ends?",
    "How many unused leave days can I carry over?",
    "When do I need a medical certificate for sick leave?",
    "Which days am I expected to be in the office?",
    "How far in advance do I need to request an international trip?",
    "What is the deadline for submitting an expense claim?",
    "I lost my work laptop. What should I do?",
    "What is my yearly budget for training and courses?",
    "How much paternity leave do I get?",
    "A supplier sent me a gift worth NGN 25,000. Can I keep it?",
    "Is a domestic hotel costing NGN 70,000 within the limit?",
    "What do I owe if I resign 8 months after completing a NGN 300,000 certification?",
    "What percentage of my salary does the company contribute to my pension?",
    "Can I bring my dog to the office?",
    "What is the vesting schedule for employee stock options?"
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = search_policy(question)

    if not results:
        print("No relevant policy information found.")
        continue

    for result in results:
        print("\nDocument:", result["doc_id"])
        print("Section:", result["section"])
        print("Title:", result["title"])
        print("Distance:", round(result["distance"], 4))
        print("Score:", round(result["score"], 4))
        print("Text:", result["text"][:300])
