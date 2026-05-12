import pdfplumber
import docx


skills_db = [
    'python',
    'java',
    'sql',
    'django',
    'flask',
    'machine learning',
    'react',
    'aws',
    'javascript',
    'html',
    'css',
    'data science',
    'tensorflow',
    'nodejs'
]


def extract_text(file_path):

    text = ''

    if file_path.endswith('.pdf'):

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted

    elif file_path.endswith('.docx'):

        doc = docx.Document(file_path)

        for para in doc.paragraphs:
            text += para.text

    return text.lower()


def detect_role(skills, text):

    text = text.lower()

    if (
        'python' in text or
        'django' in text or
        'flask' in text
    ):

        return 'Python Developer'

    elif (
        'react' in text or
        'javascript' in text or
        'html' in text or
        'css' in text
    ):

        return 'Frontend Developer'

    elif (
        'machine learning' in text or
        'tensorflow' in text or
        'data science' in text
    ):

        return 'AI / ML Engineer'

    elif 'java' in text:

        return 'Java Developer'

    elif 'aws' in text:

        return 'Cloud Engineer'

    elif 'nodejs' in text:

        return 'Backend Developer'

    else:

        return 'Software Developer'


def analyze_resume(text):

    found_skills = []

    for skill in skills_db:

        if skill in text:
            found_skills.append(skill)

    score = len(found_skills) * 10

    if score > 100:
        score = 100

    missing_skills = []

    for skill in skills_db:

        if skill not in found_skills:
            missing_skills.append(skill)

    role = detect_role(found_skills, text)

    suggestions = []

    if score < 50:
        suggestions.append(
            "Add more technical skills."
        )

    if 'projects' not in text:
        suggestions.append(
            "Add project experience."
        )

    if 'github' not in text:
        suggestions.append(
            "Add GitHub profile."
        )

    if 'linkedin' not in text:
        suggestions.append(
            "Add LinkedIn profile."
        )

    return {

        'score': score,

        'skills': found_skills,

        'missing_skills': missing_skills,

        'role': role,

        'suggestions': suggestions
    }


def calculate_job_match(
        resume_text,
        job_description
):

    resume_words = set(
        resume_text.split()
    )

    jd_words = set(
        job_description.lower().split()
    )

    matched_words = resume_words.intersection(
        jd_words
    )

    if len(jd_words) == 0:
        return 0

    match_percentage = int(
        (len(matched_words) / len(jd_words)) * 100
    )

    if match_percentage > 100:
        match_percentage = 100

    return match_percentage