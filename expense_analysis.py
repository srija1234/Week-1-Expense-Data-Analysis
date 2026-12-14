import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "expenses.csv"

def main():
    print("=" * 55)
    print("WEEK 1 - EXPENSE DATA CLEANING AND ANALYSIS")
    print("=" * 55)

    if not INPUT_FILE.exists():
        raise FileNotFoundError("expenses.csv was not found in the project folder.")

    df = pd.read_csv(INPUT_FILE)
    if df.empty:
        raise ValueError("The input dataset is empty. Add at least one expense record.")

    print("\nORIGINAL DATASET")
    print(df.to_string(index=False))
    print("\nOriginal dataset shape:", df.shape)

    print("\nMISSING VALUES")
    print(df.isnull().sum())
    duplicate_count = int(df.duplicated().sum())
    print("\nDUPLICATE RECORDS:", duplicate_count)

    # Remove exact duplicate rows.
    df = df.drop_duplicates().copy()

    # Clean text columns.
    df["Category"] = df["Category"].fillna("Unknown").astype(str).str.strip()
    df["Description"] = df["Description"].fillna("Not Specified").astype(str).str.strip()
    df.loc[df["Category"] == "", "Category"] = "Unknown"
    df.loc[df["Description"] == "", "Description"] = "Not Specified"

    # Convert amounts and dates safely.
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    invalid_date_count = int(df["Date"].isna().sum())
    df = df.dropna(subset=["Date"]).copy()

    if df.empty:
        raise ValueError("No valid dated expense records remain after cleaning.")

    # Use NumPy to calculate the median of available amounts.
    amount_values = df["Amount"].to_numpy(dtype=float)
    if np.isnan(amount_values).all():
        raise ValueError("All expense amounts are missing; a median cannot be calculated.")
    median_amount = float(np.nanmedian(amount_values))
    df["Amount"] = df["Amount"].fillna(median_amount)

    # Save cleaned data and category totals.
    df.to_csv(BASE_DIR / "clean.csv", index=False, date_format="%Y-%m-%d")
    category_totals = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    category_totals.to_csv(BASE_DIR / "category_totals.csv", header=["Total Expense"])

    print("\nCLEANED DATASET")
    print(df.to_string(index=False))
    print("\nCleaned dataset shape:", df.shape)

    print("\nCATEGORY-WISE EXPENSE TOTALS")
    print(category_totals.to_string())

    print("\nEXPENSE SUMMARY")
    print(f"Total Expense: Rs. {df['Amount'].sum():.2f}")
    print(f"Average Expense: Rs. {df['Amount'].mean():.2f}")
    print(f"Maximum Expense: Rs. {df['Amount'].max():.2f}")
    print(f"Minimum Expense: Rs. {df['Amount'].min():.2f}")

    # Create labelled bar chart.
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(category_totals.index, category_totals.values)
    ax.set_title("Category-wise Expense Analysis")
    ax.set_xlabel("Expense Categories")
    ax.set_ylabel("Total Expense (Rs.)")
    ax.tick_params(axis="x", rotation=30)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f"Rs. {height:.0f}",
                    (bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "category_expenses.png", dpi=150)
    plt.close(fig)

    print("\nBar chart saved as category_expenses.png")
    print("Analysis completed successfully!")

if __name__ == "__main__":
    main()
