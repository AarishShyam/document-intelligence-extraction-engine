
# Document Intelligence & Extraction Engine

A Python-based document extraction engine that extracts structured,
machine-readable information from PDF, Word, Excel and Markdown files.

## Project Overview

The purpose of this project is to build a prototype that can process
different document formats and convert their contents into a consistent
JSON structure.

The engine extracts text, headings, paragraphs, lists, tables and
spreadsheet rows while preserving useful source-location information.

## Supported Formats

| Format | Library | Extracted Information |
|---|---|---|
| PDF | PyMuPDF, pdfplumber | Text, tables, page numbers |
| DOCX | python-docx | Headings, paragraphs, tables |
| XLSX | openpyxl | Sheet names, headers, rows, cell ranges |
| Markdown | Mistune | Headings, paragraphs, lists, tables |

## Project Structure

```text
document-intelligence-extraction-engine/
│
├── extractors/
│   ├── pdf_extractor.py
│   ├── docx_extractor.py
│   ├── xlsx_extractor.py
│   └── md_extractor.py
│
├── tests/
│   └── test_extraction.py
│
├── sample_documents/
├── output/
│
├── main.py
├── requirements.txt
├── experiments.md
├── README.md
└── .gitignore
```

Note: The sample_documents and output folders are used locally.
They are excluded from the Git repository.

## Technologies Used

- Python
- PyMuPDF
- pdfplumber
- python-docx
- openpyxl
- Mistune
- ReportLab
- JSON
- unittest

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AarishShyam/document-intelligence-extraction-engine.git
cd document-intelligence-extraction-engine
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Place supported documents inside the sample_documents folder.

Run:

```bash
python main.py
```

The engine processes the documents and saves the extracted JSON
files inside the output folder.

## Running Tests

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The tests generate temporary synthetic documents for all four
supported formats.

## Output Structure

Each processed document produces a JSON file containing:

- source: Original document filename.
- content_type: Document format.
- status: Extraction success or failure.
- extracted_content: Extracted information and source locations.

Example:

```json
{
    "source": "example.pdf",
    "content_type": "PDF",
    "status": "success",
    "extracted_content": [
        {
            "type": "text",
            "text": "Example document content",
            "source_location": {
                "page": 1
            }
        }
    ]
}
```

## Error Handling

The engine identifies unsupported file formats and handles
corrupted or unreadable documents.

Errors are recorded in JSON output without stopping the
processing of other supported documents.

## Experiments and Evaluation

Refer to [experiments.md](experiments.md) for details about:

- PDF table extraction improvements.
- Error-handling experiments.
- Excel and Markdown extraction.
- Automated test results.
- Current limitations.

## Limitations

- Complex PDF tables may not always be extracted accurately.
- Scanned PDFs are not currently processed using OCR.
- Excel extraction assumes the first row contains column headers.
- Complex document layouts may require additional processing.

## Future Improvements

- Add OCR support for scanned PDFs.
- Improve extraction of complex and borderless PDF tables.
- Expand the test dataset.
- Evaluate extraction accuracy against manually labelled documents.

## Author

Developed as an internship project.
