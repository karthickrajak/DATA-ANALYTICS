import pandas as pd


INPUT_FILE = "data/customer_voice_prioritized.csv"
OUTPUT_FILE = "data/customer_voice_trends.csv"


def main():

    print("Loading prioritized customer voice data...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Total records: {len(df):,}")

    # ---------------------------------------
    # Convert date
    # ---------------------------------------

    df["feedback_date"] = pd.to_datetime(
        df["feedback_date"]
    )

    # Create month column
    df["month"] = (
        df["feedback_date"]
        .dt.to_period("M")
        .astype(str)
    )

    # ---------------------------------------
    # Monthly issue aggregation
    # ---------------------------------------

    trend = (
        df.groupby(
            ["month", "issue_category"]
        )
        .agg(

            feedback_count=(
                "feedback_id",
                "count"
            ),

            negative_feedback=(
                "final_sentiment",
                lambda x:
                (x == "Negative").sum()
            ),

            average_rating=(
                "rating",
                "mean"
            ),

            average_priority=(
                "priority_score",
                "mean"
            ),

            critical_feedback=(
                "priority_level",
                lambda x:
                (x == "Critical").sum()
            )
        )
        .reset_index()
    )

    # ---------------------------------------
    # Negative rate
    # ---------------------------------------

    trend["negative_rate"] = (
        trend["negative_feedback"]
        / trend["feedback_count"]
        * 100
    )

    # ---------------------------------------
    # Critical rate
    # ---------------------------------------

    trend["critical_rate"] = (
        trend["critical_feedback"]
        / trend["feedback_count"]
        * 100
    )

    # ---------------------------------------
    # Month-over-month feedback change
    # ---------------------------------------

    trend = trend.sort_values(
        ["issue_category", "month"]
    )

    trend["volume_change_pct"] = (
        trend
        .groupby("issue_category")["feedback_count"]
        .pct_change()
        * 100
    )

    # ---------------------------------------
    # Month-over-month negative-rate change
    # ---------------------------------------

    trend["negative_rate_change"] = (
        trend
        .groupby("issue_category")["negative_rate"]
        .diff()
    )

    # ---------------------------------------
    # Trend classification
    # ---------------------------------------

    def classify_trend(row):

        volume_change = row["volume_change_pct"]
        negative_change = row["negative_rate_change"]

        if pd.isna(volume_change):

            return "Baseline"

        if (
            volume_change >= 15
            and negative_change >= 5
        ):

            return "🚨 Rapidly Worsening"

        elif (
            volume_change >= 5
            or negative_change >= 3
        ):

            return "⚠️ Worsening"

        elif (
            volume_change <= -10
            and negative_change <= -3
        ):

            return "🟢 Improving"

        else:

            return "Stable"

    trend["trend_status"] = (
        trend.apply(
            classify_trend,
            axis=1
        )
    )

    # ---------------------------------------
    # Round metrics
    # ---------------------------------------

    trend[
        [
            "average_rating",
            "average_priority",
            "negative_rate",
            "critical_rate",
            "volume_change_pct",
            "negative_rate_change"
        ]
    ] = trend[
        [
            "average_rating",
            "average_priority",
            "negative_rate",
            "critical_rate",
            "volume_change_pct",
            "negative_rate_change"
        ]
    ].round(2)

    # ---------------------------------------
    # Save
    # ---------------------------------------

    trend.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # ---------------------------------------
    # Output
    # ---------------------------------------

    print("\n====================================")
    print("CUSTOMER VOICE TREND ANALYSIS")
    print("====================================")

    print("\n--- MONTHLY TREND SAMPLE ---")

    print(
        trend.head(20)
        .to_string(index=False)
    )

    print("\n--- LATEST MONTH ---")

    latest_month = trend["month"].max()

    latest = trend[
        trend["month"] == latest_month
    ]

    print(
        latest[
            [
                "issue_category",
                "feedback_count",
                "negative_rate",
                "average_rating",
                "average_priority",
                "trend_status"
            ]
        ]
        .sort_values(
            "average_priority",
            ascending=False
        )
        .to_string(index=False)
    )

    print("\n--- TREND STATUS DISTRIBUTION ---")

    print(
        trend["trend_status"]
        .value_counts()
    )

    print(
        f"\nTrend dataset saved to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()