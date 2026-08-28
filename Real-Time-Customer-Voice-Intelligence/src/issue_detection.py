import pandas as pd


INPUT_FILE = "data/customer_feedback_sentiment.csv"
OUTPUT_FILE = "data/customer_feedback_enriched.csv"


ISSUE_RULES = {

    "Payment": [
        "payment failed",
        "payment transaction",
        "money was deducted",
        "charged twice",
        "transaction is still pending",
    ],

    "App": [
        "mobile app",
        "application is very slow",
        "application keeps crashing",
        "cannot login",
        "cannot log in",
        "app keeps crashing",
    ],

    "Support": [
        "customer support",
        "support executive",
        "response from support",
        "support did not",
        "support was not",
    ],

    "Loan": [
        "loan application",
        "loan processing",
        "loan processing time",
        "update about my loan",
    ],

    "Delivery": [
        "service request is taking too long",
        "service was not delivered",
        "delivered on time",
        "delay in delivery",
    ],
}


def detect_issue(text):

    text = text.lower().strip()

    # Check specific phrases first
    for issue, phrases in ISSUE_RULES.items():

        for phrase in phrases:

            if phrase in text:
                return issue

    return "Other"


def main():

    print("Loading sentiment data...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Total records: {len(df):,}")

    df["issue_category"] = (
        df["feedback_text"]
        .apply(detect_issue)
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nImproved issue detection completed!")

    print("\n--- ISSUE DISTRIBUTION ---")

    print(
        df["issue_category"]
        .value_counts()
    )

    print("\n--- ISSUE × SENTIMENT ---")

    issue_sentiment = pd.crosstab(
        df["issue_category"],
        df["sentiment"]
    )

    print(issue_sentiment)

    print("\n--- SAMPLE RESULTS ---")

    print(
        df[
            [
                "feedback_text",
                "sentiment",
                "sentiment_score",
                "issue_category"
            ]
        ]
        .head(15)
        .to_string(index=False)
    )

    print(
        f"\nEnriched dataset saved to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()