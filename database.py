import psycopg2

import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "online_quiz_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT", "5432")
    )


def get_questions():
    """Fetch quiz questions from PostgreSQL."""

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    id,
                    question,
                    option_a,
                    option_b,
                    option_c,
                    option_d,
                    correct_answer
                FROM questions
                ORDER BY id;
            """)

            rows = cursor.fetchall()

        questions = []

        for row in rows:
            question = {
                "id": row[0],
                "question": row[1],
                "options": [
                    row[2],
                    row[3],
                    row[4],
                    row[5]
                ],
                "answer": row[6]
            }

            questions.append(question)

        return questions

    finally:
        connection.close()