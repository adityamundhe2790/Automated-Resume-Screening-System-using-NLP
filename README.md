# Automated Resume Screening System using NLP

## Overview

The Automated Resume Screening System using NLP is an AI-powered Applicant Tracking System (ATS) designed to intelligently rank and shortlist resumes based on job descriptions. The project leverages Natural Language Processing (NLP), TF-IDF Vectorization, and Cosine Similarity to automate resume screening and candidate evaluation.

This system helps recruiters and hiring teams reduce manual effort by automatically analyzing resumes and generating ranking reports based on skill relevance and similarity scores.

---

## Features

- AI-powered resume screening
- NLP-based text preprocessing
- TF-IDF vectorization for feature extraction
- Cosine similarity-based resume ranking
- Intelligent resume filtering
- Automated candidate shortlisting
- Interactive Streamlit dashboard
- CSV report generation
- Data visualization and analytics
- Dynamic job description matching

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- NLP Techniques
- TF-IDF Vectorizer
- Cosine Similarity

---

## Project Structure

Automated-Resume-Screening-System-using-NLP/

│

├── data/
│   ├── Resume.csv
│   └── job_description.txt

│

├── outputs/
│   ├── full_ranking_report.csv
│   └── shortlisted_candidates.csv

│

├── src/
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── similarity.py
│   ├── ranking.py
│   └── report_generator.py

│

├── app.py
├── main.py
├── styles.css
├── requirements.txt
├── .gitignore
└── README.md

---

## How It Works

### Step 1 — Resume Dataset Loading

The system loads resume data from a Kaggle dataset containing multiple candidate resumes.

### Step 2 — Job Description Input

Recruiters provide a custom job description through the dashboard.

### Step 3 — NLP Preprocessing

Resume text and job descriptions are cleaned using:
- Lowercasing
- Special character removal
- Whitespace normalization

### Step 4 — TF-IDF Vectorization

The cleaned text is converted into numerical vectors using TF-IDF.

### Step 5 — Similarity Calculation

Cosine Similarity is used to compare resumes against the job description.

### Step 6 — Resume Ranking

Candidates are ranked based on similarity scores.

### Step 7 — Candidate Shortlisting

The system automatically shortlists candidates above a predefined threshold.

### Step 8 — Dashboard Analytics

Interactive charts and analytics are displayed using Streamlit and Plotly.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/adityamundhe2790/Automated-Resume-Screening-System-using-NLP.git
