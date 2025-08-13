import pdfplumber
import pandas as pd

def parse(pdf_path: str) -> pd.DataFrame:
    """
    Parse bank statement tables from PDF.

    Robustness:
    - Skips pages/tables with no rows.
    - Sets header from the first non-empty table only.
    - Pads/truncates data rows to header length.
    """
    records = []
    header = None

    # Adjust if needed for your PDFs
    table_settings = {
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
        # You can experiment with explicit tolerances:
        # "intersection_tolerance": 5,
        # "snap_tolerance": 3,
        # "join_tolerance": 3,
        # "edge_min_length": 3,
    }

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables(table_settings=table_settings) or []
            for rows in tables:
                # Clean rows: coerce to strings and drop fully-empty rows
                cleaned = []
                for row in rows or []:
                    cells = [(c or "").strip() if isinstance(c, str) else ("" if c is None else str(c)) for c in row]
                    if any(cells):  # keep only if something non-empty
                        cleaned.append(cells)

                if not cleaned:
                    continue  # nothing on this table

                if header is None:
                    header = cleaned[0]
                    cleaned = cleaned[1:]  # remaining rows are data

                # normalize row length to header
                for r in cleaned:
                    r = (r + [""] * len(header))[:len(header)]
                    records.append(dict(zip(header, r)))

    if header is None or not records:
        # Give a descriptive error rather than an IndexError
        raise ValueError(
            "No table data found. Try tweaking table_settings or add a text-based fallback."
        )

    # Build DataFrame in the same header order
    df = pd.DataFrame.from_records(records, columns=header)
    return df
