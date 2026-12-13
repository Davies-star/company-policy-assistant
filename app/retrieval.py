
import re

from app.embeddings import model
from app.vector_store import collection


POLICY_KEYWORDS = {
    "01_annual_leave_policy": [
        "annual leave",
        "unused leave",
        "carry over",
        "carryover",
        "carry-over",
        "vacation",
        "holiday allowance"
    ],

    "02_sick_leave_policy": [
        "sick leave",
        "medical certificate",
        "illness"
    ],

    "03_remote_and_hybrid_work_policy": [
        "remote work",
        "hybrid work",
        "office days",
        "work from home",
        "office attendance",
        "expected to be in the office",
        "days in the office"
    ],

    "04_business_travel_policy": [
        "business travel",
        "international trip",
        "domestic hotel",
        "hotel cost",
        "hotel",
        "accommodation",
        "travel request",
        "domestic work trip"
    ],

    "05_expense_reimbursement_policy": [
        "expense",
        "expense claim",
        "expense reimbursement",
        "claim deadline",
        "approval",
        "approve",
        "approver"
    ],

    "06_it_equipment_and_security_policy": [
        "work laptop",
        "lost laptop",
        "lost my laptop",
        "lost my work laptop",
        "company equipment",
        "laptop stolen",
        "missing laptop",
        "lost device",
        "stolen device"
    ],

    "07_learning_and_development_policy": [
        "training budget",
        "courses",
        "certification",
        "study leave"
    ],

    "08_parental_leave_policy": [
        "paternity leave",
        "maternity leave",
        "parental leave"
    ],

    "09_code_of_conduct_gifts_policy": [
        "supplier gift",
        "gift",
        "gifts",
        "bribe"
    ],

    "10_working_hours_and_overtime_policy": [
        "working hours",
        "overtime"
    ]
}


def get_preferred_documents(question):
    question = question.lower()
    preferred = []

    for doc_id, keywords in POLICY_KEYWORDS.items():
        if any(keyword in question for keyword in keywords):
            preferred.append(doc_id)

    return preferred


def get_section_priority(question, doc_id, section, title, text):
    """
    Give relevant sections better ranking scores.
    Lower scores appear first.
    """

    question = question.lower()
    title = title.lower()

    priority = 0

    # Lost or stolen device questions.
    lost_device_question = any(
        phrase in question
        for phrase in [
            "lost laptop",
            "lost my laptop",
            "lost my work laptop",
            "stolen laptop",
            "stolen my laptop",
            "missing laptop",
            "lost device",
            "stolen device",
            "lost my device",
            "work laptop"
        ]
    )

    if (
        doc_id == "06_it_equipment_and_security_policy"
        and str(section) == "2"
        and lost_device_question
    ):
        priority -= 1.0

    # Hotel approval questions need Expense Policy Section 3.
    hotel_approval_question = (
        any(word in question for word in ["hotel", "accommodation"])
        and any(word in question for word in ["approval", "approve", "claim"])
    )

    if (
        doc_id == "05_expense_reimbursement_policy"
        and str(section) == "3"
        and hotel_approval_question
    ):
        priority -= 1.0

    # Match question words with section titles.
    question_words = set(
        re.findall(r"\b\w+\b", question)
    )

    title_words = set(
        re.findall(r"\b\w+\b", title)
    )

    common_words = question_words.intersection(title_words)

    priority -= len(common_words) * 0.02

    return priority


def search_policy(question, n_results=3, max_distance=0.5):

    if collection.count() == 0:
        return []

    question = question.strip()

    if not question:
        return []

    # Convert the question into an embedding.
    question_embedding = model.encode(
        [question]
    ).tolist()

    # Identify all relevant policy documents.
    preferred_docs = get_preferred_documents(question)

    retrieved_sections = []
    seen_sections = set()

    # Search each identified policy document.
    for doc_id in preferred_docs:

        results = collection.query(
            query_embeddings=question_embedding,
            n_results=min(48, collection.count()),
            where={"doc_id": doc_id}
        )

        for i, document in enumerate(results["documents"][0]):

            metadata = results["metadatas"][0][i]
            distance = results["distances"][0][i]

            section_id = (
                metadata["doc_id"],
                str(metadata["section"])
            )

            if section_id in seen_sections:
                continue

            seen_sections.add(section_id)

            priority = get_section_priority(
                question,
                metadata["doc_id"],
                metadata["section"],
                metadata["title"],
                document
            )

            retrieved_sections.append({
                "doc_id": metadata["doc_id"],
                "section": metadata["section"],
                "title": metadata["title"],
                "text": document,
                "distance": distance,
                "score": distance + priority
            })

    # If no policy category was identified,
    # use general semantic search.
    if not preferred_docs:

        results = collection.query(
            query_embeddings=question_embedding,
            n_results=min(48, collection.count())
        )

        for i, document in enumerate(results["documents"][0]):

            distance = results["distances"][0][i]

            if distance > max_distance:
                continue

            metadata = results["metadatas"][0][i]

            retrieved_sections.append({
                "doc_id": metadata["doc_id"],
                "section": metadata["section"],
                "title": metadata["title"],
                "text": document,
                "distance": distance,
                "score": distance
            })

    # Sort by relevance.
    retrieved_sections.sort(
        key=lambda result: result["score"]
    )

    # Return the requested number of results.
    return retrieved_sections[:n_results]
