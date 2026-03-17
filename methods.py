import os
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Dict, List
from fpdf import FPDF  # pip install fpdf

# Load API key from .env
load_dotenv(dotenv_path="API_KEY.env")

class TracksSchema(BaseModel):
    tracks: Dict[str, List[str]]

def get_tracks() -> TracksSchema:
    """Return all tech tracks categorized by field"""
    tracks = {
        "Software & Development": [
            "Software Engineering", "Front‑end Development", "Back‑end Development",
            "Full‑Stack Development", "Mobile App Development", "Web Development",
            "Game Development", "DevOps Engineering", "QA/Test Engineering",
            "Embedded Systems Development"
        ],
        "Data & Analytics": [
            "Data Science", "Data Analytics", "Data Engineering", "Business Intelligence",
            "Big Data Specialist", "Statistical Analyst"
        ],
        "Artificial Intelligence & Machine Learning": [
            "Machine Learning Engineer", "AI Engineer", "Computer Vision Engineer",
            "NLP (Natural Language Processing) Engineer", "Deep Learning Specialist", "AI/ML Researcher"
        ],
        "Cybersecurity & Information Security": [
            "Cybersecurity Analyst", "Ethical Hacker/Penetration Tester", "Incident Response Analyst",
            "Security Architect", "Firewall & Network Security Specialist", "Information Security Manager"
        ],
        "Cloud & Infrastructure": [
            "Cloud Engineer", "Cloud Solutions Architect", "Systems Administrator",
            "Network Engineer", "Site Reliability Engineer (SRE)", "DevOps Engineer", "IT Support Specialist"
        ],
        "UX, Design & Creative Tech": [
            "UX/UI Designer", "Graphic Designer", "Interaction Designer",
            "Product Designer", "Motion Graphics Specialist"
        ],
        "Product & Project Management": [
            "Product Manager", "Project Manager", "Scrum Master", "Agile Coach", "Technical Program Manager"
        ],
        "Emerging Tech & Innovation": [
            "Blockchain Developer", "IoT (Internet of Things) Specialist",
            "AR/VR Developer", "Quantum Computing Researcher", "Robotics Engineer"
        ],
        "Business & Tech Operations": [
            "Business Analyst", "Technical Consultant", "Customer Success Manager",
            "Digital Marketing Specialist", "Growth Marketing/SEO", "Sales Engineer"
        ],
        "Leadership & Strategic Roles": [
            "Technical Team Lead", "Engineering Manager", "CTO (Chief Technology Officer)",
            "CISO (Chief Information Security Officer)", "VP of Engineering"
        ]
    }
    return TracksSchema(tracks=tracks)

# Temporary roadmap for testing
def prompt(track: str) -> str:
    return f"""
## Roadmap for {track}

### Beginner
• Learn basics of {track}
• Explore introductory tutorials
• Complete a mini project
**Challenge:** Build a small project applying basic concepts

### Intermediate
• Take intermediate courses
• Work on real-world examples
• Collaborate with others
**Challenge:** Contribute to an open-source project or replicate a real-world scenario

### Advanced
• Master advanced techniques and frameworks
• Build portfolio-ready projects
• Prepare for interviews and certifications
**Challenge:** Complete a capstone project that combines all learned skills
"""

# -----------------------------
# PDF Conversion Function
# -----------------------------
# def convert_to_pdf(text: str) -> bytes:
#     from fpdf import FPDF

#     # Replace Unicode bullets with dash
#     text = text.replace("•", "-")

#     pdf = FPDF()
#     pdf.add_page()
#     pdf.set_auto_page_break(auto=True, margin=15)

#     pdf.set_font("Arial", 'B', 16)
#     lines = text.splitlines()
#     for line in lines:
#         line = line.strip()
#         if not line:
#             continue
#         if line.startswith("##"):
#             pdf.set_font("Arial", 'B', 16)
#             pdf.ln(5)
#             pdf.multi_cell(0, 10, line.replace("## ", ""))
#             pdf.ln(2)
#         elif line.startswith("###"):
#             pdf.set_font("Arial", 'B', 14)
#             pdf.ln(3)
#             pdf.multi_cell(0, 8, line.replace("### ", ""))
#         elif line.startswith("-"):
#             pdf.set_font("Arial", '', 12)
#             pdf.multi_cell(0, 7, line)
#         else:
#             pdf.set_font("Arial", '', 12)
#             pdf.multi_cell(0, 7, line)

#     # Return PDF bytes
#     pdf_bytes = pdf.output(dest='S').encode('latin1')
#     return pdf_bytes


def convert_to_pdf(text: str) -> bytes:
    from fpdf import FPDF

    # Replace Unicode bullets with ASCII dash
    text = text.replace("•", "-")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", 'B', 16)

    lines = text.splitlines()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("##"):
            pdf.set_font("Arial", 'B', 16)
            pdf.ln(5)
            pdf.multi_cell(0, 10, line.replace("## ", ""))
            pdf.ln(2)
        elif line.startswith("###"):
            pdf.set_font("Arial", 'B', 14)
            pdf.ln(3)
            pdf.multi_cell(0, 8, line.replace("### ", ""))
        elif line.startswith("-"):
            pdf.set_font("Arial", '', 12)
            pdf.multi_cell(0, 7, line)
        else:
            pdf.set_font("Arial", '', 12)
            pdf.multi_cell(0, 7, line)

    pdf_bytes = pdf.output(dest='S').encode('latin1')
    return pdf_bytes