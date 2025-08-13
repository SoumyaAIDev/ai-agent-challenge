# custom_parsers/icici_parser.py

import pandas as pd
from typing import List
import pdfplumber

def extract_text(page: pdfplumber.page) -> str:
    """
    Extract text from a page, removing extra spaces and thousands separators.
    """
    text = page.extract_text()
    text = text.replace(" ", "")
    text = text.replace(",", "")
    return text

def extract_row(page: pdfplumber.page, row_index: int) -> List[str]:
    """
    Extract a row from a page, assuming the row is in the format:
    Date, Description, Debit Amt, Credit Amt, Balance
    """
    text = extract_text(page)
    lines = text.split("\n")
    row = lines[row_index].split(",")
    return row

def parse(pdf_path: str) -> pd.DataFrame:
    """
    Parse an ICICI bank statement PDF and return a DataFrame.
    """
    with pdfplumber.open(pdf_path) as pdf:
        rows = []
        for page in pdf.pages:
            for i in range(10):  # Assuming 10 rows per page
                row = extract_row(page, i)
                if len(row) == 5:  # Assuming 5 columns per row
                    rows.append(row)
        # Assuming the first row is the header
        header = rows[0]
        data = rows[1:]
        df = pd.DataFrame(data, columns=header)
        # Convert date and amount columns to datetime and float
        df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
        df["Debit Amt"] = pd.to_numeric(df["Debit Amt"])
        df["Credit Amt"] = pd.to_numeric(df["Credit Amt"])
        df["Balance"] = pd.to_numeric(df["Balance"])
        return df