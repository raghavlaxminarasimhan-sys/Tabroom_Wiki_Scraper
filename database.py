import sqlite3
from contextlib import closing


class Database:

    def __init__(self, path):
        self.path = path

    def connect(self):
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def initialize(self):
        with closing(self.connect()) as conn, conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS competitors (
                    competitor_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE
                );
                    
                CREATE TABLE IF NOT EXISTS tournaments (
                    tournament_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    tournament_date TEXT NOT NULL,
                    UNIQUE (name, tournament_date)
                );
                CREATE TABLE IF NOT EXISTS results (
                    result_id INTEGER PRIMARY KEY,
                    competitor_id INTEGER NOT NULL,
                    tournament_id INTEGER NOT NULL,
                    placement INTEGER,
                    speaker_points REAL,
                    
                    FOREIGN KEY (competitor_id)
                        REFERENCES competitors (competitor_id),
                    FOREIGN KEY (tournament_id)
                        REFERENCES tournaments (tournament_id)
                    
                    UNIQUE(competitor_id, tournament_id)
                );
        """)

    def add_sample_data(self):
        with closing(self.connect()) as conn, conn:

            conn.execute("""
                INSERT OR IGNORE INTO competitors
                VALUES (1, 'Alex Carter')
            """)

            conn.executemany("""
                INSERT OR IGNORE INTO tournaments
                VALUES (?, ?, ?)
            """, [
                (1, "Example Invitational", "2026-09-12"),
                (2, "Example Classic", "2026-10-03")
            ])

            conn.executemany("""
                INSERT OR IGNORE INTO results
                VALUES (?, ?, ?, ?, ?)
            """, [
                (1, 1, 1, 5, 28.5),
                (2, 1, 2, 2, 29.0)
            ])