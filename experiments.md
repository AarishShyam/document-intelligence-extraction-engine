
# Experiments and Evaluation

## 1. Project Evaluation

The document extraction engine was tested using synthetic documents
in four formats:

- PDF
- DOCX
- XLSX
- Markdown

The objective was to verify that each extractor produces structured
JSON output and preserves useful document information.

## 2. Experiment 1: PDF Table Extraction

### Objective
Improve PDF extraction by identifying tables separately from normal text.

### Baseline
Initially, the PDF extractor used PyMuPDF to extract page-wise text.
Tables were not identified as separate structured elements.

### Improvement
Integrated pdfplumber alongside PyMuPDF.

- PyMuPDF extracts normal PDF text.
- pdfplumber detects and extracts tables.
- Extracted tables are stored as structured rows.
- Page number and table number are recorded.

### Test Dataset
Created a synthetic PDF containing a student marks table.

### Result
Successfully extracted normal text and the student marks table.

### Limitations
Table extraction may be less accurate for complex layouts,
borderless tables and scanned PDFs.

## 3. Experiment 2: Error Handling

### Objective
Test how the extraction engine handles unsupported and corrupted files.

### Test Cases
1. Unsupported TXT file.
2. Invalid PDF file.
3. Multiple valid documents processed together.

### Results
- Unsupported TXT files were identified.
- Corrupted PDFs were marked as failed.
- Error details were saved in JSON.
- Other valid documents continued processing.
- Separate JSON files were generated for individual documents.

## 4. Experiment 3: Excel Extraction

### Objective
Extract spreadsheet information while preserving its structure.

### Improvement
The XLSX extractor was designed to capture:

- Worksheet names.
- Column headers.
- Row values.
- Cell ranges.

### Result
Successfully extracted rows from a synthetic Excel workbook.

## 5. Experiment 4: Markdown Extraction

### Objective
Identify different Markdown content types.

### Improvement
Used Mistune AST parsing to identify:

- Headings.
- Paragraphs.
- Lists.
- Tables.

### Result
Successfully identified and extracted the different content types
from a synthetic Markdown document.

## 6. Automated Testing

Created a self-contained test suite using Python unittest.

Synthetic documents are generated automatically during testing.
This avoids depending on private or external sample documents.

### Test Results

| Format | Result |
|---|---|
| PDF | Passed |
| DOCX | Passed |
| XLSX | Passed |
| Markdown | Passed |

Total tests: 4

Passed: 4

Failed: 0

## 7. Overall Conclusion

The prototype successfully extracts structured information
from PDF, Word, Excel and Markdown documents.

The use of format-specific Python libraries provides a simple
and reproducible approach.

Further improvements could include better extraction of complex
PDF tables, scanned-document OCR, and more detailed evaluation
against manually labelled documents.
