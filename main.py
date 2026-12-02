
import streamlit as st
from database import get_questions, get_connection

# Page configuration
st.set_page_config(
    page_title="Online Quiz System",
    page_icon="📝",
    layout="centered"
)

# Application heading
st.title("📝 Online Quiz System")
st.write("Test your Python knowledge!")

st.divider()

# Load questions from PostgreSQL
try:
    questions = get_questions()
except Exception as error:
    st.error("Could not load questions from the database.")
    st.error(str(error))
    st.stop()

# Check whether questions exist
if len(questions) == 0:
    st.warning("No questions found in the database.")
    st.stop()

# Student name
name = st.text_input("Enter your name")

# Quiz form
with st.form("quiz_form"):

    st.subheader("🐍 Python Quiz")

    user_answers = []

    for index, question in enumerate(questions):

        st.write(f"**Q{index + 1}. {question['question']}**")

        answer = st.radio(
            "Select your answer:",
            options=question["options"],
            index=None,
            key=f"question_{question['id']}"
        )

        user_answers.append(answer)

    submitted = st.form_submit_button("Submit Quiz")

# Evaluate the quiz
if submitted:

    if not name.strip():
        st.warning("Please enter your name.")

    elif any(answer is None for answer in user_answers):
        st.warning("Please answer all questions before submitting.")

    else:
        score = 0

        for index, question in enumerate(questions):
            if user_answers[index] == question["answer"]:
                score += 1

        total_questions = len(questions)
        incorrect_answers = total_questions - score
        percentage = (score / total_questions) * 100

        # Display results
        st.divider()
        st.success(f"Quiz completed! Well done, {name}!")

        st.subheader("📊 Your Quiz Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Questions", total_questions)
            st.metric("Correct Answers", score)

        with col2:
            st.metric("Incorrect Answers", incorrect_answers)
            st.metric("Percentage", f"{percentage:.2f}%")

        # Performance feedback
        if percentage >= 80:
            st.balloons()
            st.success("Excellent performance!")

        elif percentage >= 60:
            st.info("Good job! Keep practicing.")

        else:
            st.warning("Keep learning and try again!")

        # Save quiz result to PostgreSQL
        try:
            connection = get_connection()

            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO quiz_results
                        (username, total_questions, correct_answers, percentage)
                        VALUES (%s, %s, %s, %s);
                        """,
                        (name.strip(), total_questions, score, percentage)
                    )

                connection.commit()

            finally:
                connection.close()

            st.success("Your quiz result has been saved successfully.")

        except Exception as error:
            st.error("Your score was calculated, but saving it to the database failed.")
            st.error(str(error))
