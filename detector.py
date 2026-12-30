from rules import SCAM_RULES


def detect_scam(message):

    message = message.lower()

    detected_patterns = []

    for category, keywords in SCAM_RULES.items():

        for keyword in keywords:

            if keyword.lower() in message:

                detected_patterns.append({
                    "category": category,
                    "keyword": keyword
                })

    risk_score = min(len(detected_patterns) * 20, 100)

    if risk_score >= 60:
        risk_level = "High Risk"
    elif risk_score >= 20:
        risk_level = "Medium Risk"
    else:
        risk_level = "Low Risk"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detected_patterns": detected_patterns
    }
