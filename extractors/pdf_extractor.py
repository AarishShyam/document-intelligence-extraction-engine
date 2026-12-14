import fitz
import pdfplumber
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

        # Extract normal text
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

    # Extract tables using pdfplumber
    with pdfplumber.open(file_path) as pdf_file:

        for page_number, page in enumerate(pdf_file.pages, start=1):

            tables = page.extract_tables()

            for table_number, table in enumerate(tables, start=1):

                extracted_data["extracted_content"].append({
                    "type": "table",
                    "rows": table,
                    "source_location": {
                        "page": page_number,
                        "table_number": table_number
                    }
                })

    return extracted_data