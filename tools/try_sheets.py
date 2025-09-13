import sys
from pathlib import Path
from extractor import extract_pdf_text_and_tables
from llm import extract_fields_with_llm
from sheets import append_invoice_row

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m tools.try_sheets samples/example.pdf")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    text, _ = extract_pdf_text_and_tables(str(pdf_path))
    fields = extract_fields_with_llm(text)

    print("=== Parsed Fields ===")
    print(fields)

    print("\nAppending to Google Sheets...")
    append_invoice_row(fields)
    print("✅ Done. Check your Google Sheet!")

if __name__ == "__main__":
    main()
