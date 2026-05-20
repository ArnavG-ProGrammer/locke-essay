#!/bin/bash
# Submission PDF build script for John Locke Economics Q3
# Run from ~/locke-submission directory

set -e

# Requires: Python 3.12+ with fpdf2, Pillow, pymupdf
# Install: pip install fpdf2 Pillow pymupdf

python build_pdf.py

echo "PDF generated: Arnav-Goyal-Economics-Q3.pdf"
