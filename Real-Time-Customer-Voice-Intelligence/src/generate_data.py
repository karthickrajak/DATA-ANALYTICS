import pandas as pd
import random
from datetime import datetime, timedelta


# ============================================
# RANDOM SEED
# ============================================

random.seed(42)


# ============================================
# MASTER DATA
# ============================================

products = [
    "Mobile App",
    "Internet Banking",
    "Credit Card",
    "Personal Loan",
    "UPI Payments",
    "Customer Support"
]


channels = [
    "Email",
    "Chat",
    "Phone",
    "Website",
    "Mobile App",
    "Social Media"
]


regions = [
    "Chennai",
    "Bangalore",
    "Hyderabad",
    "Mumbai",
    "Delhi",
    "Pune",
    "Kolkata"
]


customer_segments = [
    "New Customer",
    "Regular Customer",
    "Premium Customer"
]


# ============================================
# ISSUE + SENTIMENT FEEDBACK TEMPLATES
# ============================================

issue_templates = {

    "Payment": {

        "Positive": [
            "My payment was processed quickly",
            "The payment was successful",
            "The transaction was completed without any problem"
        ],

        "Neutral": [
            "The payment transaction is still pending",
            "I received an update about my payment"
        ],

        "Negative": [
            "My payment failed but money was deducted",
            "I was charged twice for the same transaction",
            "The payment transaction failed"
        ]
    },


    "App": {

        "Positive": [
            "The mobile app is easy to use",
            "The application works very well",
            "I had a good experience using the app"
        ],

        "Neutral": [
            "The application is working normally",
            "The app is okay"
        ],

        "Negative": [
            "The mobile app keeps crashing",
            "The application is very slow",
            "I cannot login to the mobile application"
        ]
    },


    "Support": {

        "Positive": [
            "Customer support resolved my issue quickly",
            "The support executive was helpful",
            "I received excellent support"
        ],

        "Neutral": [
            "I received an update from support",
            "The support process was okay"
        ],

        "Negative": [
            "Customer support did not resolve my issue",
            "I have been waiting for a response from support",
            "The support executive was not helpful"
        ]
    },


    "Loan": {

        "Positive": [
            "My loan was approved quickly",
            "The loan process was easy",
            "I received my loan update quickly"
        ],

        "Neutral": [
            "I received an update about my loan",
            "My loan application is being processed"
        ],

        "Negative": [
            "My loan application is taking too long",
            "I have not received an update about my loan",
            "The loan processing time is very high"
        ]
    },


    "Delivery": {

        "Positive": [
            "The service was delivered on time",
            "My request was completed quickly",
            "The service was delivered successfully"
        ],

        "Neutral": [
            "I received an update about my service request",
            "The service request is being processed"
        ],

        "Negative": [
            "My service request is taking too long",
            "The requested service was not delivered on time",
            "There is a delay in delivery"
        ]
    }
}


# ============================================
# GENERAL FEEDBACK
# ============================================

general_feedback = {

    "Positive": [
        "The service was excellent",
        "Very happy with the quick response",
        "The issue was resolved quickly",
        "Great customer experience",
        "Very satisfied with the service",
        "The service worked very well"
    ],

    "Neutral": [
        "I received the requested information",
        "The service was okay",
        "The process was completed",
        "I received an update regarding my request",
        "The service worked as expected"
    ],

    "Negative": [
        "The service was disappointing",
        "I am unhappy with the experience",
        "My issue was not resolved",
        "The response was too slow",
        "I am not satisfied with the service"
    ]
}


# ============================================
# GENERATE FEEDBACK
# ============================================

def generate_feedback(issue, sentiment):

    # 80% chance of issue-specific feedback
    # 20% chance of general feedback

    if issue and random.random() < 0.80:

        return random.choice(
            issue_templates[issue][sentiment]
        )

    return random.choice(
        general_feedback[sentiment]
    )


# ============================================
# GENERATE DATA
# ============================================

records = []


start_date = datetime(2026, 1, 1)


for i in range(10000):

    # ----------------------------------------
    # Sentiment distribution
    # ----------------------------------------

    sentiment = random.choices(
        ["Positive", "Neutral", "Negative"],
        weights=[45, 20, 35]
    )[0]


    # ----------------------------------------
    # Select issue
    # ----------------------------------------

    issue = random.choice(
        list(issue_templates.keys())
    )


    # ----------------------------------------
    # Generate date
    # ----------------------------------------

    feedback_date = start_date + timedelta(
        days=random.randint(0, 238)
    )


    # ----------------------------------------
    # Generate rating
    # ----------------------------------------

    rating_map = {

        "Positive": random.choices(
            [4, 5],
            weights=[40, 60]
        )[0],

        "Neutral": random.choices(
            [3, 4],
            weights=[70, 30]
        )[0],

        "Negative": random.choices(
            [1, 2],
            weights=[60, 40]
        )[0]
    }


    rating = rating_map[sentiment]


    # ----------------------------------------
    # Create record
    # ----------------------------------------

    record = {

        "feedback_id":
            f"FB{i + 1:06d}",

        "customer_id":
            f"CUST{random.randint(1, 3000):05d}",

        "feedback_date":
            feedback_date.date(),

        "product":
            random.choice(products),

        "channel":
            random.choice(channels),

        "region":
            random.choice(regions),

        "customer_segment":
            random.choice(customer_segments),

        "rating":
            rating,

        "feedback_text":
            generate_feedback(
                issue,
                sentiment
            )
    }


    records.append(record)


# ============================================
# CREATE DATAFRAME
# ============================================

df = pd.DataFrame(records)


# ============================================
# SAVE DATASET
# ============================================

output_path = "data/customer_feedback.csv"


df.to_csv(
    output_path,
    index=False
)


# ============================================
# OUTPUT INFORMATION
# ============================================

print("Dataset generated successfully!")

print(
    f"Total records: {len(df):,}"
)

print(
    f"Saved to: {output_path}"
)

print()


print("--- RATING DISTRIBUTION ---")

print(
    df["rating"].value_counts()
    .sort_index()
)


print()


print("--- SAMPLE DATA ---")

print(
    df.head(10).to_string(index=False)
)