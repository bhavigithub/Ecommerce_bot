def is_question_allowed(question: str) -> bool:
    """
    Allow only return/refund/replacement related questions
    """
    keywords = [
        "return",
        "refund",
        "replace",
        "replacement",
        "damaged",
        "defective",
        "money back"
    ]

    question = question.lower()
    return any(keyword in question for keyword in keywords)
