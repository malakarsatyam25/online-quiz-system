# 📝 Online Quiz System

## 📌 Project Overview

The Online Quiz System is a Python-based web application that allows users to take a Python knowledge quiz and view their results.

The application uses Streamlit to provide a user-friendly interface and PostgreSQL to store quiz questions and user results.

## 🚀 Features

- User name input
- Multiple-choice Python quiz
- Questions retrieved from a PostgreSQL database
- Automatic score calculation
- Correct and incorrect answer counts
- Percentage calculation
- Performance feedback based on the score
- Quiz results stored in PostgreSQL

## 🛠️ Technologies Used

- Python
- Streamlit
- PostgreSQL
- psycopg2

## 📂 Project Structure

```text
online-quiz-system/
│
├── main.py
├── database.py
├── insert_questions.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd online-quiz-system
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Install PostgreSQL and ensure the database server is running.

Create a database named:

```text
online_quiz_db
```

Create the required tables:

```sql
CREATE TABLE questions (
    id SERIAL PRIMARY KEY,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL
);

CREATE TABLE quiz_results (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    total_questions INTEGER NOT NULL,
    correct_answers INTEGER NOT NULL,
    percentage NUMERIC(5, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 5. Configure database credentials

Update `database.py` with your local PostgreSQL connection settings.

Never publish your database password or other secrets to GitHub.

### 6. Add quiz questions

Run the question insertion script if your database does not already contain the sample questions:

```bash
python insert_questions.py
```

Avoid running this script repeatedly unless it prevents duplicate questions.

### 7. Run the application

```bash
python -m streamlit run main.py
```

Open the local URL displayed in the terminal.

## 📊 How It Works

1. The application retrieves questions from PostgreSQL.
2. The user enters their name and selects answers.
3. The application compares the selected answers with the correct answers.
4. It calculates the score and percentage.
5. It displays the quiz results.
6. It saves the results in the PostgreSQL database.

## 🔮 Future Improvements

- User registration and login
- Quiz history and leaderboard
- Different quiz categories
- Timer-based quizzes
- Admin panel for managing questions
- Online deployment

## 👨‍💻 Author

**Satyam Malakar**

Computer Science Engineering Graduate

**Project:** Online Quiz System