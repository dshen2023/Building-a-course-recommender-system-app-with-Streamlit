
import streamlit as st
import pandas as pd

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("course_genre.csv")

genre_df = load_data()

genre_columns = [
    'Database',
    'Python',
    'CloudComputing',
    'DataAnalysis',
    'Containers',
    'MachineLearning',
    'ComputerVision',
    'DataScience',
    'BigData',
    'Chatbot',
    'R',
    'BackendDev',
    'FrontendDev',
    'Blockchain'
]

st.title("🎯 Course Interest Recommender")

st.write(
    "Select your interests and get personalized course recommendations."
)

selected_genres = st.multiselect(
    "Choose Interests",
    genre_columns
)

top_n = st.slider(
    "Number of Recommendations",
    min_value=1,
    max_value=20,
    value=10
)

if st.button("Recommend"):

    if not selected_genres:
        st.warning("Please select at least one interest.")

    else:

        result_df = genre_df.copy()

        result_df["Match Score"] = (
            result_df[selected_genres]
            .sum(axis=1)
        )

        result_df["Match %"] = (
            result_df["Match Score"]
            / len(selected_genres)
            * 100
        ).round(0)

        recommendations = (
            result_df[result_df["Match Score"] > 0]
            .sort_values(
                by=["Match Score", "TITLE"],
                ascending=[False, True]
            )
            .drop_duplicates(
                subset=["TITLE"]
            )
            .head(top_n)
        )

        recommendations.insert(
            0,
            "Rank",
            range(1, len(recommendations) + 1)
        )

        st.success(
            f"Selected interests: {', '.join(selected_genres)}"
        )

        st.dataframe(
            recommendations[
                [
                    "Rank",
                    "COURSE_ID",
                    "TITLE",
                    "Match Score",
                    "Match %"
                ]
            ],
            hide_index=True
        )
