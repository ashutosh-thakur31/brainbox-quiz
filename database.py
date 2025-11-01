import sqlite3
import os

class Database:
    def __init__(self):
        self.db_path = "quiz_database.db"
        self.create_database()
        self.add_admin_user()
        self.add_sample_questions()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def create_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                uid TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                password TEXT NOT NULL,
                mobile TEXT NOT NULL,
                attempts INTEGER DEFAULT 0,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create questions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                option_a TEXT NOT NULL,
                option_b TEXT NOT NULL,
                option_c TEXT NOT NULL,
                option_d TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                uid TEXT NOT NULL,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (uid) REFERENCES users (uid)
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Database created successfully!")
    
    def add_admin_user(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM users WHERE uid = 'admin'")
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO users (uid, name, password, mobile) VALUES (?, ?, ?, ?)",
                ('admin', 'Administrator', 'python', '9090')
            )
            print("✅ Admin user created!")
        
        conn.commit()
        conn.close()
    
    def add_sample_questions(self):
        questions = [
    {
        "question": "Which of the following best describes a distributed database system?",
        "options": ["A database stored on a single server", "A database that supports multiple users simultaneously", "A database that is physically distributed across multiple sites", "A database without normalization"],
        "answer": "A database that is physically distributed across multiple sites"
    },
    {
        "question": "The main goal of data fragmentation in distributed databases is:",
        "options": ["Data duplication", "Data compression", "Data security", "Improved performance and locality of access"],
        "answer": "Improved performance and locality of access"
    },
    {
        "question": "In horizontal fragmentation, the relation is divided based on:",
        "options": ["Columns", "Rows", "Both rows and columns", "Attributes only"],
        "answer": "Rows"
    },
    {
        "question": "Which of the following ensures consistency in a distributed transaction?",
        "options": ["Deadlock", "Two-Phase Commit Protocol (2PC)", "Replication", "Caching"],
        "answer": "Two-Phase Commit Protocol (2PC)"
    },
    {
        "question": "What is the purpose of replication in distributed databases?",
        "options": ["Reduce data redundancy", "Increase data consistency", "Improve availability and reliability", "Reduce security risks"],
        "answer": "Improve availability and reliability"
    },
    {
        "question": "Which of the following is NOT a transparency feature in ADBMS?",
        "options": ["Fragmentation transparency", "Replication transparency", "Network transparency", "Query transparency"],
        "answer": "Query transparency"
    },
    {
        "question": "Which of the following languages is used for distributed database query processing?",
        "options": ["SQL", "DSQL", "PL/SQL", "NoSQL"],
        "answer": "DSQL"
    },
    {
        "question": "What is the biggest challenge in distributed database management?",
        "options": ["Data storage", "Data normalization", "Maintaining data consistency and concurrency", "Query optimization"],
        "answer": "Maintaining data consistency and concurrency"
    },
    {
        "question": "Which of the following is an example of a distributed database system?",
        "options": ["Oracle", "MongoDB", "Google Spanner", "MS Access"],
        "answer": "Google Spanner"
    },
    {
        "question": "The CAP theorem in distributed systems stands for:",
        "options": ["Consistency, Availability, Partition tolerance", "Control, Access, Performance", "Centralization, Accuracy, Parallelism", "Cache, Access, Persistence"],
        "answer": "Consistency, Availability, Partition tolerance"
    },
    {
        "question": "What will be the output of print(type({1,2,3}))?",
        "options": ["<class 'list'>", "<class 'tuple'>", "<class 'set'>", "<class 'dict'>"],
        "answer": "<class 'set'>"
    },
    {
        "question": "Which keyword is used for exception handling in Python?",
        "options": ["try", "except", "catch", "Both try and except"],
        "answer": "Both try and except"
    },
    {
        "question": "What is the output of x = [1, 2, 3]; print(x[1:])?",
        "options": ["[1]", "[2, 3]", "[1, 2]", "Error"],
        "answer": "[2, 3]"
    },
    {
        "question": "Which of the following data structures is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple"
    },
    {
        "question": "What does the len() function return when applied to a string?",
        "options": ["Number of characters", "Number of words", "Number of sentences", "ASCII value"],
        "answer": "Number of characters"
    },
    {
        "question": "What is the correct way to open a file for reading in Python?",
        "options": ["open('file.txt', 'r')", "open('file.txt', 'w')", "open('file.txt', 'rw')", "open('file.txt', 'x')"],
        "answer": "open('file.txt', 'r')"
    },
    {
        "question": "Which library is commonly used for database connectivity in Python?",
        "options": ["pandas", "sqlite3", "os", "sys"],
        "answer": "sqlite3"
    },
    {
        "question": "What will the following code print? for i in range(2, 6): print(i, end=' ')",
        "options": ["2 3 4 5", "2 3 4 5 6", "1 2 3 4", "3 4 5 6"],
        "answer": "2 3 4 5"
    },
    {
        "question": "What is the output of print(bool(0), bool(1))?",
        "options": ["True False", "False True", "0 1", "None None"],
        "answer": "False True"
    },
    {
        "question": "Which of the following functions is used to find the memory address of an object?",
        "options": ["id()", "type()", "dir()", "loc()"],
        "answer": "id()"
    }
]

      
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM questions")
        if cursor.fetchone()[0] == 0:
            for q in questions:
                # Find the correct answer letter (a/b/c/d)
                correct_letter = None
                for i, option in enumerate(q["options"]):
                    if option == q["answer"]:
                        correct_letter = ['a', 'b', 'c', 'd'][i]
                        break
                
                if correct_letter is None:
                    print(f"⚠️ Warning: Correct answer '{q['answer']}' not found in options for question: {q['question']}")
                    continue
                
                cursor.execute(
                    "INSERT INTO questions (question, option_a, option_b, option_c, option_d, correct_answer) VALUES (?, ?, ?, ?, ?, ?)",
                    (q["question"], q["options"][0], q["options"][1], q["options"][2], q["options"][3], correct_letter)
                )
            print(f"✅ {len(questions)} sample questions added!")
        
        conn.commit()
        conn.close()