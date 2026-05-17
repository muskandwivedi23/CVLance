from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_db = {
    "Python Developer": ["python", "flask", "django", "sql", "api"],
    "Java Developer": ["java", "spring", "hibernate", "sql"],
    "Data Analyst": ["python", "excel", "sql", "power bi", "tableau"]
}

def extract_text(pdf_file):

    text = ""

    try:

        reader = PyPDF2.PdfReader(pdf_file)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

        return text.lower()

    except:
        return ""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['resume']

    role = request.form['role']

    text = extract_text(file)

    required_skills = skills_db[role]

    found_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill in text:
            found_skills.append(skill)

        else:
            missing_skills.append(skill)

    ats_score = int((len(found_skills) / len(required_skills)) * 100)

    if ats_score >= 80:
        feedback = "Excellent Resume! Your profile matches the selected role very well."

    elif ats_score >= 50:
        feedback = "Good Resume! Adding a few more relevant skills can improve your ATS score."

    else:
        feedback = "Your resume needs improvement for this role. Try adding more relevant technical skills."

    return render_template(
        'result.html',
        role=role,
        score=ats_score,
        found=found_skills,
        missing=missing_skills,
        feedback=feedback
    )

if __name__ == '__main__':
    app.run(debug=True)