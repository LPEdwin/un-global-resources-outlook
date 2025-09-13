from typing import Optional, List
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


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


def plot_total_biomass_extraction(
	df: pd.DataFrame,
	*,
	show: bool = True,
	save_path: Optional[str] = None,
	ymin: Optional[float] = None,
	ymax: Optional[float] = None,
) -> None:
	"""Plot the sum of all domestic material biomass extraction across all countries.

	Expects DF with identifier columns: Country, Category, Flow name, Flow unit
	and year columns (e.g., 1970..).
	"""
	# Filter for biomass category with DMC flow across all countries
	biomass_extraction = df[
		(df["Category"] == "Biomass")
		& (df["Flow name"] == "Domestic Extraction")
	]
	
	# Exclude regional aggregations to avoid double-counting
	regional_aggregations = [
		"World", "Asia + Pacific", "Latin America + Caribbean", "Europe", 
		"North America", "EECCA", "USSR", "Africa", "Middle East", "OECD",
		"Non-OECD", "EU27", "EU28", "G7", "BRICS", "OECD Total", "Non-OECD Total"
	]
	biomass_extraction = biomass_extraction[~biomass_extraction["Country"].isin(regional_aggregations)]

	print(f"Number of lines in biomass_extraction: {len(biomass_extraction)}")

	if biomass_extraction.empty:
		raise ValueError(
			"No biomass extraction data found in the dataset"
		)

	# Get year columns
	year_cols = [c for c in df.columns if c.isdigit()]
	years = pd.Index(sorted(map(int, year_cols)))

	# Sum all biomass extraction values across all countries and rows for each year
	total_values = []
	for year in years.astype(str):
		year_data = biomass_extraction[year].astype(float)
		total_values.append(year_data.sum() / 1_000_000.0)  # Convert to millions of tonnes

	values = pd.Series(total_values, index=years)

	plt.figure(figsize=(12, 6))
	plt.bar(years, values, color="tab:green")
	plt.title("Global Total Biomass Domestic Extraction")
	plt.xlabel("Year")
	plt.ylabel("Millions of tonnes")
	plt.grid(True, linestyle=":", alpha=0.6, axis="y")

	plt.ylim(bottom=0, top=100000)
	# # Apply optional y-axis limits
	if ymin is not None or ymax is not None:
		plt.ylim(bottom=ymin, top=ymax)
	

	plt.tight_layout()

	if save_path:
		plt.savefig(save_path, dpi=150)
	if show:
		plt.show()


def plot_stacked_categories_bar(
	df: pd.DataFrame,
	*,
	country: str,
	categories: List[str],
	flow_name: str,
	colors: Optional[List[str]] = None,
	show: bool = True,
	save_path: Optional[str] = None,
	ymin: Optional[float] = None,
	ymax: Optional[float] = None,
) -> None:
	"""Plot a stacked bar chart for multiple categories over time.

	Expects DF with identifier columns: Country, Category, Flow name, Flow unit
	and year columns (e.g., 1970..).

	Args:
		df: DataFrame with the data
		country: Country to filter for
		categories: List of categories to include in the stacked bars
		flow_name: Flow name to filter for
		colors: Optional list of colors for each category. If None, uses default colors.
		show: Whether to display the plot
		save_path: Optional path to save the plot
		ymin: Optional minimum y-axis value
		ymax: Optional maximum y-axis value
	"""
	# Filter data for the specified country and flow name
	filtered = df[
		(df["Country"] == country)
		& (df["Flow name"] == flow_name)
		& (df["Category"].isin(categories))
	]

	if filtered.empty:
		raise ValueError(
			"No data found for the provided filters. "
			f"country={country}, categories={categories}, flow_name={flow_name}"
		)

	# Get year columns
	year_cols = [c for c in df.columns if c.isdigit()]
	years = pd.Index(sorted(map(int, year_cols)))

	# Prepare data for stacking
	category_data = {}
	for category in categories:
		category_rows = filtered[filtered["Category"] == category]
		if not category_rows.empty:
			# Sum values across all rows for this category (in case of multiple flow codes/units)
			category_values = []
			for year in years.astype(str):
				year_data = category_rows[year].astype(float)
				category_values.append(year_data.sum() / 1_000_000.0)  # Convert to millions of tonnes
			category_data[category] = category_values
		else:
			# If no data for this category, fill with zeros
			category_data[category] = [0.0] * len(years)

	# Create the stacked bar chart
	plt.figure(figsize=(12, 6))
	
	# Set up colors
	if colors is None:
		# Use default colors from matplotlib
		default_colors = plt.cm.Set3(np.linspace(0, 1, len(categories)))
		colors = [default_colors[i] for i in range(len(categories))]
	elif len(colors) != len(categories):
		raise ValueError(f"Number of colors ({len(colors)}) must match number of categories ({len(categories)})")

	# Create stacked bars
	bottom = np.zeros(len(years))
	bars = []
	
	for i, (category, values) in enumerate(category_data.items()):
		bar = plt.bar(years, values, bottom=bottom, label=category, color=colors[i])
		bars.append(bar)
		bottom += values

	plt.title(f"{country} — {flow_name} (Stacked by Category)")
	plt.xlabel("Year")
	plt.ylabel("Millions of tonnes")
	plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
	plt.grid(True, linestyle=":", alpha=0.6, axis="y")

	# Apply optional y-axis limits
	if ymin is not None or ymax is not None:
		plt.ylim(bottom=ymin, top=ymax)

	plt.tight_layout()

	if save_path:
		plt.savefig(save_path, dpi=150, bbox_inches='tight')
	if show:
		plt.show()