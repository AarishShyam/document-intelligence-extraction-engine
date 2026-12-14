from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

file_name = "sample_documents/test_table.pdf"

document = SimpleDocTemplate(file_name, pagesize=letter)

styles = getSampleStyleSheet()

content = []

title = Paragraph("Student Marks Report", styles["Title"])
content.append(title)
content.append(Spacer(1, 20))

data = [
    ["Student Name", "Subject", "Marks"],
    ["Aarish", "Mathematics", "92"],
    ["Rahul", "Physics", "85"],
    ["Priya", "Chemistry", "90"],
    ["Karan", "Computer Science", "88"]
]

table = Table(data)

table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 8)
]))

content.append(table)

document.build(content)

print("Test PDF created successfully!")