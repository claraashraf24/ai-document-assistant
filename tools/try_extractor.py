 # CLI test tool
import sys
from pathlib import Path
from extractor import extract_pdf_text_and_tables

def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/try_extractor.py samples/example.pdf")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    text, tables = extract_pdf_text_and_tables(str(pdf_path))

    print("=== TEXT (first 800 chars) ===")
    print(text[:800])

    if tables:
        print("\n=== TABLES (if any) ===")
        for i, tbl in enumerate(tables, 1):
            print(f"\n-- Table {i} --\n{tbl[:500]}")
    else:
        print("\nNo tables detected.")

if __name__ == "__main__":
    main()
