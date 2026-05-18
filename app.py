import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.data_loader import load_resume_data
from src.preprocess import clean_text
from src.similarity import calculate_similarity
from src.ranking import rank_resumes

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI ATS Dashboard",
    page_icon="🚀",
    layout="wide"
)

# ==========================================
# LOAD CSS
# ==========================================

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================================
# TITLE
# ==========================================

st.markdown("""
# 🚀 AI-Powered Resume Screening Dashboard
### Intelligent ATS ranking using NLP + TF-IDF + Cosine Similarity
""")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "",
    [
        "Dashboard",
        "Analytics",
        "Insights"
    ]
)

st.sidebar.markdown("---")

st.sidebar.header("Filters")

threshold = st.sidebar.slider(
    "Shortlisting Threshold",
    0.00,
    1.00,
    0.05
)

resume_limit = st.sidebar.slider(
    "Resume Limit",
    10,
    500,
    100
)

# ==========================================
# LOAD DATA
# ==========================================

df = load_resume_data("data/Resume.csv")

# ==========================================
# JOB DESCRIPTION
# ==========================================

default_jd = """
We are hiring an Information Technology professional.

Required Skills:
Software Development
Technical Support
Database Management
Project Management
Communication
SQL
Python
Automation
Cloud Computing
Problem Solving
"""

st.subheader("Job Description")

job_description = st.text_area(
    "",
    default_jd,
    height=220
)

# ==========================================
# PROCESS BUTTON
# ==========================================

if st.button("Run ATS Screening"):

    with st.spinner("Screening resumes..."):

        # Clean JD
        job_description = clean_text(
            job_description
        )

        # Clean resumes
        df["Cleaned Resume"] = df[
            "Resume_str"
        ].apply(clean_text)

        # Remove empty resumes
        df = df[
            df["Cleaned Resume"].str.strip() != ""
        ]

        # Limit resumes
        df = df.head(resume_limit)

        # Similarity
        similarity_scores = calculate_similarity(
            job_description,
            df["Cleaned Resume"]
        )

        # Rank resumes
        ranked_df = rank_resumes(
            df,
            similarity_scores
        )

        # Shortlisting
        ranked_df["Shortlisted"] = ranked_df[
            "Similarity Score"
        ].apply(
            lambda score:
            "YES" if score >= threshold else "NO"
        )

        # ==========================================
        # METRICS
        # ==========================================

        total_resumes = len(ranked_df)

        shortlisted_count = (
            ranked_df["Shortlisted"] == "YES"
        ).sum()

        avg_score = (
            ranked_df["Similarity Score"].mean()
        ) * 100

        top_score = (
            ranked_df["Similarity Score"].max()
        ) * 100

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Resumes",
                total_resumes
            )

        with col2:
            st.metric(
                "Shortlisted",
                shortlisted_count
            )

        with col3:
            st.metric(
                "Average Score",
                f"{avg_score:.2f}%"
            )

        with col4:
            st.metric(
                "Top Score",
                f"{top_score:.2f}%"
            )

        # ==========================================
        # CHARTS
        # ==========================================

        left, right = st.columns(2)

        # Pie Chart
        with left:

            pie_df = ranked_df[
                "Shortlisted"
            ].value_counts().reset_index()

            pie_df.columns = [
                "Status",
                "Count"
            ]

            fig1 = px.pie(
                pie_df,
                names="Status",
                values="Count",
                hole=0.6,
                color_discrete_sequence=[
                    "#00ff88",
                    "#ff1744"
                ]
            )

            fig1.update_layout(
                paper_bgcolor="#021b0f",
                plot_bgcolor="#021b0f",
                font_color="white"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        # Line Chart
        with right:

            top10 = ranked_df.head(10)

            fig2 = go.Figure()

            fig2.add_trace(
                go.Scatter(
                    x=list(range(1,11)),
                    y=top10[
                        "Similarity Score"
                    ] * 100,
                    mode='lines+markers'
                )
            )

            fig2.update_layout(
                title="Top Candidate Scores",
                paper_bgcolor="#021b0f",
                plot_bgcolor="#021b0f",
                font_color="white"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        # ==========================================
        # TABLE
        # ==========================================

        st.subheader("Top Ranked Candidates")

        display_df = ranked_df[
            [
                "Category",
                "Similarity Score",
                "Shortlisted"
            ]
        ].copy()

        display_df["Similarity Score"] = (
            display_df["Similarity Score"] * 100
        ).round(2)

        st.dataframe(
            display_df.head(20),
            use_container_width=True
        )

        # ==========================================
        # DOWNLOAD BUTTON
        # ==========================================

        csv = ranked_df.to_csv(index=False)

        st.download_button(
            "Export CSV",
            csv,
            "ats_report.csv",
            "text/csv"
        )

        st.success(
            "ATS Screening Completed Successfully"
        )