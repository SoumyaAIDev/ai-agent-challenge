import importlib
import os
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PARSERS = ROOT / "custom_parsers"

def _banks():
    # any bank folder with a *_sample.pdf and *_sample.csv
    for bank_dir in DATA.glob("*"):
        if not bank_dir.is_dir():
            continue
        pdf = next(bank_dir.glob("*icici sample.pdf"), None)
        csv = next(bank_dir.glob("*result.csv"), None)
        if pdf and csv:
            yield bank_dir.name, pdf, csv

def _import_parser(bank: str):
    mod_name = f"custom_parsers.{bank}_parser"
    return importlib.import_module(mod_name)

def test_all_banks():
    for bank, pdf, csv in _banks():
        mod = _import_parser(bank)
        assert hasattr(mod, "parse"), f"{mod.__name__} must expose parse(pdf_path)"
        got = mod.parse(str(pdf))                                    # T3
        want = pd.read_csv(csv)
        # normalize index and column order
        got = got.reset_index(drop=True)[want.columns.tolist()]
        want = want.reset_index(drop=True)
        assert got.equals(want), f"DataFrame mismatch for {bank}"    # T4
