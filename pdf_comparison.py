
import fitz
import tempfile
from pathlib import Path

from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle
)
from reportlab.lib import colors

from extractors.pdf_extractor import extract_pdf


def create_test_pdf(file_path):

    expected_rows = [
        ["Name", "Subject", "Marks"],
        ["Aarish", "Mathematics", "92"],
        ["Rahul", "Physics", "85"]
    ]

    table = Table(expected_rows)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER")
    ]))

    document = SimpleDocTemplate(str(file_path))
    document.build([table])

    return expected_rows


def baseline_extraction(file_path):

    pdf = fitz.open(file_path)

    extracted_text = ""

    for page in pdf:
        extracted_text += page.get_text("text")

    pdf.close()

    return extracted_text


def compare_extraction():

    with tempfile.TemporaryDirectory() as temp:
        pdf_path = Path(temp) / "comparison.pdf"

        expected_rows = create_test_pdf(pdf_path)

        # Original approach: text-only extraction
        baseline_text = baseline_extraction(pdf_path)

        # Improved approach: text and structured table extraction
        improved_result = extract_pdf(pdf_path)

        improved_tables = [
            item["rows"]
            for item in improved_result["extracted_content"]
            if item["type"] == "table"
        ]

        baseline_table_count = 0

        improved_matching_rows = 0

        if improved_tables:
            for expected_row in expected_rows:
                if expected_row in improved_tables[0]:
                    improved_matching_rows += 1

        print("\nPDF EXTRACTION COMPARISON")
        print("=" * 45)

        print("\nBASELINE: PyMuPDF text-only extraction")
        print("Text extracted:", bool(baseline_text.strip()))
        print("Structured tables detected:", baseline_table_count)

        print("\nIMPROVED: PyMuPDF + pdfplumber")
        print("Text extracted:",
              any(item["type"] == "text"
                  for item in improved_result["extracted_content"]))
        print("Structured tables detected:", len(improved_tables))

        print(
            "Correct table rows:",
            f"{improved_matching_rows}/{len(expected_rows)}"
        )

        print("\nCONCLUSION")

        if improved_matching_rows == len(expected_rows):
            print("Improved extraction successfully reconstructed the table.")
        else:
            print("Some expected table rows were not reconstructed.")

        print("=" * 45)


if __name__ == "__main__":
    compare_extraction()
