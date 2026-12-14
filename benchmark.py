
import sys
import tempfile
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
from reportlab.lib.styles import getSampleStyleSheet

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from extractors.pdf_extractor import extract_pdf
from extractors.docx_extractor import extract_docx
from extractors.xlsx_extractor import extract_xlsx
from extractors.md_extractor import extract_md


def create_test_documents(folder):

    # Create PDF
    pdf_path = folder / "benchmark.pdf"
    styles = getSampleStyleSheet()

    pdf_content = [
        Paragraph("Student Report", styles["Title"]),
        Paragraph("Student Name: Aarish", styles["Normal"]),
        Table([
            ["Name", "Marks"],
            ["Aarish", "92"],
            ["Rahul", "85"]
        ])
    ]

    SimpleDocTemplate(str(pdf_path)).build(pdf_content)

    # Create DOCX
    docx_path = folder / "benchmark.docx"

    document = Document()
    document.add_heading("Student Report", level=1)
    document.add_paragraph("Student Name: Aarish")
    document.save(docx_path)

    # Create XLSX
    xlsx_path = folder / "benchmark.xlsx"

    workbook = Workbook()
    sheet = workbook.active
    sheet.append(["Name", "Marks"])
    sheet.append(["Aarish", 92])
    sheet.append(["Rahul", 85])
    workbook.save(xlsx_path)
    workbook.close()

    # Create Markdown
    md_path = folder / "benchmark.md"

    md_path.write_text(
        "# Student Report\n\nStudent Name: Aarish\n",
        encoding="utf-8"
    )

    return {
        "PDF": (pdf_path, extract_pdf, ["Student Report", "Aarish", "92", "85"]),
        "DOCX": (docx_path, extract_docx, ["Student Report", "Aarish"]),
        "XLSX": (xlsx_path, extract_xlsx, ["Aarish", "92", "85"]),
        "Markdown": (md_path, extract_md, ["Student Report", "Aarish"])
    }


def main():

    total_checks = 0
    passed_checks = 0

    with tempfile.TemporaryDirectory() as temp:
        documents = create_test_documents(Path(temp))

        print("\nDOCUMENT EXTRACTION BENCHMARK")
        print("=" * 40)

        for file_type, (path, extractor, expected_values) in documents.items():

            result = extractor(path)

            extracted_text = str(result["extracted_content"])

            checks = 0

            for expected in expected_values:
                total_checks += 1
                checks += 1

                if expected.lower() in extracted_text.lower():
                    passed_checks += 1
                else:
                    print(f"{file_type}: Missing expected value: {expected}")

            print(
                f"{file_type}: "
                f"{sum(value.lower() in extracted_text.lower() for value in expected_values)}"
                f"/{checks} checks passed"
            )

    accuracy = (passed_checks / total_checks) * 100

    print("=" * 40)
    print(f"Total checks: {total_checks}")
    print(f"Passed checks: {passed_checks}")
    print(f"Failed checks: {total_checks - passed_checks}")
    print(f"Extraction coverage: {accuracy:.2f}%")


if __name__ == "__main__":
    main()
