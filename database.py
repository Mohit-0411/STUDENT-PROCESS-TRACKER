import sqlite3


class Database:
    """
    Two tables linked together:
      students      -> one row per PERSON       (student_id, name, phone, email)
      applications  -> one row per APPLICATION  (application_id, student_id, course, country, university, stage, notes)
    One student can have many applications, but always keeps the SAME student_id.
    """

    def __init__(self, db_name="tracker.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    # ---------- Setup ----------
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                email TEXT
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS applications (
                application_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                course_interested TEXT,
                country TEXT,
                university TEXT,
                stage TEXT,
                notes TEXT,
                FOREIGN KEY (student_id) REFERENCES students (student_id)
            )
        ''')
        self.conn.commit()
