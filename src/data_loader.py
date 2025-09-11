import pandas as pd
from typing import List


REQUIRED_COLUMNS: List[str] = [
	"Country",
	"Category",
	"Flow name",
	"Flow unit",
]


def load_material_data(csv_path: str) -> pd.DataFrame:
	"""Load the materials dataset from a CSV file.

	- Validates presence of required identifier columns
	- Keeps year columns as numeric where possible
	- Returns a tidy DataFrame in wide format (years as columns)
	"""
	df = pd.read_csv(csv_path)

	missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
	if missing:
		raise ValueError(f"CSV is missing required columns: {missing}")

	# Coerce identifier columns to string (robustness) and strip whitespace
	for col in REQUIRED_COLUMNS:
		df[col] = df[col].astype(str).str.strip()

	# Convert year-like columns to numeric dtype (ignore non-year columns)
	year_cols = [c for c in df.columns if c.isdigit()]
	for c in year_cols:
		df[c] = pd.to_numeric(df[c], errors="coerce")

	return df
