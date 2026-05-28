from flask import Flask, render_template, request, redirect, session
import sqlite3
import random
import PyPDF2
import docx

app = Flask(__name__)
app.secret_key = "secret123"

# ================= DATABASE =================
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ================= LOGIN PAGE =================
@app.route('/')
def login_page():
    return render_template("login.html")

# ================= REGISTER PAGE =================
@app.route('/register_page')
def register_page():
    return render_template("register.html")

# ================= REGISTER =================
@app.route('/register', methods=['POST'])
def register():
    user = request.form['username']
    pwd = request.form['password']

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    try:
        c.execute("INSERT INTO users(username,password) VALUES(?,?)", (user, pwd))
        conn.commit()
        msg = "Registered Successfully!"
    except:
        msg = "User already exists!"

    conn.close()
    return render_template("register.html", message=msg)

# ================= LOGIN =================
@app.route('/login', methods=['POST'])
def login():
    user = request.form['username']
    pwd = request.form['password']

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE username=? AND password=?", (user, pwd))
    result = c.fetchone()

    conn.close()

    if result:
        session['user'] = user
        return redirect('/upload_page')
    else:
        return render_template("login.html", message="Invalid Login!")

# ================= UPLOAD PAGE =================
@app.route('/upload_page')
def upload_page():
    return render_template("index.html")

# ================= RESUME TEXT EXTRACTION =================
def extract_text(file):

    filename = file.filename.lower()

    if filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    elif filename.endswith(".docx"):
        doc = docx.Document(file)
        text = ""
        for para in doc.paragraphs:
            text += para.text + " "
        return text

    elif filename.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")

    return ""

# ================= START INTERVIEW =================
@app.route('/start', methods=['POST'])
def start():

    file = request.files.get("resume")
    company = request.form.get("company", "Google")

    resume_text = extract_text(file)
    print("RESUME TEXT:", resume_text)

    last_score = session.get("last_score", 0)

    if last_score < 2:
        level = "easy"
    elif last_score < 4:
        level = "medium"
    else:
        level = "hard"

    questions = generate_questions(resume_text, company, level)

    session['questions'] = questions

    return render_template("interview.html", questions=questions)

# ================= SUBMIT =================
@app.route('/submit', methods=['POST'])
def submit():

    questions = session.get("questions", [])

    answers = []
    for i in range(len(questions)):
        answers.append(request.form.get(f"answer{i}"))

    result = evaluate_answers(questions, answers)

    history = session.get("history", [])

    history.append({
        "score": result["score"],
        "total": result["total"],
        "questions": questions,
        "answers": answers,
        "feedback": result["feedback"],
        "correctness": result["correctness"]
    })

    session["history"] = history
    session["last_score"] = result["score"]

    return redirect('/dashboard')

# ================= DASHBOARD =================
@app.route('/dashboard')
def dashboard():

    history = session.get("history", [])
    scores = [h["score"] for h in history]

    trend = "No Data"

    if len(scores) >= 2:
        if scores[-1] > scores[-2]:
            trend = "Improved 📈"
        elif scores[-1] < scores[-2]:
            trend = "Decreased 📉"
        else:
            trend = "Same ➖"

    return render_template("dashboard.html",
                           history=history,
                           scores=scores,
                           trend=trend)

# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ================= QUESTION GENERATOR =================
def generate_questions(text, company, level):

    text = text.lower()

    keywords = {
        "python": ["python"],
        "java": ["java"],
        "sql": ["sql", "mysql"],
        "ml": ["machine learning", "ml"],
        "flask": ["flask"],
        "web": ["html", "css", "javascript"]
    }

    skills = []
    for skill, words in keywords.items():
        if any(w in text for w in words):
            skills.append(skill)

    question_bank = {
        "python": [
            ("Explain Python data types", ["list", "dict", "tuple"]),
            ("Explain decorators", ["function", "wrapper"]),
            ("Explain GIL", ["thread", "lock"]),
            ("What are generators?", ["yield"])
        ],
        "sql": [
            ("Explain joins", ["inner", "left"]),
            ("What is indexing?", ["performance"]),
            ("Explain normalization", ["redundancy"]),
            ("WHERE vs HAVING", ["group"])
        ],
        "ml": [
            ("Explain overfitting", ["training"]),
            ("Bias vs variance", ["error"]),
            ("Supervised learning", ["labeled"]),
            ("ML pipeline", ["data"])
        ],
        "flask": [
            ("What is Flask?", ["framework"]),
            ("Routing in Flask", ["url"]),
            ("Sessions in Flask", ["cookie"]),
            ("Deploy Flask app", ["server"])
        ],
        "web": [
            ("What is HTML?", ["structure"]),
            ("Explain DOM", ["tree"]),
            ("Frontend vs Backend", ["client"]),
            ("Rendering process", ["html"])
        ]
    }

    qa_pairs = []

    for skill in skills:
        if skill in question_bank:
            qa_pairs.extend(random.sample(question_bank[skill], 2))

    if level == "medium":
        qa_pairs.append(("Explain your project deeply", ["project", "problem"]))
    elif level == "hard":
        qa_pairs.append(("Design scalable system", ["scale", "performance"]))

    qa_pairs.extend([
        (f"Why do you want to join {company}?", ["career", "growth"]),
        (f"What do you know about {company}?", ["company", "product"]),
        (f"How will your skills help {company}?", ["skills"])
    ])

    random.shuffle(qa_pairs)

    qa_pairs = qa_pairs[:8]

    questions = [q for q, _ in qa_pairs]
    expected = [k for _, k in qa_pairs]

    session['expected'] = expected

    return questions

# ================= EVALUATION =================
def evaluate_answers(questions, answers):

    expected = session.get("expected", [])

    score = 0
    feedback = []
    correctness = []

    for i, ans in enumerate(answers):

        if not ans or ans.strip() == "":
            feedback.append("No answer")
            correctness.append("wrong")
            continue

        ans_lower = ans.lower()
        keys = expected[i] if i < len(expected) else []

        match = sum(1 for k in keys if k in ans_lower)

        if match == 0:
            feedback.append("Weak answer")
            correctness.append("wrong")

        elif match == 1:
            feedback.append("Partial answer")
            correctness.append("partial")

        else:
            feedback.append("Good answer")
            correctness.append("correct")
            score += 1

    return {
        "score": score,
        "total": len(questions),
        "feedback": feedback,
        "correctness": correctness
    }

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)