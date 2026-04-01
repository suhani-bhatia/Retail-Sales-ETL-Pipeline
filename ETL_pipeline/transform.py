import pandas as pd

def transform_data(df):
    report = []

    initial_rows = len(df)

    df.columns = df.columns.str.strip().str.lower()

    missing_before = df.isnull().sum().sum()

    duplicates_removed = df.duplicated().sum()
    df = df.drop_duplicates()

    text_cols = ["stockcode", "description", "country"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            df[col] = df[col].replace("nan", pd.NA)

    df["invoicedate"] = pd.to_datetime(df["invoicedate"], dayfirst=True, errors="coerce")

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unitprice"] = pd.to_numeric(df["unitprice"], errors="coerce")
    df["customerid"] = pd.to_numeric(df["customerid"], errors="coerce")

    df["description"] = df["description"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")

    before_dropna = len(df)
    df = df.dropna(subset=["invoicedate", "quantity", "unitprice"])
    rows_dropped_missing_critical = before_dropna - len(df)

    before_validation = len(df)
    df = df[(df["quantity"] > 0) & (df["unitprice"] > 0)]
    invalid_rows_removed = before_validation - len(df)

    df["sales_amount"] = df["quantity"] * df["unitprice"]
    df["invoice_month"] = df["invoicedate"].dt.to_period("M").astype(str)

    missing_after = df.isnull().sum().sum()
    final_rows = len(df)

    report.append(["Initial Rows", initial_rows])
    report.append(["Final Rows", final_rows])
    report.append(["Duplicates Removed", duplicates_removed])
    report.append(["Missing Values Before Cleaning", int(missing_before)])
    report.append(["Missing Values After Cleaning", int(missing_after)])
    report.append(["Rows Dropped (Critical Missing Fields)", rows_dropped_missing_critical])
    report.append(["Invalid Rows Removed (Quantity/UnitPrice <= 0)", invalid_rows_removed])

    report_df = pd.DataFrame(report, columns=["Metric", "Value"])

    return df, report_df

if __name__ == "__main__":
    from extract import extract_data
    raw_df = extract_data()
    cleaned_df, report_df = transform_data(raw_df)
    print(cleaned_df.head())
    print(report_df)