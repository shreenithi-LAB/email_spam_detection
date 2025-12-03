# Email Spam Detector Web Application

A modern web-based email spam detection system with an intuitive interface.

## Features
- 🛡️ Real-time spam detection
- 🎨 Modern, responsive web interface
- 📊 Detailed analysis with confidence scores
- ⚡ Fast keyword-based detection
- 📱 Mobile-friendly design

## Installation

1. Install Flask:
```bash
pip install Flask==2.3.3
```

2. Run the web application:
```bash
python app.py
```

3. Open your browser and go to:
```
http://localhost:5000
```

## Usage
1. Enter or paste email content in the text area
2. Click "Check for Spam" button
3. View the results with spam probability and confidence scores

## Files Structure
```
EMAIL/
├── app.py              # Flask web application
├── spam_detector.py    # Core spam detection logic
├── templates/
│   └── index.html      # Web interface
├── static/
│   └── style.css       # Styling
├── quick_test.py       # Command line testing
└── requirements.txt    # Dependencies
```

## How It Works
The detector uses keyword-based analysis to identify spam patterns:
- Common spam keywords (urgent, free, money, winner, etc.)
- Suspicious patterns (multiple !, $amounts, ALL CAPS)
- Scoring system that calculates spam probability