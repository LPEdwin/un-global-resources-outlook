from typing import Optional
import pandas as pd
import matplotlib.pyplot as plt


def plot_time_series(
	df: pd.DataFrame,
	*,
	country: str,
	category: str,
	flow_name: str,
	show: bool = True,
	save_path: Optional[str] = None,
	ymin: Optional[float] = None,
	ymax: Optional[float] = None,
) -> None:
	"""Plot a time series for the given filters.

	Expects DF with identifier columns: Country, Category, Flow name, Flow unit
	and year columns (e.g., 1970..).
	"""
	filtered = df[
		(df["Country"] == country)
		& (df["Category"] == category)
		& (df["Flow name"] == flow_name)
	]

	if filtered.empty:
		raise ValueError(
			"No data found for the provided filters. "
			f"country={country}, category={category}, flow_name={flow_name}"
		)

	# If there are multiple rows (e.g., different flow codes/units), pick the first
	# but keep Flow unit for labeling.
	row = filtered.iloc[0]
	unit = row.get("Flow unit", "")

	year_cols = [c for c in df.columns if c.isdigit()]
	years = pd.Index(sorted(map(int, year_cols)))
	values = row[years.astype(str)].astype(float) / 1_000_000.0

	plt.figure(figsize=(10, 5))
	plt.plot(years, values, marker="o", linewidth=2)
	plt.title(f"{country} — {category} — {flow_name}")
	plt.xlabel("Year")
	plt.ylabel("Millions of tonnes")
	plt.grid(True, linestyle=":", alpha=0.6)

	# Apply optional y-axis limits
	if ymin is not None or ymax is not None:
		plt.ylim(bottom=ymin, top=ymax)

	plt.tight_layout()

	if save_path:
		plt.savefig(save_path, dpi=150)
	if show:
		plt.show()


def plot_time_series_bar(
	df: pd.DataFrame,
	*,
	country: str,
	category: str,
	flow_name: str,
	color: Optional[str] = None,
	show: bool = True,
	save_path: Optional[str] = None,
	ymin: Optional[float] = None,
	ymax: Optional[float] = None,
) -> None:
	"""Plot a bar chart time series for the given filters.

	Expects DF with identifier columns: Country, Category, Flow name, Flow unit
	and year columns (e.g., 1970..).
	"""
	filtered = df[
		(df["Country"] == country)
		& (df["Category"] == category)
		& (df["Flow name"] == flow_name)
	]

	if filtered.empty:
		raise ValueError(
			"No data found for the provided filters. "
			f"country={country}, category={category}, flow_name={flow_name}"
		)

	# If there are multiple rows (e.g., different flow codes/units), pick the first
	# but keep Flow unit for labeling.
	row = filtered.iloc[0]
	unit = row.get("Flow unit", "")

	year_cols = [c for c in df.columns if c.isdigit()]
	years = pd.Index(sorted(map(int, year_cols)))
	values = row[years.astype(str)].astype(float) / 1_000_000.0

	plt.figure(figsize=(10, 5))
	plt.bar(years, values, color=color)
	plt.title(f"{country} — {category} — {flow_name}")
	plt.xlabel("Year")
	plt.ylabel("Millions of tonnes")
	plt.grid(True, linestyle=":", alpha=0.6, axis="y")

	# Apply optional y-axis limits
	if ymin is not None or ymax is not None:
		plt.ylim(bottom=ymin, top=ymax)

	plt.tight_layout()

	if save_path:
		plt.savefig(save_path, dpi=150)
	if show:
		plt.show()
