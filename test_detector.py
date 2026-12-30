from detector import detect_scam

message = """
Your account is blocked! Act now.
Send money to verify your bank account.
"""

result = detect_scam(message)

print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])
print("Detected Patterns:")

for pattern in result["detected_patterns"]:
    print(pattern)
