import joblib

model = joblib.load("models/scam_ml_model.pkl")

test_messages = [

    # English scam
    "Your bank account is blocked. Send your OTP immediately.",

    # English legitimate
    "Your university examination starts tomorrow morning.",

    # Burmese scam
    "သင့်အကောင့်ပိတ်တော့မည်။ ယခုပင် ငွေလွှဲပေးပါ။",

    # Burmese legitimate
    "မနက်ဖြန် ကျောင်းတက်ရမည်။",

    # Mixed-language scam
    "Your account ပိတ်တော့မည်။ Verify your OTP now.",

    # Mixed-language legitimate
    "မနက်ဖြန် meeting ကို online မှ တက်ရောက်ပါ။",

    # Less obvious scam
    "You have been selected for a special reward. Pay the fee to receive it.",

    # Normal financial message
    "Your monthly electricity bill is available online."
]

print("\n===== NEW MODEL TESTING =====")

for message in test_messages:

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    scam_index = list(model.classes_).index("scam")

    scam_probability = round(
        probabilities[scam_index] * 100
    )

    print("\nMessage:", message)
    print("Prediction:", prediction)
    print("Scam Probability:", str(scam_probability) + "%")