from flask import Flask, render_template, request, jsonify
from spam_detector import EmailSpamDetector

app = Flask(__name__)
detector = EmailSpamDetector()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check_spam', methods=['POST'])
def check_spam():
    data = request.get_json()
    email_text = data.get('email_text', '')
    
    if not email_text.strip():
        return jsonify({'error': 'Please enter email text'})
    
    result = detector.predict(email_text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)