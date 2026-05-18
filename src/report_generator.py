import pandas as pd

def generate_report(ranked_df):

    shortlisted = ranked_df.head(10)

    shortlisted.to_csv(
        "outputs/shortlisted_candidates.csv",
        index=False
    )

    ranked_df.to_csv(
        "outputs/full_ranking_report.csv",
        index=False
    )

    print("\nReports Generated Successfully")
    print("Saved in outputs folder")