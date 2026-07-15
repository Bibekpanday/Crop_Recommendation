import sqlite3
import pandas as pd

DB_NAME = "prediction_history.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nitrogen REAL,
            phosphorus REAL,
            potassium REAL,
            rainfall REAL,
            soil_texture REAL,
            predicted_crop TEXT,
            prediction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def insert_prediction(N, P, K, rainfall, soil_texture, crop):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO prediction_history
        (
            nitrogen,
            phosphorus,
            potassium,
            rainfall,
            soil_texture,
            predicted_crop
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (N, P, K, rainfall, soil_texture, crop))

    conn.commit()
    conn.close()


def load_history():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql(
        """
        SELECT *
        FROM prediction_history
        ORDER BY prediction_time DESC
        """,
        conn
    )

    conn.close()

    return df