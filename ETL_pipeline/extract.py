import pandas as pd

def extract_data(file_path="data/raw_data.csv"):
    df = pd.read_csv(file_path, encoding="latin1")
    print(f"Extracted {len(df)} rows and {len(df.columns)} columns from raw dataset.")
    return df

if __name__ == "__main__":
    df = extract_data()
    print(df.head())