# Airbnb Data Cleaning & Visualization

This project cleans, processes, and visualizes the Airbnb dataset `Airbnb_Open_Data.csv`.

## What it does

- Loads the raw Airbnb dataset
- Inspects and reports missing values and data types
- Cleans column names and converts numeric fields
- Handles missing values and invalid records
- Removes duplicate listings by `id`
- Detects outliers in price and minimum nights
- Generates visualizations for key insights
- Saves a cleaned dataset to `Airbnb_Open_Data_Cleaned.csv`

## Files

- `Airbnb_Open_Data.csv` - raw dataset
- `airbnb_data_cleaning_visualization.py` - analysis and plotting script
- `requirements.txt` - Python dependencies
- `README.md` - project overview
- `analysis_findings_summary.md` - summary of key findings

## Usage

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the analysis script:

```bash
python airbnb_data_cleaning_visualization.py
```

3. View output:
- Cleaned CSV: `Airbnb_Open_Data_Cleaned.csv`
- Plots: files in the `plots/` folder

## Notes

- The script uses median price imputation for missing prices.
- Listings with invalid latitude/longitude or non-positive price/minimum nights are removed.
- Visualizations include price distribution, price by room type, top neighborhoods, price vs reviews, and host verification status.
