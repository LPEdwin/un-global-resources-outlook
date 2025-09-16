from pathlib import Path

from data_loader import load_material_data
from plotting import plot_stacked_categories_bar

# Hardcoded configuration
CSV_PATH = "export.csv"

def main() -> None:
	csv_path = Path(CSV_PATH)
	if not csv_path.exists():
		raise FileNotFoundError(f"CSV not found: {csv_path}")

	df = load_material_data(str(csv_path))

	plot_stacked_categories_bar(
		df,
		country="World",
		categories=["Biomass", "Fossil fuels", "Metal ores", "Non-metallic minerals"],
		flow_name="Material Footprint (RMC)",		
	)

if __name__ == "__main__":
	main()
