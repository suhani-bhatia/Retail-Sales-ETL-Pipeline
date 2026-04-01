import os
import matplotlib.pyplot as plt

def load_outputs(cleaned_df, report_df):
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    cleaned_df.to_csv("data/cleaned_data.csv", index=False)
    report_df.to_csv("data/data_quality_report.csv", index=False)

    total_sales = cleaned_df["sales_amount"].sum()
    total_records = len(cleaned_df)
    total_customers = cleaned_df["customerid"].nunique()
    total_countries = cleaned_df["country"].nunique()

    sales_by_country = (
        cleaned_df.groupby("country")["sales_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    monthly_sales = (
        cleaned_df.groupby("invoice_month")["sales_amount"]
        .sum()
        .reset_index()
    )

    plt.figure(figsize=(10, 5))
    sales_by_country.plot(kind="bar")
    plt.title("Top 10 Countries by Sales")
    plt.xlabel("Country")
    plt.ylabel("Sales Amount")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("output/sales_by_country.png")
    plt.close()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly_sales["invoice_month"], monthly_sales["sales_amount"], marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("output/monthly_sales_trend.png")
    plt.close()

    with open("output/summary_report.txt", "w") as f:
        f.write("AUTOMATED ETL PIPELINE SUMMARY REPORT\n")
        f.write("====================================\n\n")
        f.write(f"Total Records After Cleaning: {total_records}\n")
        f.write(f"Total Sales: {total_sales:.2f}\n")
        f.write(f"Unique Customers: {total_customers}\n")
        f.write(f"Countries Covered: {total_countries}\n\n")

        f.write("Top 5 Countries by Sales:\n")
        for country, sales in sales_by_country.head(5).items():
            f.write(f"- {country}: {sales:.2f}\n")

    print("Loaded cleaned data and generated output files.")