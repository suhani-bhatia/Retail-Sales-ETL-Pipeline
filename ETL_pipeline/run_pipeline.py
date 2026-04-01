from extract import extract_data
from transform import transform_data
from load import load_outputs

def run_pipeline():
    print("Starting ETL pipeline...")

    print("Step 1: Extracting data...")
    raw_df = extract_data()

    print("Step 2: Transforming data...")
    cleaned_df, report_df = transform_data(raw_df)

    print("Step 3: Loading outputs...")
    load_outputs(cleaned_df, report_df)

    print("ETL pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()