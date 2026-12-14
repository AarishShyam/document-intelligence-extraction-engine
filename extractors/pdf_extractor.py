
import fitz
from pathlib import Path


def extract_pdf(file_path):

    pdf = fitz.open(file_path)

    extracted_data = {
        "source": Path(file_path).name,
        "content_type": "PDF",
        "status": "success",
        "extracted_content": []
    }

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text").strip()

        if text:
            extracted_data["extracted_content"].append({
                "type": "text",
                "text": text,
                "source_location": {
                    "page": page_number
                }
            })

    pdf.close()

    return extracted_data
