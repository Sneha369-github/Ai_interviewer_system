import webbrowser
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Questions
questions = [
    "Tell me about yourself",
    "What is Python?",
    "Explain SQL joins",
    "What is Machine Learning?"
]

# Home/Login Page
@app.route('/')
def home():
    return render_template('login.html')

# Login
@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']
    password = request.form['password']

    return redirect('/dashboard')

# Register Page
@app.route('/register')
def register_page():
    return render_template('register.html')

# Register User
@app.route('/register', methods=['POST'])
def register():

    name = request.form['name']
    email = request.form['email']
    password = request.form['password']

    return redirect('/')

# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Interview Page
@app.route('/interview')
def interview():
    return render_template(
        'interview.html',
        question=questions[0]
    )

# Result Page
@app.route('/result')
def result():
    return render_template(
        'result.html',
        emotion="Confident",
        confidence=90,
        technical=85,
        total=88,
        suggestion="Excellent performance"
    )

# Submit Interview
@app.route('/submit', methods=['POST'])
def submit():

    name = request.form['name']
    answer = request.form['answer']

    return redirect('/result')

if __name__ == '__main__':
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)