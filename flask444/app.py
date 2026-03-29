from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        date TEXT,
        time TEXT,
        priority TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route('/planner', methods=['GET', 'POST'])
def planner():
    conn = get_db_connection()

    if request.method == "POST":
        task = request.form.get("task")
        date = request.form.get("date")
        time = request.form.get("time")
        priority = request.form.get("priority")

        if task:
            conn.execute(
                "INSERT INTO tasks (task, date, time, priority) VALUES (?, ?, ?, ?)",
                (task, date, time, priority)
            )
            conn.commit()

        conn.close()
        return redirect(url_for('planner'))

    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    return render_template("planner.html", tasks=tasks)

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('planner'))

if __name__ == '__main__':
    app.run(debug=True)