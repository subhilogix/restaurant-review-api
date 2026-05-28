def generate_auto_response(severity: str):

    responses = {

        "low":
        "Thank you for your feedback. We are glad you shared your experience with us.",

        "medium":
        "We appreciate your feedback and will work on improving your experience.",

        "high":
        "We sincerely apologize for your experience. Our team will review this issue carefully.",

        "critical":
        "We sincerely apologize for your experience. Your review has been flagged as critical and our support team has been alerted immediately."
    }

    return responses.get(
        severity,
        "Thank you for your feedback."
    )