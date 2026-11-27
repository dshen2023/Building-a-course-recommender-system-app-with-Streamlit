
import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    course_df = pd.read_csv("course_df.csv")
    sim_df = pd.read_csv("sim_df.csv", index_col=0)
    return course_df, sim_df

course_df, sim_df = load_data()

def recommend(course_index, top_n=10):
    scores = sim_df.iloc[course_index]

    top_idx = (
        scores.sort_values(ascending=False)
        .index[1:top_n+1]
    )

    recs = course_df.iloc[top_idx].copy()
    recs["Similarity"] = scores[top_idx].values
    return recs

st.title("🎓 Course Recommender System")

selected_course = st.selectbox(
    "Select a Course",
    course_df["TITLE"]
)

top_n = st.slider(
    "Number of Recommendations",
    5,
    20,
    10
)

if st.button("Recommend"):

    course_index = course_df[
        course_df["TITLE"] == selected_course
    ].index[0]

    recs = recommend(course_index, top_n)

    st.dataframe(
        recs[["COURSE_ID", "TITLE", "Similarity"]],
        use_container_width=True
    )
