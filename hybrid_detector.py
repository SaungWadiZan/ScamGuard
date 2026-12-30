import joblib

from detector import detect_scam

# Load trained ML model
ml_model = joblib.load("models/scam_ml_model.pkl")


def detect_hybrid(message):

    # 1. Rule-based detection
    rule_result = detect_scam(message)

    rule_score = rule_result["risk_score"]

    # 2. Machine learning detection
    probabilities = ml_model.predict_proba([message])[0]

    classes = ml_model.classes_

    scam_index = list(classes).index("scam")

    ml_probability = probabilities[scam_index]

    ml_score = round(ml_probability * 100)

    ml_prediction = ml_model.predict([message])[0]

    # 3. Combine results
    combined_score = round(
        (rule_score * 0.5) + (ml_score * 0.5)
    )

    # 4. Determine final risk level
    if combined_score >= 60:
        risk_level = "High Risk"

    elif combined_score >= 30:
        risk_level = "Medium Risk"

    else:
        risk_level = "Low Risk"

    # 5. Return results
    return {
        "message": message,
        "risk_score": combined_score,
        "risk_level": risk_level,

        "rule_based": {
            "risk_score": rule_score,
            "detected_patterns": rule_result[
                "detected_patterns"
            ]
        },

        "machine_learning": {
            "prediction": ml_prediction,
            "scam_probability": ml_score
        }
    }


# Test the hybrid detector
if __name__ == "__main__":

    test_messages = [
        "Your bank account will be suspended. Send money now.",

        "မနက်ဖြန် ကျောင်းတက်ရမည်။",

        "Your account ပိတ်တော့မည်။ ငွေလွှဲပေးပါ။",

        "Congratulations! သင်သည် ဆုမဲပေါက်ပါသည်။"
    ]

    for message in test_messages:

        result = detect_hybrid(message)

        print("\n================================")
        print("Message:", result["message"])

        print("Final Risk:", result["risk_level"])
        print("Combined Score:", result["risk_score"])

        print(
            "Rule Score:",
            result["rule_based"]["risk_score"]
        )

        print(
            "ML Scam Probability:",
            result["machine_learning"]["scam_probability"]
        )

        print(
            "ML Prediction:",
            result["machine_learning"]["prediction"]
        )

        print(
            "Detected Patterns:",
            result["rule_based"]["detected_patterns"]
        )
