
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError


API_URL = "http://127.0.0.1:8000/ask"

questions = [
    "How many days of annual leave do I get after my probation ends?",
    "How many unused leave days can I carry over into next year, and when do I have to use them?",
    "When do I need a medical certificate for sick leave?",
    "Which days am I expected to be in the office?",
    "How far in advance do I need to request an international trip?",
    "What is the deadline for submitting an expense claim?",
    "I lost my work laptop. What should I do?",
    "What is my yearly budget for training and courses?",
    "How much paternity leave do I get?",
    "A supplier sent me a gift worth NGN 25,000. Can I keep it?",
    "I stayed in a hotel costing NGN 70,000 per night on a domestic work trip. Is that within the limit, and who needs to approve my claim?",
    "The company paid NGN 300,000 for my certification. If I resign 8 months after finishing it, what do I owe, and what happens to my unused annual leave?",
    "What percentage of my salary does the company contribute to my pension?",
    "Can I bring my dog to the office?",
    "What is the vesting schedule for employee stock options?"
]

expected_answers = [True] * 12 + [False] * 3

passed = 0

print("\nCOMPANY POLICY ASSISTANT - API TESTS")
print("=" * 60)

for number, question in enumerate(questions, start=1):

    payload = json.dumps({
        "question": question
    }).encode("utf-8")

    request = Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urlopen(request) as response:
            result = json.loads(response.read().decode("utf-8"))

        correct = (
            result.get("question") == question
            and result.get("answered") == expected_answers[number - 1]
            and isinstance(result.get("citations"), list)
            and (
                bool(result["citations"])
                if expected_answers[number - 1]
                else not result["citations"]
            )
        )

        if correct:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(f"\nQuestion {number}: {status}")
        print(f"Answered: {result.get('answered')}")
        print(f"Citations: {len(result.get('citations', []))}")

        if not correct:
            print("Answer:", result)

    except HTTPError as error:
        print(f"\nQuestion {number}: HTTP ERROR {error.code}")

    except Exception as error:
        print(f"\nQuestion {number}: ERROR - {error}")


print("\n" + "=" * 60)
print(f"FINAL RESULT: {passed}/15 PASSED")
print("=" * 60)
