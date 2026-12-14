
from pathlib import Path
from docx import Document


def extract_docx(file_path):

    document = Document(file_path)

    extracted_data = {
        "source": Path(file_path).name,
        "content_type": "DOCX",
        "status": "success",
        "extracted_content": []
    }

    current_section = "Introduction"

    for index, paragraph in enumerate(document.paragraphs, start=1):

        text = paragraph.text.strip()

        if not text:
            continue

        style = paragraph.style.name

        if style.startswith("Heading"):
            current_section = text
            content_type = "heading"
        else:
            content_type = "paragraph"

        extracted_data["extracted_content"].append({
            "type": content_type,
            "text": text,
            "source_location": {
                "section": current_section,
                "paragraph_number": index
            }
        })

    return extracted_data
