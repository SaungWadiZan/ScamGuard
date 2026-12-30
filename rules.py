
# Bilingual Myanmar-English Scam Detection Rules

SCAM_RULES = {

    "urgency": [
        # English
        "act now",
        "immediately",
        "urgent",
        "within 24 hours",
        "limited time",
        "account will be suspended",

        # Burmese
        "အမြန်လုပ်ပါ",
        "ချက်ချင်း",
        "အခုလုပ်ပါ",
        "အမြန်ဆောင်ရွက်ပါ",
        "ယခုပင်",
        "အကောင့်ပိတ်သိမ်းမည်",
        "အကောင့်ပိတ်တော့မည်"
    ],

    "financial_request": [
        # English
        "send money",
        "transfer money",
        "bank account",
        "payment required",
        "make a payment",
        "pay now",

        # Burmese
        "ငွေလွှဲပါ",
        "ငွေပို့ပါ",
        "ငွေလွှဲပေးပါ",
        "ငွေပေးချေပါ",
        "ငွေသွင်းပါ",
        "ဘဏ်အကောင့်"
    ],

    "personal_information": [
        # English
        "password",
        "otp",
        "verification code",
        "bank details",
        "personal information",
        "account details",

        # Burmese
        "လျှို့ဝှက်နံပါတ်",
        "အတည်ပြုကုဒ်",
        "ကိုယ်ရေးအချက်အလက်",
        "စကားဝှက်",
        "အကောင့်အချက်အလက်"
    ],

    "suspicious_reward": [
        # English
        "you won",
        "free gift",
        "claim your prize",
        "congratulations",
        "reward winner",

        # Burmese
        "ဆုရရှိပါသည်",
        "လက်ဆောင်ရပါပြီ",
        "ဆုမဲပေါက်ပါသည်",
        "ဆုလက်ဆောင်",
        "ကံထူးရှင်"
    ],

    "impersonation": [
        # English
        "bank officer",
        "official account",
        "customer service",
        "government officer",
        "police officer",

        # Burmese
        "ရဲအရာရှိ",
        "ဘဏ်ဝန်ထမ်း",
        "အစိုးရဝန်ထမ်း",
        "တရားဝင်အကောင့်",
        "ဖောက်သည်ဝန်ဆောင်မှု"
    ]
}
