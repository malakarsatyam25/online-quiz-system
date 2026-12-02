
from database import get_connection


def insert_questions():
    questions = [
        (
            "Which keyword defines a function in Python?",
            "function", "def", "define", "fun", "def"
        ),
        (
            "Which data type stores key-value pairs?",
            "List", "Tuple", "Dictionary", "Set", "Dictionary"
        ),
        (
            "Which keyword creates a class in Python?",
            "object", "class", "create", "struct", "class"
        ),
        (
            "Which method initializes an object?",
            "start()", "__init__()", "main()", "run()", "__init__()"
        ),
        (
            "Which collection stores unique elements?",
            "List", "Tuple", "Set", "Dictionary", "Set"
        )
    ]

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            for question in questions:
                cursor.execute(
                    """
                    INSERT INTO questions
                    (question, option_a, option_b, option_c,
                     option_d, correct_answer)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    question
                )

        connection.commit()
        print("Questions inserted successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    insert_questions()
