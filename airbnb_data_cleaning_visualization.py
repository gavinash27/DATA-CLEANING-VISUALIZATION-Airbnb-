import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def load_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, low_memory=False)
    return df


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    rename_map = {
        'NAME': 'name',
        'host id': 'host_id',
        'host_identity_verified': 'host_identity_verified',
        'host name': 'host_name',
        'neighbourhood group': 'neighbourhood_group',
        'neighbourhood': 'neighbourhood',
        'country code': 'country_code',
        'instant_bookable': 'instant_bookable',
        'cancellation_policy': 'cancellation_policy',
        'room type': 'room_type',
        'Construction year': 'construction_year',
        'service fee': 'service_fee',
        'minimum nights': 'minimum_nights',
        'number of reviews': 'number_of_reviews',
        'last review': 'last_review',
        'reviews per month': 'reviews_per_month',
        'review rate number': 'review_rate_number',
        'calculated host listings count': 'calculated_host_listings_count',
        'availability 365': 'availability_365',
        'house_rules': 'house_rules'
    }
    df = df.rename(columns=rename_map)
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    return df


def parse_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
    df['price'] = pd.to_numeric(df['price'].astype(str).str.replace('[\$,]', '', regex=True).str.strip(), errors='coerce')
    df['service_fee'] = pd.to_numeric(df['service_fee'].astype(str).str.replace('[\$,]', '', regex=True).str.strip(), errors='coerce')
    df['minimum_nights'] = pd.to_numeric(df['minimum_nights'], errors='coerce')
    df['number_of_reviews'] = pd.to_numeric(df['number_of_reviews'], errors='coerce')
    df['reviews_per_month'] = pd.to_numeric(df['reviews_per_month'], errors='coerce')
    df['review_rate_number'] = pd.to_numeric(df['review_rate_number'], errors='coerce')
    df['availability_365'] = pd.to_numeric(df['availability_365'], errors='coerce')
    df['construction_year'] = pd.to_numeric(df['construction_year'], errors='coerce')
    df['lat'] = pd.to_numeric(df['lat'], errors='coerce')
    df['long'] = pd.to_numeric(df['long'], errors='coerce')
    return df


def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df['host_identity_verified'] = df['host_identity_verified'].fillna('unknown')
    df['host_name'] = df['host_name'].fillna('unknown')
    df['name'] = df['name'].fillna('unknown listing')
    df['neighbourhood_group'] = df['neighbourhood_group'].fillna('unknown')
    df['neighbourhood'] = df['neighbourhood'].fillna('unknown')
    df['country'] = df['country'].fillna('unknown')
    df['country_code'] = df['country_code'].fillna('unknown')
    df['instant_bookable'] = df['instant_bookable'].fillna('False')
    df['cancellation_policy'] = df['cancellation_policy'].fillna(df['cancellation_policy'].mode().iloc[0])
    df['house_rules'] = df['house_rules'].fillna('')
    df['last_review'] = pd.to_datetime(df['last_review'], errors='coerce')
    df['reviews_per_month'] = df['reviews_per_month'].fillna(0)
    df['number_of_reviews'] = df['number_of_reviews'].fillna(0).astype(int)
    df['review_rate_number'] = df['review_rate_number'].fillna(0).astype(int)
    df['calculated_host_listings_count'] = df['calculated_host_listings_count'].fillna(0).astype(int)
    df['availability_365'] = df['availability_365'].fillna(0).astype(int)
    df['minimum_nights'] = df['minimum_nights'].fillna(1).astype(int)
    df['construction_year'] = df['construction_year'].fillna(0).astype(int)
    df['price'] = df['price'].fillna(df['price'].median())
    df['service_fee'] = df['service_fee'].fillna(0)
    return df


def remove_duplicates_and_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates(subset=['id'], keep='first')
    df = df[(df['lat'].between(-90, 90)) & (df['long'].between(-180, 180))]
    df = df[df['price'] >= 0]
    df = df[df['minimum_nights'] > 0]
    after = len(df)
    print(f'Removed {before - after} duplicate or invalid rows')
    return df


def detect_outliers(df: pd.DataFrame) -> pd.DataFrame:
    price_q1 = df['price'].quantile(0.25)
    price_q3 = df['price'].quantile(0.75)
    price_iqr = price_q3 - price_q1
    price_lower = max(price_q1 - 1.5 * price_iqr, 0)
    price_upper = price_q3 + 1.5 * price_iqr
    df['price_outlier'] = ~df['price'].between(price_lower, price_upper)
    df['minimum_nights_outlier'] = df['minimum_nights'] > 30
    return df


def create_visualizations(df: pd.DataFrame, output_dir: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    sns.set(style='whitegrid', palette='deep')

    plt.figure(figsize=(10, 6))
    sns.histplot(df.query('price <= 1000')['price'], bins=60, kde=False)
    plt.title('Distribution of Listing Prices (<= $1000)')
    plt.xlabel('Price ($)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'price_distribution.png'))
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.boxplot(x='room_type', y='price', data=df.query('price <= 1000'))
    plt.title('Price by Room Type')
    plt.xlabel('Room Type')
    plt.ylabel('Price ($)')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'price_by_room_type.png'))
    plt.close()

    top_neighborhoods = df['neighbourhood'].value_counts().nlargest(12)
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top_neighborhoods.values, y=top_neighborhoods.index, palette='viridis')
    plt.title('Top 12 Neighborhoods by Number of Listings')
    plt.xlabel('Listings Count')
    plt.ylabel('Neighborhood')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'top_neighborhoods.png'))
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='price', y='number_of_reviews', hue='room_type', data=df.sample(n=min(3000, len(df))), alpha=0.5)
    plt.xlim(0, 1000)
    plt.title('Price vs Number of Reviews')
    plt.xlabel('Price ($)')
    plt.ylabel('Number of Reviews')
    plt.legend(title='Room Type')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'price_vs_reviews.png'))
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.countplot(x='host_identity_verified', data=df, order=df['host_identity_verified'].value_counts().index)
    plt.title('Host Identity Verification Status')
    plt.xlabel('Host Identity Verified')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'host_verification.png'))
    plt.close()

    avg_price_by_group = df.groupby('neighbourhood_group')['price'].median().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=avg_price_by_group.values, y=avg_price_by_group.index, palette='rocket')
    plt.title('Median Price by Neighborhood Group')
    plt.xlabel('Median Price ($)')
    plt.ylabel('Neighborhood Group')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'median_price_by_neighborhood_group.png'))
    plt.close()


def save_cleaned_data(df: pd.DataFrame, output_path: str) -> None:
    df.to_csv(output_path, index=False)
    print(f'Cleaned dataset saved to: {output_path}')


def summarize(df: pd.DataFrame) -> None:
    print('\nDataset summary:')
    print(f'Total rows: {len(df)}')
    print('Missing values after cleaning:')
    print(df.isna().sum())
    print('\nSample descriptive statistics:')
    print(df[['price', 'service_fee', 'minimum_nights', 'number_of_reviews', 'reviews_per_month', 'availability_365']].describe())


def main() -> None:
    csv_path = 'Airbnb_Open_Data.csv'
    cleaned_csv_path = 'Airbnb_Open_Data_Cleaned.csv'
    output_plots = 'plots'

    df = load_data(csv_path)
    df = clean_column_names(df)
    df = parse_numeric_columns(df)
    df = clean_missing_values(df)
    df = remove_duplicates_and_invalid_rows(df)
    df = detect_outliers(df)
    summarize(df)
    create_visualizations(df, output_plots)
    save_cleaned_data(df, cleaned_csv_path)


if __name__ == '__main__':
    main()
