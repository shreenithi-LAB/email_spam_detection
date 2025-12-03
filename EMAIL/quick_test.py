from spam_detector import EmailSpamDetector

# Quick test script
detector = EmailSpamDetector()

# Test emails
test_emails = [
    "URGENT! You've won $1000000! Click here now!",
    "Hi, how are you doing today?",
    "FREE MONEY! No strings attached!",
    "Meeting scheduled for tomorrow at 3 PM",
    "CONGRATULATIONS! You are the WINNER of our lottery!",
    "Please review the attached document for our meeting"
]

print("Email Spam Detection - Quick Test")
print("=" * 40)

for email in test_emails:
    result = detector.predict(email)
    print(f"\nEmail: {email}")
    print(f"Result: {result['prediction'].upper()}")
    print(f"Spam Probability: {result['spam_probability']}%")
    print(f"Confidence: {result['confidence']}%")
    print(f"Spam Score: {result['spam_score']}")
    print("-" * 40)