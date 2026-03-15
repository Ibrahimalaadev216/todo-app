from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# إنشاء الداتابيز
def init_db():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            done INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row
    return conn

# GET - جيب كل التasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = get_db()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return jsonify([dict(t) for t in tasks])

# POST - ضيف task جديدة
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    conn = get_db()
    conn.execute('INSERT INTO tasks (text) VALUES (?)', (data['text'],))
    conn.commit()
    task = conn.execute('SELECT * FROM tasks ORDER BY id DESC LIMIT 1').fetchone()
    conn.close()
    return jsonify(dict(task)), 201

# PUT - عدّل task
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    conn = get_db()
    conn.execute('UPDATE tasks SET done = NOT done WHERE id = ?', (task_id,))
    conn.commit()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()
    return jsonify(dict(task))

# DELETE - امسح task
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = get_db()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Deleted'})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)