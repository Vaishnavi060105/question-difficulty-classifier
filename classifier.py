def classify_question(question):

    if len(question.split()) > 15:
        return "Hard"

    question = question.lower()

    hard_keywords = [
        "analyze",
        "algorithm",
        "complexity",
        "optimization"
    ]

    medium_keywords = [
        "explain",
        "compare",
        "difference"
    ]

    for word in hard_keywords:
        if word in question:
            return "Hard"

    for word in medium_keywords:
        if word in question:
            return "Medium"

    return "Easy"