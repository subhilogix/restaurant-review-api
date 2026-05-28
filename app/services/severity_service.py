critical_keywords = [

    # FOOD SAFETY
    "spoiled",
    "rotten",
    "undercooked",
    "stale",
    "expired",
    "poison",
    "poisoned",
    "sick",
    "vomit",
    "vomiting",
    "diarrhea",
    "food poisoning",

    # HYGIENE
    "cockroach",
    "rat",
    "insect",
    "hair",
    "dirty",
    "filthy",
    "smelly",
    "contaminated",
    "bugs",

    # STAFF BEHAVIOR
    "rude",
    "disrespectful",
    "insulting",
    "harassed",
    "ignored",
    "abused",

    # SERVICE FAILURE
    "terrible",
    "awful",
    "worst",
    "horrible",
    "pathetic",
    "unacceptable",

    # SAFETY
    "unsafe",
    "fraud",
    "scam",

    # EXPERIENCE
    "disgusting",
    "nightmare"
]
complaint_keywords = [
    "slow",
    "late",
    "delay",
    "cold",
    "expensive",
    "noisy",
    "crowded",
    "average",
    "waiting",
    "poor",
    "bad service"
]


def classify_severity(
    text: str,
    sentiment_score: float
):

    text_lower = text.lower()

    # CHECK FOR CRITICAL WORDS
    critical_keyword_found = False
    
    for word in critical_keywords:

        if word in text_lower:
            critical_keyword_found = True
            break

    # CRITICAL
    if critical_keyword_found and sentiment_score <= -0.4:
        return "critical"

    # HIGH
    if sentiment_score <= -0.5:
        return "high"

    # MEDIUM
    if sentiment_score < 0.05:
        return "medium"
    # COMPLAINT DETECTION
    for word in complaint_keywords:

        if word in text_lower:

            if sentiment_score < 0.4:
                return "medium"
    # LOW
    return "low"