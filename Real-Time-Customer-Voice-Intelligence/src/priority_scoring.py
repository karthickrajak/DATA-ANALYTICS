import pandas as pd


INPUT_FILE = "data/customer_voice_final.csv"
OUTPUT_FILE = "data/customer_voice_prioritized.csv"


def calculate_priority(row):

    score = 0

    # --------------------------------
    # Rating contribution
    # --------------------------------

    if row["rating"] == 1:
        score += 50

    elif row["rating"] == 2:
        score += 35

    elif row["rating"] == 3:
        score += 15

    # --------------------------------
    # Sentiment contribution
    # --------------------------------

    if row["final_sentiment"] == "Negative":
        score += 30

    elif row["final_sentiment"] == "Neutral":
        score += 10

    # --------------------------------
    # Customer segment contribution
    # --------------------------------

    if row["customer_segment"] == "Premium Customer":
        score += 15

    elif row["customer_segment"] == "Regular Customer":
        score += 10

    # --------------------------------
    # Channel contribution
    # --------------------------------

    if row["channel"] == "Social Media":
        score += 10

    elif row["channel"] == "Phone":
        score += 5

    # --------------------------------
    # Priority classification
    # --------------------------------

    if score >= 70:
        priority = "Critical"

    elif score >= 45:
        priority = "High"

    elif score >= 25:
        priority = "Medium"

    else:
        priority = "Low"

    return score, priority


def main():

    print("Loading final customer voice data...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Total records: {len(df):,}")

    # Calculate priority
    results = df.apply(
        calculate_priority,
        axis=1
    )

    df["priority_score"] = results.apply(
        lambda x: x[0]
    )

    df["priority_level"] = results.apply(
        lambda x: x[1]
    )

    # Save prioritized dataset
    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nPriority scoring completed!")

    print("\n--- PRIORITY DISTRIBUTION ---")

    print(
        df["priority_level"]
        .value_counts()
    )

    print("\n--- AVERAGE PRIORITY SCORE ---")

    print(
        df.groupby("priority_level")["priority_score"]
        .mean()
        .sort_values(ascending=False)
        .round(2)
    )

    print("\n--- TOP 10 PRIORITY FEEDBACK ---")

    top_priority = (
        df.sort_values(
            "priority_score",
            ascending=False
        )
        [
            [
                "feedback_id",
                "feedback_text",
                "rating",
                "final_sentiment",
                "issue_category",
                "customer_segment",
                "priority_score",
                "priority_level"
            ]
        ]
        .head(10)
    )

    print(top_priority.to_string(index=False))

    print(
        f"\nPrioritized dataset saved to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()