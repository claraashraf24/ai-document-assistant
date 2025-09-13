import sys
from pathlib import Path
from extractor import extract_pdf_text_and_tables
from llm import extract_fields_with_llm

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m tools.try_llm samples/example.pdf")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    # Extract raw text
    text, _ = extract_pdf_text_and_tables(str(pdf_path))

    print("=== RAW TEXT PREVIEW ===")
    print(text[:800])

    # Extract structured fields with AI
    fields = extract_fields_with_llm(text)
    print("\n=== PARSED FIELDS ===")
    print(fields)

if __name__ == "__main__":
    main()
