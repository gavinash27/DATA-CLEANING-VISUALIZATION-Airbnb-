# Airbnb Dataset Findings Summary

This summary highlights key insights from the Airbnb cleaning and visualization project.

## Data cleaning outcomes

- Cleaned rows: `102037`
- Columns: `28`
- Duplicate listings removed based on `id`
- Invalid rows dropped for:
  - latitude/longitude outside valid ranges
  - non-positive `price`
  - non-positive `minimum_nights`

## Missing value handling

- `name`, `host_name`, `neighbourhood_group`, `neighbourhood`, `country`, `country_code` were filled with placeholder values when missing.
- `host_identity_verified` missing values were labeled `unknown`.
- `instant_bookable` missing values were filled as `False`.
- `cancellation_policy` missing values were replaced by the dataset mode.
- `reviews_per_month`, `number_of_reviews`, `review_rate_number`, `calculated_host_listings_count`, `availability_365`, and `service_fee` were filled with safe numeric defaults.
- `construction_year` missing values were filled with `0`.

## Numeric data summary

- Price statistics:
  - mean: `625.35`
  - median: `624`
  - min: `50`
  - max: `1200`
- Price is stored as numeric values after cleaning dollar signs and formatting.

## Outlier detection

- Price outliers were flagged using the IQR method (outside 1.5×IQR range).
- Listings with `minimum_nights > 30` were flagged as minimum-night outliers.

## Visual report highlights

Generated visualizations in the `plots/` folder include:

- `price_distribution.png` — distribution of listing prices (capped at $1000 for clarity)
- `price_by_room_type.png` — price comparison across room types
- `top_neighborhoods.png` — neighborhoods with the highest listing counts
- `price_vs_reviews.png` — relationship between price and review count
- `host_verification.png` — host verification status distribution
- `median_price_by_neighborhood_group.png` — median price by neighborhood group

## Storytelling insights

- The dataset is centered around medium-high priced listings, with half of the listings priced below `$624`.
- Many listings are within the expected price range, while some high-price outliers exist above the typical IQR range.
- Entire home/apartment listings tend to show distinct price patterns compared to private rooms.
- Verified and unverified host statuses can be compared visually in the generated plot.

## How to use this project

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the analysis:

```bash
python airbnb_data_cleaning_visualization.py
```

3. Review outputs:

- Cleaned CSV: `Airbnb_Open_Data_Cleaned.csv`
- Visual charts in `plots/`
- Summary report: `analysis_findings_summary.md`
