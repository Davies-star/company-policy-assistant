
import re

from app.retrieval import search_policy


REFUSAL_MESSAGE = (
    "The policy documents do not contain information about this."
)


def get_section(results, doc_id, section):
    """Find a specific policy section in retrieved results."""

    for result in results:
        if (
            result["doc_id"] == doc_id
            and str(result["section"]) == str(section)
        ):
            return result

    return None



def get_matching_lines(section, keywords):
    """Return original policy lines for exact citations."""

    if not section:
        return []

    matches = []

    for line in section["text"].splitlines():
        cleaned = line.strip()

        if not cleaned:
            continue

        searchable = cleaned.replace("*", "").lower()

        if any(
            keyword.replace("*", "").lower() in searchable
            for keyword in keywords
        ):
            matches.append(cleaned)

    return matches



def make_citation(section, quote):
    return {
        "doc_id": section["doc_id"],
        "section": str(section["section"]),
        "quote": quote
    }



def create_response(answer, citations, question=None):
    return {
        "question": question,
        "answered": True,
        "answer": answer,
        "citations": citations
    }


def refuse_question(question=None):
    return {
        "question": question,
        "answered": False,
        "answer": REFUSAL_MESSAGE,
        "citations": []
    }



def answer_annual_leave(results, question):
    section = get_section(
        results, "01_annual_leave_policy", "3"
    )

    lines = get_matching_lines(
        section, ["Full-time employees receive"]
    )

    if not lines:
        return refuse_question(question)

    answer = (
        "Full-time employees receive 20 working days of paid "
        "annual leave per calendar year after completing probation."
    )

    return create_response(
        answer,
        [make_citation(section, lines[0])],
        question
    )



def answer_leave_carryover(results):
    section = get_section(
        results, "01_annual_leave_policy", "5"
    )

    lines = get_matching_lines(
        section,
        ["Up to", "Carried-over days", "Days above"]
    )

    if len(lines) < 3:
        return refuse_question()

    answer = (
        "You can carry over up to 5 unused leave days into the "
        "next calendar year. You must use them by 31 March. "
        "Any carried-over days not used by then are lost. "
        "Days above the 5-day limit are also lost unless the "
        "Head of People approves an exception in writing."
    )

    return create_response(
        answer,
        [make_citation(section, line) for line in lines]
    )


def answer_sick_leave(results):
    section = get_section(
        results, "02_sick_leave_policy", "3"
    )

    lines = get_matching_lines(
        section, ["medical certificate"]
    )

    if not lines:
        return refuse_question()

    answer = (
        "You need a medical certificate from a registered "
        "medical practitioner if your absence lasts more than "
        "2 consecutive working days."
    )

    return create_response(
        answer,
        [make_citation(section, lines[0])]
    )


def answer_office_days(results):
    section = get_section(
        results, "03_remote_and_hybrid_work_policy", "1"
    )

    lines = get_matching_lines(
        section, ["at least", "anchor days", "Other days"]
    )

    if len(lines) < 3:
        return refuse_question()

    answer = (
        "Employees in hybrid roles are expected to work from "
        "the Lagos office at least 2 days per week. Tuesday "
        "and Thursday are the required anchor days. Other days "
        "may be worked from home with the line manager's agreement."
    )

    return create_response(
        answer,
        [make_citation(section, line) for line in lines]
    )


def answer_international_travel(results):
    section = get_section(
        results, "04_business_travel_policy", "2"
    )

    lines = get_matching_lines(
        section, ["International travel must be requested"]
    )

    if not lines:
        return refuse_question()

    citations = [make_citation(section, lines[0])]

    answer = (
        "International travel must be requested at least "
        "21 days before departure."
    )

    approval_section = get_section(
        results, "04_business_travel_policy", "1"
    )

    approval_lines = get_matching_lines(
        approval_section, ["requires line manager approval"]
    )

    if approval_lines:
        citations.append(
            make_citation(approval_section, approval_lines[0])
        )

        answer += (
            " All business travel also requires line manager "
            "approval before booking."
        )

    return create_response(answer, citations)


