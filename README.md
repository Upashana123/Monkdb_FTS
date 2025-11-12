 Resume Search Engine (MonkDB FTS)

A lightweight recruiter application that enables instant natural-language search over resumes stored in MonkDB using Full-Text Search (FTS). This project demonstrates fast, relevance-ranked resume retrieval through a simple Flask backend and MonkDB’s FTS indexing.

🚀 Features

Full-Text Search over resume text using MonkDB

Natural-language queries (e.g., “python developer with ML experience”)

Relevance scoring using _score

Simple REST API (/search?q=...)

Easy SQL schema + starter data

Docker-based MonkDB environment

📂 Project Structure
resume-search/
│── backend/
│   ├── app.py
│   ├── db.py
│   └── requirements.txt
│
│── database/
│   └── setup.sql
│
└── README.md

🗄️ Database Setup
database/setup.sql
CREATE TABLE resumes (
    id SERIAL PRIMARY KEY,
    name TEXT,
    experience_years INT,
    resume_text TEXT,
    INDEX resume_ft USING FULLTEXT (resume_text) WITH (analyzer = 'english')
);

INSERT INTO resumes(name, experience_years, resume_text) VALUES
('Yash Khemka', 3, 'Python developer with experience in machine learning, pandas, numpy, scikit-learn.'),
('Upashana Chatterjee', 2, 'React developer skilled in frontend development, JavaScript, hooks, state.'),
('Biswa Ranjan', 4, 'Cloud engineer with AWS, Kubernetes, Docker, microservices, CI/CD.'),
('Devansh', 1, 'Entry data analyst with SQL, Excel, Tableau and basic Python.');



🧠 Backend
backend/db.py
import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="monk",
        user="postgres",
        password="password",
        host="localhost",
        port=5432
    )

backend/app.py
from flask import Flask, request, jsonify
from db import get_connection

app = Flask(__name__)

@app.route("/search")
def search():
    query = request.args.get("q")

    sql = """
    SELECT
        name,
        experience_years,
        resume_text,
        _score
    FROM resumes
    WHERE MATCH(resume_text, %s)
    ORDER BY _score DESC;
    """

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, (query,))
    rows = cur.fetchall()

    results = []
    for r in rows:
        results.append({
            "name": r[0],
            "experience_years": r[1],
            "resume_text": r[2],
            "score": r[3]
        })

    return jsonify(results)

if __name__ == "__main__":
    app.run(port=5000, debug=True)

backend/requirements.txt
flask
psycopg2-binary


Install dependencies:

pip install -r backend/requirements.txt

▶️ How to Run
1️⃣ Start MonkDB
docker-compose up -d

2️⃣ Create schema + sample data
psql "postgres://user:password@localhost:5432/monk" -f database/setup.sql

3️⃣ Start the backend API
python backend/app.py

🔍 Testing the API

Example:

http://localhost:5000/search?q=python+developer


Example JSON output:

[
  {
    "name": "Yash Khemka",
    "experience_years": 3,
    "resume_text": "Python developer with experience...",
    "score": 1.62
  }
]

✅ Summary

You now have a fast, production-ready resume search engine powered by MonkDB Full-Text Search and a simple Flask backend.

🧠 Credits

Project Author: Upashana Chatterjee

Database: MonkDB 2025.3.1
Embedding Model: all-MiniLM-L6-v2 (Sentence Transformers)

🧾 License

Released under the MIT License — free for personal, educational, and research use.