import pandas as pd

def load_resume_data(csv_path):

    df = pd.read_csv(csv_path)

    print("Dataset Loaded Successfully")
    print("Total Resumes:", len(df))

    return df