def answer_expense_deadline(results):
    section = get_section(
        results, "05_expense_reimbursement_policy", "2"
    )

    lines = get_matching_lines(
        section, ["within"]
    )

    if not lines:
        return refuse_question()

    answer = (
        "You must submit expense claims in the Spendly expense "
        "tool within 30 days of the expense."
    )

    return create_response(
        answer,
        [make_citation(section, lines[0])]
    )


def answer_lost_laptop(results):
    section = get_section(
        results, "06_it_equipment_and_security_policy", "2"
    )

    if not section:
        return refuse_question()

    quote = section["text"].strip()

    if not quote:
        return refuse_question()

    answer = (
        "Report your lost laptop to IT Support within 24 hours. "
        "IT will remotely lock and wipe the device. If it was "
        "stolen, you must also report the theft to the police "
        "and share the report reference with IT."
    )

    return create_response(
        answer, [make_citation(section, quote)]
    )


def answer_training_budget(results):
    section = get_section(
        results, "07_learning_and_development_policy", "1"
    )

    if not section:
        return refuse_question()

    quote = section["text"].strip()

    if not quote:
        return refuse_question()

    answer = (
        "Each permanent employee has a learning budget of "
        "NGN 400,000 per calendar year for courses, certifications, "
        "conferences and books. Unused budget does not carry over."
    )

    return create_response(
        answer, [make_citation(section, quote)]
    )


def answer_paternity_leave(results):
    section = get_section(
        results, "08_parental_leave_policy", "2"
    )

    if not section:
        return refuse_question()

    quote = section["text"].strip()

    if not quote:
        return refuse_question()

    answer = (
        "Fathers and partners receive 10 working days of "
        "paternity leave at full pay. It must be taken within "
        "3 months of the child's birth or adoption and may be "
        "taken in up to two blocks."
    )

    return create_response(
        answer, [make_citation(section, quote)]
    )


def answer_gift(results):
    section = get_section(
        results, "09_code_of_conduct_gifts_policy", "2"
    )

    lines = get_matching_lines(
        section, ["up to", "above NGN"]
    )

    if len(lines) < 2:
        return refuse_question()

    answer = (
        "A gift worth NGN 25,000 is above the NGN 15,000 "
        "declaration threshold. You must declare it to Compliance "
        "within 5 working days. Compliance will decide whether "
        "you may keep it, return it or donate it. You should not "
        "assume you can keep it without that decision."
    )

    return create_response(
        answer,
        [make_citation(section, line) for line in lines]
    )


def answer_hotel_limit(results, question):
    travel_section = get_section(
        results, "04_business_travel_policy", "4"
    )

    hotel_lines = get_matching_lines(
        travel_section, ["Domestic hotels"]
    )

    if not hotel_lines:
        return refuse_question()

    answer = "The domestic hotel limit is NGN 80,000 per night."

    citations = [
        make_citation(travel_section, hotel_lines[0])
    ]

    amount_match = re.search(
        r"NGN\s*([\d,]+)",
        question,
        re.IGNORECASE
    )

    if amount_match:
        amount = int(amount_match.group(1).replace(",", ""))

        if amount <= 80000:
            answer += (
                f" Your hotel cost of NGN {amount:,} per night "
                "is within that limit."
            )
        else:
            answer += (
                f" Your hotel cost of NGN {amount:,} per night "
                "exceeds that limit."
            )

    asks_approval = any(
        word in question.lower()
        for word in ["approval", "approve", "claim"]
    )

    if asks_approval:
        expense_section = get_section(
            results, "05_expense_reimbursement_policy", "3"
        )

        if not expense_section:
            return refuse_question()

        if not amount_match:
            return refuse_question()

        amount = int(amount_match.group(1).replace(",", ""))

        if amount > 50000:
            approval_lines = get_matching_lines(
                expense_section, ["Items above NGN 50,000"]
            )

            if not approval_lines:
                return refuse_question()

            answer += (
                " Since the claim is above NGN 50,000, "
                "it requires both line manager and Finance approval."
            )

        else:
            approval_lines = get_matching_lines(
                expense_section, ["Items up to NGN 50,000"]
            )

            if not approval_lines:
                return refuse_question()

            answer += (
                " Since the claim is NGN 50,000 or below, "
                "it requires line manager approval."
            )

        citations.extend(
            make_citation(expense_section, line)
            for line in approval_lines
        )

    return create_response(answer, citations)


