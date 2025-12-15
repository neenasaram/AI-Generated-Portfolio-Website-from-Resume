from llm_utils import call_llm

def generate_website_files(resume_text):

    prompt_1 = f"""
    Extract structured portfolio information from the resume:
    - Name
    - About section
    - Skills
    - Experience
    - Projects
    - Education

    Resume:
    {resume_text}

    Output in clean JSON format.
    """

    structured_data = call_llm(prompt_1)

    prompt_2 = f"""
    Using the following structured data, generate a clean portfolio website.

    Requirements:
    - Pure HTML, CSS, JS
    - Responsive design
    - Professional layout
    - No explanations, only code

    Data:
    {structured_data}

    Output format:
    ===HTML===
    ===CSS===
    ===JS===
    """

    website_code = call_llm(prompt_2)

    html = website_code.split("===HTML===")[1].split("===CSS===")[0]
    css = website_code.split("===CSS===")[1].split("===JS===")[0]
    js = website_code.split("===JS===")[1]

    return html.strip(), css.strip(), js.strip()
