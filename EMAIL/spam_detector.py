import re

class EmailSpamDetector:
    def __init__(self):
        self.spam_keywords = [
            'urgent', 'winner', 'congratulations', 'free', 'money', 'cash', 'prize',
            'lottery', 'click here', 'act now', 'limited time', 'offer', 'deal',
            'million', 'thousand', '$', 'win', 'selected', 'special', 'amazing',
            'incredible', 'guarantee', 'risk free', 'no strings', 'work from home',
            'make money', 'get rich', 'investment', 'opportunity', 'claim', 'bonus',
            'viagra', 'pharmacy', 'pills', 'medication', 'discount', 'cheap',
            'save money', 'earn money', 'financial freedom', 'debt', 'credit',
            'loan', 'mortgage', 'refinance', 'casino', 'gambling', 'bet',
            'weight loss', 'lose weight', 'diet pills', 'miracle', 'instant',
            'limited offer', 'expires', 'hurry', 'now only', 'order now',
            'call now', 'dont miss', 'exclusive', 'secret', 'hidden',
            'breakthrough', 'revolutionary', 'guaranteed', 'promise', 'results',
            'income', 'profit', 'earnings', 'wealthy', 'rich', 'millionaire'
        ]
        
        self.spam_patterns = [
            r'\b(urgent|winner|free)\b.*!+',
            r'\$[0-9,]+',
            r'\b(click here|act now|call now|order now)\b',
            r'!{2,}',
            r'\b(congratulations|selected|winner)\b',
            r'\b(viagra|pills|medication)\b',
            r'\b(casino|gambling|lottery)\b',
            r'\b(make.*money|earn.*money|get.*rich)\b',
            r'\b(limited.*time|limited.*offer)\b',
            r'\b(guarantee|guaranteed)\b',
            r'[A-Z]{10,}',  # Long sequences of capital letters
            r'\b(100%|percent)\b.*\b(free|guaranteed)\b'
        ]
    
    def calculate_spam_score(self, email_text):
        """Calculate spam score based on keywords and patterns"""
        email_lower = email_text.lower()
        score = 0
        
        # Check for spam keywords (higher weight for certain keywords)
        high_priority_keywords = ['free', 'money', 'cash', 'winner', 'lottery', 'urgent', 'viagra']
        for keyword in self.spam_keywords:
            if keyword in email_lower:
                if keyword in high_priority_keywords:
                    score += 2  # Higher score for critical spam words
                else:
                    score += 1
        
        # Check for spam patterns
        for pattern in self.spam_patterns:
            if re.search(pattern, email_text, re.IGNORECASE):
                score += 2
        
        # Additional scoring factors
        exclamation_count = len(re.findall(r'!', email_text))
        if exclamation_count > 2:
            score += min(exclamation_count - 2, 3)  # Cap at 3 extra points
        
        # Check for ALL CAPS (more than 50% of text)
        caps_ratio = sum(1 for c in email_text if c.isupper()) / max(len(email_text), 1)
        if caps_ratio > 0.5:
            score += 3
        
        # Check for suspicious email characteristics
        if len(email_text) < 20:  # Very short emails are often spam
            score += 1
        
        # Check for multiple dollar signs or numbers
        if len(re.findall(r'\$', email_text)) > 1:
            score += 2
            
        return score
    
    def predict(self, email_text):
        """Predict if an email is spam or not"""
        spam_score = self.calculate_spam_score(email_text)
        
        # Lower threshold for better spam detection
        is_spam = spam_score >= 2
        
        # Enhanced probability calculation
        if spam_score == 0:
            spam_probability = 5
        elif spam_score == 1:
            spam_probability = 25
        elif spam_score == 2:
            spam_probability = 50
        elif spam_score <= 4:
            spam_probability = 75
        else:
            spam_probability = min(95, 75 + (spam_score - 4) * 5)
        
        prediction = 'spam' if is_spam else 'ham'
        confidence = spam_probability if is_spam else (100 - spam_probability)
        
        return {
            'prediction': prediction,
            'spam_probability': round(spam_probability, 2),
            'confidence': round(confidence, 2),
            'spam_score': spam_score
        }

def main():
    detector = EmailSpamDetector()
    
    print("Email Spam Detection System")
    print("-" * 30)
    
    while True:
        print("\nOptions:")
        print("1. Check email for spam")
        print("2. Exit")
        
        choice = input("\nEnter your choice (1-2): ").strip()
        
        if choice == '1':
            email_text = input("\nEnter email text to check: ").strip()
            if email_text:
                result = detector.predict(email_text)
                print(f"\nResult: {result['prediction'].upper()}")
                print(f"Spam Probability: {result['spam_probability']}%")
                print(f"Confidence: {result['confidence']}%")
                print(f"Spam Score: {result['spam_score']}")
            else:
                print("Please enter valid email text")
        
        elif choice == '2':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()