from flask import Flask, request, jsonify
from db import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    return ("Thank you for using the Resume Search API.")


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
    app.run(debug=True, port=5013)