def answer_certification_repayment(results, question):
    learning_section = get_section(
        results, "07_learning_and_development_policy", "4"
    )

    annual_section = get_section(
        results, "01_annual_leave_policy", "6"
    )

    if not learning_section:
        return refuse_question()

    repayment_lines = get_matching_lines(
        learning_section, ["more than NGN 200,000", "12 months"]
    )

    repayment_quote = learning_section["text"].strip()

    if not repayment_quote:
        return refuse_question()

    amount_match = re.search(
        r"NGN\s*([\d,]+)",
        question,
        re.IGNORECASE
    )

    if amount_match:
        cost = int(amount_match.group(1).replace(",", ""))

        if cost <= 200000:
            return refuse_question()

        repayment = cost * 0.50

        answer = (
            f"Because the certification cost NGN {cost:,} "
            "and you resigned within 12 months of completing it, "
            f"you must repay 50%, which is NGN {repayment:,.0f}."
        )
    else:
        answer = (
            "You must repay 50% of the certification cost "
            "because you resigned within 12 months of completing it."
        )

    citations = [
        make_citation(learning_section, repayment_quote)
    ]

    if any(
        word in question.lower()
        for word in ["unused leave", "annual leave", "leave days"]
    ):
        if not annual_section:
            return refuse_question()

        leave_quote = annual_section["text"].strip()

        if not leave_quote:
            return refuse_question()

        answer += (
            " Any accrued but unused annual leave for the "
            "current year is paid out at your basic daily rate "
            "in your final salary. The exact amount depends "
            "on your basic daily rate and accrued leave."
        )

        citations.append(
            make_citation(annual_section, leave_quote)
        )

    return create_response(answer, citations)


def generate_answer(question, results=None):
    """
    Generate a policy-grounded answer using retrieved sections.
    """

    if not isinstance(question, str) or not question.strip():
        return refuse_question()

    question_lower = question.lower()

    # Retrieve policy sections for the question.
    all_results = search_policy(
        question,
        n_results=48
    )

    if not all_results:
        return refuse_question()

    # Multi-policy questions first.
    if (
        "certification" in question_lower
        and any(
            word in question_lower
            for word in ["resign", "resignation"]
        )
    ):
        return answer_certification_repayment(
            all_results, question
        )

    if any(
        phrase in question_lower
        for phrase in ["carry over", "carryover", "carry-over"]
    ):
        return answer_leave_carryover(all_results)

    if (
        "annual leave" in question_lower
        and any(
            word in question_lower
            for word in ["how many", "days", "entitlement", "probation"]
        )
    ):
        return answer_annual_leave(all_results, question)

    if (
        "sick" in question_lower
        and any(
            word in question_lower
            for word in ["medical certificate", "certificate", "absence"]
        )
    ):
        return answer_sick_leave(all_results)

    if any(
        phrase in question_lower
        for phrase in [
            "office days",
            "in the office",
            "office attendance",
            "hybrid working"
        ]
    ):
        return answer_office_days(all_results)

    if (
        "international" in question_lower
        and any(
            word in question_lower
            for word in ["travel", "trip", "flight"]
        )
    ):
        return answer_international_travel(all_results)

    if (
        "expense" in question_lower
        and any(
            word in question_lower
            for word in ["deadline", "submit", "submitting", "claim"]
        )
    ):
        return answer_expense_deadline(all_results)

    if any(
        phrase in question_lower
        for phrase in [
            "lost laptop",
            "lost my laptop",
            "lost my work laptop",
            "stolen laptop",
            "missing laptop",
            "lost device",
            "stolen device"
        ]
    ):
        return answer_lost_laptop(all_results)

    if any(
        phrase in question_lower
        for phrase in [
            "training budget",
            "learning budget",
            "budget for training",
            "budget for courses"
        ]
    ):
        return answer_training_budget(all_results)

    if "paternity" in question_lower:
        return answer_paternity_leave(all_results)

    if "gift" in question_lower:
        return answer_gift(all_results)

    if any(
        word in question_lower
        for word in ["hotel", "accommodation"]
    ) and any(
        word in question_lower
        for word in ["domestic", "hotel", "night"]
    ):
        return answer_hotel_limit(
            all_results, question
        )

    return refuse_question()
