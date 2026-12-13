
def generate_answer(question, retrieved_chunks):

    question_lower = question.lower()

    # Handle questions asking for all company policies
    broad_phrases = [
        "all company policies",
        "all the company policies",
        "all company rules",
        "all the company rules",
        "every company policy",
        "every company rule",
        "what are the company rules",
        "what are the company policies",
        "list all policies",
        "list all rules"
    ]

    for phrase in broad_phrases:
        if phrase in question_lower:
            return (
                "I can only provide information available "
                "in the uploaded company policy documents. "
                "The current documents may not contain "
                "a complete list of company policies."
            )

    # Define topics and the evidence needed to support them
    topic_rules = [
        {
            "question_phrases": [
                "sick leave", "medical leave", "illness leave"
            ],
            "evidence_phrases": [
                "sick leave", "medical leave"
            ]
        },
        {
            "question_phrases": [
                "annual leave", "time off", "vacation",
                "holiday leave", "leave"
            ],
            "evidence_phrases": [
                "annual leave", "leave", "vacation"
            ]
        },
        {
            "question_phrases": [
                "salary", "pay", "wage",
                "compensation", "remuneration"
            ],
            "evidence_phrases": [
                "salary", "pay", "wage",
                "compensation", "remuneration"
            ]
        },
        {
            "question_phrases": [
                "remote work", "work from home",
                "working remotely"
            ],
            "evidence_phrases": [
                "remote work", "work from home"
            ]
        }
    ]

    # Identify the topic of the question
    matched_rule = None

    for rule in topic_rules:
        for phrase in rule["question_phrases"]:
            if phrase in question_lower:
                matched_rule = rule
                break

        if matched_rule:
            break

    if matched_rule is None:
        return (
            "I'm sorry, I couldn't identify a supported "
            "company policy topic in your question."
        )

    # Check whether information was retrieved
    if not retrieved_chunks:
        return (
            "I couldn't find relevant information "
            "in the company policy documents."
        )

    # Get the best matching result
    best_result = retrieved_chunks[0]

    policy_text = best_result["text"]
    page = best_result["page"]
    distance = best_result["distance"]

    # Check retrieval similarity
    MAX_DISTANCE = 0.80

    if distance > MAX_DISTANCE:
        return (
            "I couldn't find sufficiently relevant "
            "information in the company policy documents."
        )

    # Check whether the document actually discusses the topic
    policy_lower = policy_text.lower()

    has_topic_evidence = any(
        phrase in policy_lower
        for phrase in matched_rule["evidence_phrases"]
    )

    if not has_topic_evidence:
        return (
            "I couldn't find information about this topic "
            "in the uploaded company policy documents."
        )

    # Return the supporting policy information
    return (
        "I found the following potentially relevant information "
        "in the company policy documents:\n\n"
        f"{policy_text}\n\n"
        f"Source: Page {page}\n\n"
        "Note: This response is based only on the available "
        "policy information."
    )
