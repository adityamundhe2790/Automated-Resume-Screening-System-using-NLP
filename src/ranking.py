import pandas as pd

def rank_resumes(df, similarity_scores):

    df["Similarity Score"] = similarity_scores

    ranked_df = df.sort_values(
        by="Similarity Score",
        ascending=False
    )

    return ranked_df