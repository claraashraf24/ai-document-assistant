 # PDF → raw text & tables
from typing import Tuple, List, Union, IO
import pdfplumber

FileLike = Union[str, IO[bytes]]

def extract_pdf_text_and_tables(fp: FileLike) -> Tuple[str, List[str]]:
    """
    Extract text and simple CSV-like tables from a PDF.

    Returns:
      (all_text, tables_as_csv_strings_list)
    Notes:
      - Works best for machine-generated PDFs (not scanned).
    """
    text_parts: List[str] = []
    tables_csv: List[str] = []
    with pdfplumber.open(fp) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            if text:
                text_parts.append(text)

            table = page.extract_table()
            if table:
                rows = []
                for row in table:
                    cells = [c if c else "" for c in row]
                    rows.append(",".join(cells))
                tables_csv.append("\n".join(rows))

    return ("\n\n".join(text_parts), tables_csv)
