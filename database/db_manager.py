import sqlite3

class DBManager:
    def __init__(self):
        self.conn = sqlite3.connect("film.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS film (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                judul TEXT,
                genre TEXT,
                tahun TEXT,
                durasi TEXT,
                deskripsi TEXT
            )
        """)

        self.conn.commit()

    def insert(self, data):
        self.cursor.execute("""
            INSERT INTO film (judul, genre, tahun, durasi, deskripsi)
            VALUES (?, ?, ?, ?, ?)
        """, data)

        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM film")
        return self.cursor.fetchall()

    def update(self, id_film, data):
        self.cursor.execute("""
            UPDATE film
            SET judul=?, genre=?, tahun=?, durasi=?, deskripsi=?
            WHERE id=?
        """, (*data, id_film))

        self.conn.commit()

    def delete(self, id_film):
        self.cursor.execute(
            "DELETE FROM film WHERE id=?",
            (id_film,)
        )

        self.conn.commit()