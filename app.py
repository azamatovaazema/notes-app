from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/ready")
def ready():
    return jsonify(status="ready")

@app.get("/notes")
def notes():
    with psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "notes"),
        user=os.getenv("DB_USER", "app"),
        password=os.getenv("DB_PASSWORD")
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database()")
            return jsonify(database=cur.fetchone()[0])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
