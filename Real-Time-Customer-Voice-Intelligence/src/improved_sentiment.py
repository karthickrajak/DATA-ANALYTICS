import pandas as pd


INPUT_FILE = "data/customer_feedback_enriched.csv"
OUTPUT_FILE = "data/customer_voice_final.csv"


def rating_to_sentiment(rating):

    if rating <= 2:
        return "Negative"

    elif rating == 3:
        return "Neutral"

    else:
        return "Positive"


def main():

    print("Loading enriched customer feedback...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Total records: {len(df):,}")

    # Convert rating to numeric
    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    # Create business-validated sentiment
    df["final_sentiment"] = df["rating"].apply(
        rating_to_sentiment
    )

    # Compare VADER vs rating-based sentiment
    df["sentiment_match"] = (
        df["sentiment"] == df["final_sentiment"]
    )

    print("\n--- FINAL SENTIMENT DISTRIBUTION ---")

    print(
        df["final_sentiment"]
        .value_counts()
    )

    print("\n--- VADER vs FINAL SENTIMENT ---")

    comparison = pd.crosstab(
        df["sentiment"],
        df["final_sentiment"]
    )

    print(comparison)

    print("\n--- SENTIMENT MODEL AGREEMENT ---")

    agreement = df["sentiment_match"].mean() * 100

    print(
        f"VADER agreement with rating: "
        f"{agreement:.2f}%"
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        f"\nFinal dataset saved to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()