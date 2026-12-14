
from pathlib import Path
from openpyxl import load_workbook


def extract_xlsx(file_path):

    workbook = load_workbook(file_path, data_only=True)

    extracted_data = {
        "source": Path(file_path).name,
        "content_type": "XLSX",
        "status": "success",
        "extracted_content": []
    }

    for sheet in workbook.worksheets:

        rows = list(sheet.iter_rows(values_only=True))

        if not rows:
            continue

        headers = list(rows[0])

        for row_number, row in enumerate(rows, start=1):

            if not any(value is not None for value in row):
                continue

            extracted_data["extracted_content"].append({
                "type": "row",
                "sheet_name": sheet.title,
                "headers": headers,
                "values": list(row),
                "source_location": {
                    "sheet": sheet.title,
                    "cell_range": f"A{row_number}:{sheet.max_column and sheet.cell(row_number, sheet.max_column).coordinate}"
                }
            })

    workbook.close()

    return extracted_data
