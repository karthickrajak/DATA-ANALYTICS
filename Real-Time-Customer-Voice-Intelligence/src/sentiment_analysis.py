import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer


INPUT_FILE = "data/customer_feedback_clean.csv"
OUTPUT_FILE = "data/customer_feedback_sentiment.csv"


def analyze_sentiment(text, analyzer):

    scores = analyzer.polarity_scores(text)

    compound_score = scores["compound"]

    if compound_score >= 0.05:
        sentiment = "Positive"
    elif compound_score <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, compound_score


def main():

    print("Loading customer feedback...")

    df = pd.read_csv(INPUT_FILE)

    analyzer = SentimentIntensityAnalyzer()

    results = df["feedback_text"].apply(
        lambda text: analyze_sentiment(text, analyzer)
    )

    df["sentiment"] = results.apply(lambda x: x[0])
    df["sentiment_score"] = results.apply(lambda x: x[1])

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nSentiment analysis completed!")
    print(f"Total records: {len(df):,}")
    print(f"Saved to: {OUTPUT_FILE}")

    print("\n--- SENTIMENT DISTRIBUTION ---")
    print(df["sentiment"].value_counts())

    print("\n--- AVERAGE SENTIMENT SCORE ---")
    print(
        df.groupby("sentiment")["sentiment_score"]
        .mean()
        .round(3)
    )

    print("\n--- SAMPLE RESULTS ---")
    print(
        df[
            [
                "feedback_text",
                "sentiment",
                "sentiment_score"
            ]
        ].head(10)
    )


if __name__ == "__main__":
    main()