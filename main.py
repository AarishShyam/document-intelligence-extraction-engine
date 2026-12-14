
from pathlib import Path
import json

from extractors.pdf_extractor import extract_pdf
from extractors.docx_extractor import extract_docx
from extractors.xlsx_extractor import extract_xlsx
from extractors.md_extractor import extract_md


extractors = {
    ".pdf": ("PDF", extract_pdf),
    ".docx": ("DOCX", extract_docx),
    ".xlsx": ("XLSX", extract_xlsx),
    ".md": ("MD", extract_md)
}

sample_folder = Path("sample_documents")
output_folder = Path("output")

if not sample_folder.exists():
    print("Error: sample_documents folder not found.")
    raise SystemExit(1)

output_folder.mkdir(exist_ok=True)

for file_path in sample_folder.iterdir():

    if not file_path.is_file():
        continue

    extension = file_path.suffix.lower()

    if extension not in extractors:
        print(f"Unsupported file: {file_path.name}")
        print("--------------------------------")
        continue

    file_type, extractor = extractors[extension]

    output_name = f"extracted_{file_path.stem}.json"
    output_path = output_folder / output_name

    try:
        extracted_data = extractor(file_path)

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
        error_data = {
            "source": file_path.name,
            "content_type": file_type,
            "status": "failed",
            "error": str(error),
            "extracted_content": []
        }

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(error_data, file, indent=4)

        print(f"Extraction failed: {file_path.name}")
        print("Reason:", error)

    print("--------------------------------")
