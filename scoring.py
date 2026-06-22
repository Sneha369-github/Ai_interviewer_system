def calculate_score(answer):

    answer = answer.lower().strip()

    # =========================
    # Confidence Score
    # =========================

    word_count = len(answer.split())

    confidence_score = word_count * 10

    if confidence_score > 100:
        confidence_score = 100

    # =========================
    # Technical Score
    # =========================

    keywords = [

        "python",
        "sql",
        "power bi",
        "excel",
        "project",
        "api",
        "database",
        "mysql",
        "flask",
        "html",
        "css",
        "javascript",
        "machine learning",
        "ai"

    ]

    technical_score = 0

    for word in keywords:

        if word in answer:

            technical_score += 15

    if technical_score > 100:
        technical_score = 100

    # =========================
    # Total Score
    # =========================

    total_score = (
        confidence_score +
        technical_score
    ) // 2

    # =========================
    # Suggestion
    # =========================

    if total_score >= 80:

        suggestion = "Excellent performance"

    elif total_score >= 60:

        suggestion = "Good technical knowledge"

    elif total_score >= 40:

        suggestion = "Average performance"

    else:

        suggestion = "Improve communication"

    return (
        confidence_score,
        technical_score,
        total_score,
        suggestion
    )