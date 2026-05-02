import sqlite3
import os

DATABASE = "todos.db"

def init_db():
    if os.path.exists(DATABASE):
        os.remove(DATABASE)
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed BOOLEAN NOT NULL CHECK (completed IN (0, 1)),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert some sample data
    cursor.execute("INSERT INTO todos (task, completed) VALUES (?, ?)", ('Buy groceries', 0))
    cursor.execute("INSERT INTO todos (task, completed) VALUES (?, ?)", ('Learn FastAPI', 0))
    cursor.execute("INSERT INTO todos (task, completed) VALUES (?, ?)", ('Design premium UI', 1))
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

if __name__ == '__main__':
    init_db()
