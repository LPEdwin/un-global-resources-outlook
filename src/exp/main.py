from pathlib import Path

from data_loader import load_material_data
from plotting import plot_time_series_bar, plot_total_biomass_extraction, plot_stacked_categories_bar

# Hardcoded configuration
CSV_PATH = "export.csv"
COUNTRY = "World"
CATEGORY = "Biomass"
FLOW_NAME = "Domestic Extraction"
SAVE_PATH = None  # e.g., "germany_biomass_dmc.png"
SHOW = True
COLOR = "tab:green"  # bar color
YMIN = 0
YMAX = 100000


def main() -> None:
	csv_path = Path(CSV_PATH)
	if not csv_path.exists():
		raise FileNotFoundError(f"CSV not found: {csv_path}")

	df = load_material_data(str(csv_path))

	# plot_time_series_bar(
	# 	df,
	# 	country=COUNTRY,
	# 	category=CATEGORY,
	# 	flow_name=FLOW_NAME,
	# 	color=COLOR,
	# 	show=SHOW,
	# 	save_path=SAVE_PATH,
	# 	ymin=YMIN,
	# 	ymax=YMAX,
	# )

	# Call the new stacked categories bar plot function
	plot_stacked_categories_bar(
		df,
		country="World",
		categories=["Biomass", "Fossil fuels", "Metal ores", "Non-metallic minerals"],
		flow_name="Domestic Extraction",
		show=SHOW,
		
	)

	# plot_total_biomass_extraction(df)


if __name__ == "__main__":
	main()
