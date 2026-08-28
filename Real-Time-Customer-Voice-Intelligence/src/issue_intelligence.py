import pandas as pd


INPUT_FILE = "data/customer_voice_prioritized.csv"
OUTPUT_FILE = "data/issue_intelligence.csv"


def main():

    print("Loading prioritized customer voice data...")

    df = pd.read_csv(INPUT_FILE)

    # ---------------------------------------
    # Issue-level aggregation
    # ---------------------------------------

    issue_analysis = (
        df.groupby("issue_category")
        .agg(
            total_feedback=("feedback_id", "count"),
            negative_feedback=(
                "final_sentiment",
                lambda x: (x == "Negative").sum()
            ),
            critical_feedback=(
                "priority_level",
                lambda x: (x == "Critical").sum()
            ),
            average_rating=("rating", "mean"),
            average_priority=("priority_score", "mean")
        )
        .reset_index()
    )

    # ---------------------------------------
    # Negative percentage
    # ---------------------------------------

    issue_analysis["negative_rate"] = (
        issue_analysis["negative_feedback"]
        / issue_analysis["total_feedback"]
        * 100
    )

    # ---------------------------------------
    # Critical percentage
    # ---------------------------------------

    issue_analysis["critical_rate"] = (
        issue_analysis["critical_feedback"]
        / issue_analysis["total_feedback"]
        * 100
    )

    # ---------------------------------------
    # Business risk score
    # ---------------------------------------

    issue_analysis["risk_score"] = (
        issue_analysis["negative_rate"] * 0.4
        + issue_analysis["critical_rate"] * 0.4
        + (5 - issue_analysis["average_rating"]) * 20 * 0.2
    )

    # ---------------------------------------
    # Risk classification
    # ---------------------------------------

    def classify_risk(score):

        if score >= 50:
            return "Critical"

        elif score >= 30:
            return "High"

        elif score >= 15:
            return "Medium"

        return "Low"

    issue_analysis["risk_level"] = (
        issue_analysis["risk_score"]
        .apply(classify_risk)
    )

    # Sort highest risk first

    issue_analysis = issue_analysis.sort_values(
        "risk_score",
        ascending=False
    )

    # Save

    issue_analysis.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # ---------------------------------------
    # Display results
    # ---------------------------------------

    print("\n====================================")
    print("ISSUE INTELLIGENCE")
    print("====================================")

    print(
        issue_analysis.round(2).to_string(
            index=False
        )
    )

    print("\n--- TOP RISK ISSUES ---")

    print(
        issue_analysis[
            [
                "issue_category",
                "total_feedback",
                "negative_rate",
                "critical_rate",
                "average_rating",
                "risk_score",
                "risk_level"
            ]
        ]
        .head(5)
        .round(2)
        .to_string(index=False)
    )

    print(
        f"\nIssue intelligence saved to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()