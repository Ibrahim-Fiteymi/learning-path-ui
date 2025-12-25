import streamlit as st

st.set_page_config(page_title="Learning Path Recommender", layout="centered")

st.title("Personalized Learning Path Recommendation System")
st.write("UI demo for the project (Stage bonus).")

student_id = st.text_input("Student ID")
gpa = st.number_input("GPA", min_value=0.0, max_value=4.0, step=0.1)

learning_style = st.selectbox(
    "Learning Style", ["Visual", "Auditory", "Reading/Writing", "Kinesthetic"]
)
preferred_content = st.selectbox(
    "Preferred Content", ["Text", "Video", "Quiz", "Project"]
)
study_hours = st.slider("Weekly Study Hours", 1, 40, 10)

if st.button("Get Recommendation"):
    st.subheader("Result")
    st.write(f"Student ID: {student_id}")
    st.write(f"GPA: {gpa}")
    st.write(f"Learning Style: {learning_style}")
    st.write(f"Preferred Content: {preferred_content}")
    st.write(f"Weekly Study Hours: {study_hours}")

    if gpa >= 3.0 and study_hours >= 10:
        st.success("Recommended pace: Fast")
        st.write("Suggested path: Projects + Quizzes + Advanced materials.")
    else:
        st.info("Recommended pace: Normal")
        st.write("Suggested path: Videos + Text summaries + Short quizzes.")
