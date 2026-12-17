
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


## 8. Experiment 5: Automated Extraction Benchmark

### Objective
Evaluate extraction coverage across all four supported document formats.

### Method
Created a Python benchmark that generates synthetic PDF, DOCX,
XLSX and Markdown documents.

The benchmark checks whether predefined expected values appear
in the extracted content.

### Results

| Format | Passed | Total |
|---|---:|---:|
| PDF | 4 | 4 |
| DOCX | 2 | 2 |
| XLSX | 3 | 3 |
| Markdown | 2 | 2 |
| Total | 11 | 11 |

Extraction coverage: 100%

### Conclusion
All 11 expected-value checks passed.

The results demonstrate successful extraction of selected
content from all four supported document formats.

### Limitation
This is a small synthetic benchmark. It measures expected-value
coverage rather than complete text accuracy, table reconstruction
accuracy or performance on complex real-world documents.


## 9. Experiment 6: PDF Extraction Baseline vs Improvement

### Objective
Compare the original PDF text extraction approach with
the improved PDF text and table extraction approach.

### Baseline Approach
Used PyMuPDF alone to extract normal PDF text.

The baseline successfully extracted readable text but did
not identify structured tables separately.

### Improved Approach
Integrated pdfplumber with PyMuPDF.

The improved approach extracts normal text and identifies
tables as structured rows and columns.

### Test Dataset
Created a synthetic PDF containing a table with:
- 1 header row.
- 2 student data rows.
- 3 columns.

### Results

| Evaluation | Baseline | Improved |
|---|---:|---:|
| Text extraction | Successful | Successful |
| Structured tables detected | 0 | 1 |
| Correct table rows | Not applicable | 3/3 |

### Conclusion
The integration of pdfplumber improved the PDF extractor
by enabling structured table identification and reconstruction.

The original text extraction functionality was retained.

### Limitations
This experiment used one synthetic PDF with a simple bordered
table. More complex layouts, borderless tables and scanned PDFs
require additional evaluation.


## 10. Experiment 7: JSON Structure Validation

### Objective
Verify that all generated JSON files follow a consistent structure.

### Method
Created a Python validation script to check:
- Required top-level fields.
- Valid extraction status.
- Extracted content stored as a list.
- Type and source-location fields for each extracted item.
- Error messages for failed documents.

### Results

| Metric | Result |
|---|---:|
| JSON files checked | 11 |
| Valid files | 11 |
| Invalid files | 0 |

### Conclusion
All 11 generated JSON files passed structural validation.

The validation confirmed consistent JSON output across
successful and failed extraction cases.

### Limitation
Structural validation does not guarantee that all extracted
text, tables or source locations are factually accurate.



## 11. Experiment 8: Markdown Output Readability Improvement

### Objective
Improve the readability of extracted Markdown lists and tables.

### Improvement
- Skip blank-line tokens.
- Display list items on separate lines.
- Separate table cells using pipe separators.
- Preserve the original AST structure in the content field.

### Test Dataset
Used an unseen synthetic Markdown document containing headings,
paragraphs, a three-item list and a table with three data rows.

### Results
The extracted JSON displayed readable list items and table rows.
All four automated unit tests passed.

### Limitations
This improvement focuses on readability and representation,
not semantic extraction accuracy. Nested lists and complex
Markdown structures require further evaluation.

## 12. Latest Evaluation Results

### Automated Benchmark

| Format | Passed | Total |
|---|---:|---:|
| PDF | 4 | 4 |
| DOCX | 2 | 2 |
| XLSX | 3 | 3 |
| Markdown | 2 | 2 |
| Total | 11 | 11 |

Selected expected-value checks passed: 100%.

### JSON Validation

| Metric | Result |
|---|---:|
| JSON files checked | 11 |
| Valid files | 11 |
| Invalid files | 0 |

### Automated Unit Tests

| Metric | Result |
|---|---:|
| Tests passed | 4 |
| Tests failed | 0 |

### Overall Conclusion

The latest evaluation confirms successful operation on the
tested synthetic documents across all four supported formats.

These results do not establish perfect extraction accuracy
across arbitrary real-world documents.
