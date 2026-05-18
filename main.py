from src.data_loader import load_resume_data
from src.preprocess import clean_text
from src.similarity import calculate_similarity
from src.ranking import rank_resumes
from src.report_generator import generate_report

# ==========================================
# LOAD DATASET
# ==========================================

df = load_resume_data("data/Resume.csv")

# ==========================================
# LOAD JOB DESCRIPTION
# ==========================================

with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

job_description = clean_text(job_description)

# ==========================================
# CLEAN RESUME TEXT
# ==========================================

df["Cleaned Resume"] = df["Resume_str"].apply(clean_text)

# Remove empty resumes
df = df[df["Cleaned Resume"].str.strip() != ""]

# ==========================================
# FILTER RELEVANT RESUMES
# ==========================================

relevant_keywords = [
    "information technology",
    "technical",
    "software",
    "database",
    "reporting",
    "management",
    "sharepoint",
    "project",
    "analysis",
    "communication",
    "documentation",
    "systems",
    "operations",
    "web",
    "office"
]

def keyword_match_count(resume):

    count = 0

    for keyword in relevant_keywords:

        if keyword in resume:
            count += 1

    return count

# Calculate keyword matches
df["Keyword Match Count"] = df["Cleaned Resume"].apply(
    keyword_match_count
)

# Keep resumes with at least 2 matches
df = df[df["Keyword Match Count"] >= 2]

# Sort by relevance
df = df.sort_values(
    by="Keyword Match Count",
    ascending=False
)

# Select top resumes
df = df.head(100)

print("\nRelevant Resumes Selected:", len(df))

# ==========================================
# CALCULATE ATS SIMILARITY
# ==========================================

similarity_scores = calculate_similarity(
    job_description,
    df["Cleaned Resume"]
)

# ==========================================
# RANK RESUMES
# ==========================================

ranked_df = rank_resumes(df, similarity_scores)

# ==========================================
# SHORTLISTING LOGIC
# ==========================================

ranked_df["Shortlisted"] = ranked_df[
    "Similarity Score"
].apply(
    lambda score: "YES" if score >= 0.08 else "NO"
)

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("\nTop Ranked Candidates:\n")

for index, row in ranked_df.head(10).iterrows():

    print(f"Category          : {row['Category']}")
    print(f"Keyword Matches   : {row['Keyword Match Count']}")
    print(f"Similarity Score  : {round(row['Similarity Score'] * 100, 2)}%")
    print(f"Shortlisted       : {row['Shortlisted']}")

    print("-" * 60)

# ==========================================
# GENERATE REPORTS
# ==========================================

generate_report(ranked_df)

print("\nAutomated Resume Screening Completed Successfully")
print("Reports saved inside outputs folder")