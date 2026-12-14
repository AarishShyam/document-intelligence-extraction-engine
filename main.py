
from pathlib import Path
import json

from extractors.pdf_extractor import extract_pdf
from extractors.docx_extractor import extract_docx
from extractors.xlsx_extractor import extract_xlsx
from extractors.md_extractor import extract_md


documents = []

# Find PDF files
for file_path in Path("sample_documents").glob("*.pdf"):
    documents.append(("PDF", file_path))

# Find Word files
for file_path in Path("sample_documents").glob("*.docx"):
    documents.append(("DOCX", file_path))

# Find Excel files
for file_path in Path("sample_documents").glob("*.xlsx"):
    documents.append(("XLSX", file_path))

# Find Markdown files
for file_path in Path("sample_documents").glob("*.md"):
    documents.append(("MD", file_path))


# Extract information from all documents
for file_type, file_path in documents:

    try:
        if file_type == "PDF":
            extracted_data = extract_pdf(file_path)

        elif file_type == "DOCX":
            extracted_data = extract_docx(file_path)

        elif file_type == "XLSX":
            extracted_data = extract_xlsx(file_path)

        elif file_type == "MD":
            extracted_data = extract_md(file_path)

        output_path = Path("output") / f"extracted_{file_type.lower()}.json"

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(
                extracted_data,
                file,
                indent=4,
                ensure_ascii=False,
                default=str
            )

        print(f"{file_type} extraction completed!")
        print("File:", file_path.name)
        print("JSON saved to:", output_path)

    except Exception as error:
        print(f"Error processing {file_path.name}: {error}")

    print("--------------------------------")
