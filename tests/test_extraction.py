
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from extractors.pdf_extractor import extract_pdf
from extractors.docx_extractor import extract_docx
from extractors.xlsx_extractor import extract_xlsx
from extractors.md_extractor import extract_md


class TestDocumentExtraction(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.test_folder = Path(cls.temp_dir.name)

        # Create a synthetic PDF
        cls.pdf_path = cls.test_folder / "test.pdf"

        styles = getSampleStyleSheet()

        pdf_table = Table([
            ["Student Name", "Subject", "Marks"],
            ["Aarish", "Mathematics", "92"],
            ["Rahul", "Physics", "85"]
        ])

        pdf_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER")
        ]))

        pdf_content = [
            Paragraph("Student Marks Report", styles["Title"]),
            Spacer(1, 20),
            pdf_table
        ]

        SimpleDocTemplate(str(cls.pdf_path)).build(pdf_content)

        # Create a synthetic Word document
        cls.docx_path = cls.test_folder / "test.docx"

        document = Document()
        document.add_heading("Student Report", level=1)
        document.add_paragraph("This is a test document.")

        table = document.add_table(rows=2, cols=2)
        table.cell(0, 0).text = "Name"
        table.cell(0, 1).text = "Marks"
        table.cell(1, 0).text = "Aarish"
        table.cell(1, 1).text = "92"

        document.save(cls.docx_path)

        # Create a synthetic Excel workbook
        cls.xlsx_path = cls.test_folder / "test.xlsx"

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Student Marks"

        sheet.append(["Name", "Subject", "Marks"])
        sheet.append(["Aarish", "Mathematics", 92])
        sheet.append(["Rahul", "Physics", 85])

        workbook.save(cls.xlsx_path)
        workbook.close()

        # Create a synthetic Markdown document
        cls.md_path = cls.test_folder / "test.md"

        markdown_content = """# Student Report

This is a test paragraph.

- Aarish
- Rahul

| Name | Marks |
|---|---|
| Aarish | 92 |
| Rahul | 85 |
"""

        cls.md_path.write_text(markdown_content, encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.temp_dir.cleanup()

    def test_pdf_extraction(self):
        result = extract_pdf(self.pdf_path)

        self.assertEqual(result["status"], "success")

        self.assertTrue(
            any(item["type"] == "text" for item in result["extracted_content"])
        )

        tables = [
            item for item in result["extracted_content"]
            if item["type"] == "table"
        ]

        self.assertTrue(tables)
        self.assertIn("Aarish", str(tables))

    def test_docx_extraction(self):
        result = extract_docx(self.docx_path)

        self.assertEqual(result["status"], "success")

        self.assertTrue(
            any(item["type"] == "heading" for item in result["extracted_content"])
        )

        self.assertTrue(
            any(item["type"] == "table" for item in result["extracted_content"])
        )

        self.assertIn(
            "Student Report",
            str(result["extracted_content"])
        )

        self.assertIn(
            "Aarish",
            str(result["extracted_content"])
        )

    def test_xlsx_extraction(self):
        result = extract_xlsx(self.xlsx_path)

        self.assertEqual(result["status"], "success")

        rows = [
            item for item in result["extracted_content"]
            if item["type"] == "row"
        ]

        self.assertTrue(rows)
        self.assertEqual(rows[0]["sheet_name"], "Student Marks")
        self.assertIn("Aarish", str(rows))

    def test_markdown_extraction(self):
        result = extract_md(self.md_path)

        self.assertEqual(result["status"], "success")

        content_types = [
            item["type"] for item in result["extracted_content"]
        ]

        self.assertIn("heading", content_types)
        self.assertIn("paragraph", content_types)
        self.assertIn("list", content_types)
        self.assertIn("table", content_types)


if __name__ == "__main__":
    unittest.main()
