from flask import Flask, render_template, request
from generate_captcha import generate_captcha

app = Flask(__name__)
captcha_text = ''

@app.route('/')
def index():
    global captcha_text
    captcha_text = generate_captcha()
    return render_template('captcha.html')

@app.route('/verify', methods=['POST'])
def verify():
    user_input = request.form['captcha']
    if user_input.upper() == captcha_text:
        return "✅ CAPTCHA passed"
    return "❌ CAPTCHA failed"

if __name__ == '__main__':
    app.run(debug=True)
