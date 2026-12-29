import re
import pdfplumber

def parse_resume(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

    emails = re.findall(r'[\w.+-]+@[\w-]+\.[\w.-]+', text)

    phones = re.findall(r'\b(?:\+91[\s-]?)?[6-9]\d{9}\b', text)

    skills_list = [
        "Python", "Java", "C", "C++",
        "HTML", "CSS", "JavaScript",
        "SQL", "Flask", "Machine Learning"
    ]

    skills = [
        skill for skill in skills_list
        if skill.lower() in text.lower()
    ]

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    name = lines[0] if lines else "Not found"
    return {
    
    "Name:", name,
   "Email:", emails[0] if emails else "Not found"
   "Phone:", phones[0] if phones else "Not found"
    "Skills:", ", ".join(skills) if skills else "Not found"
    }
