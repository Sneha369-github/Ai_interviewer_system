import pdfplumber

def extract_resume_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text


def extract_skills(text):

    skills_list = [
        "python",
        "sql",
        "java",
        "html",
        "css",
        "javascript",
        "machine learning",
        "flask",
        "mysql"
    ]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills