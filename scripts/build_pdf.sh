#!/bin/bash
# John Locke Economics Q3 — PDF build script
# Run from ~/locke-submission
set -e
pandoc ESSAY.md \
    --pdf-engine=xelatex \
    --variable=mainfont:"Times New Roman" \
    --variable=fontsize:11pt \
    --variable=linestretch:1.15 \
    --variable=geometry:"margin=1in" \
    --variable=papersize:a4 \
    --resource-path=. \
    --output=Arnav-Goyal-Economics-Q3.pdf
echo "PDF generated: Arnav-Goyal-Economics-Q3.pdf"
