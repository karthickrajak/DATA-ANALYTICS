import pandas as pd


INPUT_FILE = "data/customer_feedback.csv"
OUTPUT_FILE = "data/customer_feedback_clean.csv"


def load_data():
    return pd.read_csv(INPUT_FILE)


def clean_data(df):

    # Make a copy so the original dataset remains untouched
    df = df.copy()

    # Remove completely duplicated records
    df = df.drop_duplicates()

    # Remove duplicate feedback IDs
    df = df.drop_duplicates(subset=["feedback_id"])

    # Convert feedback date to datetime
    df["feedback_date"] = pd.to_datetime(
        df["feedback_date"],
        errors="coerce"
    )

    # Clean text fields
    text_columns = [
        "product",
        "channel",
        "region",
        "customer_segment",
        "feedback_text"
    ]

    for column in text_columns:
        df[column] = (
            df[column]
            .astype(str)
            .str.strip()
        )

    # Standardize feedback text
    df["feedback_text"] = (
        df["feedback_text"]
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    # Convert rating to numeric
    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    # Keep only valid ratings
    df = df[df["rating"].between(1, 5)]

    # Remove records with missing critical information
    critical_columns = [
        "feedback_id",
        "customer_id",
        "feedback_date",
        "product",
        "feedback_text"
    ]

    df = df.dropna(subset=critical_columns)

    return df


def validate_data(df):

    print("\n--- FINAL DATA QUALITY CHECK ---")

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate feedback IDs:")
    print(df["feedback_id"].duplicated().sum())

    print("\nInvalid ratings:")
    print((~df["rating"].between(1, 5)).sum())

    print("\nDate range:")
    print(df["feedback_date"].min())
    print(df["feedback_date"].max())


def main():

    print("Loading raw customer feedback data...")

    df = load_data()

    print(f"Raw rows: {len(df)}")

    df_clean = clean_data(df)

    print(f"Clean rows: {len(df_clean)}")

    df_clean.to_csv(
        OUTPUT_FILE,
        index=False
    )

    validate_data(df_clean)

    print("\nClean dataset saved successfully!")
    print(f"File: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
    