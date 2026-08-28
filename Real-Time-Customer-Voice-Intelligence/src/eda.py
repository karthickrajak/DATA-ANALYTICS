import pandas as pd


INPUT_FILE = "data/customer_feedback_clean.csv"


def main():

    df = pd.read_csv(INPUT_FILE)

    print("\n====================================")
    print("CUSTOMER VOICE - EDA")
    print("====================================")

    # -------------------------------
    # 1. Overall Statistics
    # -------------------------------

    print("\n--- OVERALL STATISTICS ---")

    print(f"Total Feedback: {len(df):,}")
    print(f"Unique Customers: {df['customer_id'].nunique():,}")
    print(f"Average Rating: {df['rating'].mean():.2f}")

    # -------------------------------
    # 2. Rating Distribution
    # -------------------------------

    print("\n--- RATING DISTRIBUTION ---")

    rating_distribution = (
        df["rating"]
        .value_counts()
        .sort_index()
    )

    print(rating_distribution)

    # -------------------------------
    # 3. Product Performance
    # -------------------------------

    print("\n--- PRODUCT PERFORMANCE ---")

    product_analysis = (
        df.groupby("product")
        .agg(
            feedback_count=("feedback_id", "count"),
            average_rating=("rating", "mean")
        )
        .sort_values(
            "average_rating",
            ascending=False
        )
    )

    print(product_analysis.round(2))

    # -------------------------------
    # 4. Channel Performance
    # -------------------------------

    print("\n--- CHANNEL PERFORMANCE ---")

    channel_analysis = (
        df.groupby("channel")
        .agg(
            feedback_count=("feedback_id", "count"),
            average_rating=("rating", "mean")
        )
        .sort_values(
            "average_rating",
            ascending=False
        )
    )

    print(channel_analysis.round(2))

    # -------------------------------
    # 5. Customer Segment
    # -------------------------------

    print("\n--- CUSTOMER SEGMENTS ---")

    segment_analysis = (
        df.groupby("customer_segment")
        .agg(
            feedback_count=("feedback_id", "count"),
            average_rating=("rating", "mean")
        )
        .sort_values(
            "average_rating",
            ascending=False
        )
    )

    print(segment_analysis.round(2))

    # -------------------------------
    # 6. Region Analysis
    # -------------------------------

    print("\n--- REGION PERFORMANCE ---")

    region_analysis = (
        df.groupby("region")
        .agg(
            feedback_count=("feedback_id", "count"),
            average_rating=("rating", "mean")
        )
        .sort_values(
            "average_rating",
            ascending=False
        )
    )

    print(region_analysis.round(2))

    # -------------------------------
    # 7. Monthly Feedback Volume
    # -------------------------------

    print("\n--- MONTHLY FEEDBACK VOLUME ---")

    df["feedback_date"] = pd.to_datetime(
        df["feedback_date"]
    )

    monthly_feedback = (
        df.groupby(
            df["feedback_date"].dt.to_period("M")
        )
        .size()
    )

    print(monthly_feedback)


if __name__ == "__main__":
    main()