from docx import Document
from docx.shared import Inches, Pt
from datetime import datetime


def export_report(incident, findings, actions, ai_analysis):

    document = Document()

    # Document title
    title = document.add_heading(
        "HSE INCIDENT INVESTIGATION REPORT", 0
    )
    title.alignment = 1

    document.add_paragraph(
        f"Generated on: {datetime.now().strftime('%d %B %Y, %H:%M')}"
    )

    def add_section(heading, content):
        document.add_heading(heading, level=1)

        if isinstance(content, dict):
            for key, value in content.items():
                document.add_paragraph(
                    f"{key.replace('_', ' ').title()}: {value}"
                )

        elif isinstance(content, list):
            for item in content:
                document.add_paragraph(str(item), style="List Bullet")

        else:
            document.add_paragraph(str(content))

    add_section("1. Incident Details", incident)
    add_section("2. 5M Investigation Findings", findings)
    add_section("3. Corrective and Preventive Actions", actions)
    add_section("4. AI Investigation Analysis", ai_analysis)

    document.add_paragraph(
        "\nNote: AI-generated findings are recommendations "
        "and must be verified by a competent HSE investigator."
    )

    filename = "HSE_Incident_Investigation_Report.docx"
    document.save(filename)

    return filename