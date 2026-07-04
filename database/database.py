import sqlite3
from config.config import DATABASE_PATH


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.cursor = self.conn.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS events(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            actor TEXT,

            repository TEXT,

            event TEXT,

            clean_log TEXT

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            event_id INTEGER,

            prediction TEXT,

            score REAL,

            severity TEXT,

            processing_ms REAL,

            FOREIGN KEY(event_id)
            REFERENCES events(id)

        )
        """)

        self.conn.commit()

    def insert_event(
        self,
        timestamp,
        actor,
        repository,
        event,
        clean_log
    ):

        self.cursor.execute("""

        INSERT INTO events(

        timestamp,
        actor,
        repository,
        event,
        clean_log

        )

        VALUES(?,?,?,?,?)

        """,

        (
            timestamp,
            actor,
            repository,
            event,
            clean_log
        ))

        self.conn.commit()

        return self.cursor.lastrowid

    def insert_prediction(
        self,
        event_id,
        prediction,
        score,
        severity,
        processing_ms
    ):

        self.cursor.execute("""

        INSERT INTO predictions(

        event_id,
        prediction,
        score,
        severity,
        processing_ms

        )

        VALUES(?,?,?,?,?)

        """,

        (
            event_id,
            prediction,
            score,
            severity,
            processing_ms
        ))

        self.conn.commit()