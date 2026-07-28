# Import the sqlite3 library to work with SQLite databases
import sqlite3

# Import pandas library to read SQL data into a DataFrame
import pandas as pd

# Name of the SQLite database file
# If this file does not exist, SQLite will automatically create it.
DB_NAME = "prediction_history.db"


# Function to create the prediction history table
def create_table():

    # Connect to the SQLite database
    conn = sqlite3.connect(DB_NAME)

    # Create a cursor object to execute SQL commands
    cursor = conn.cursor()

    # Execute SQL query
    cursor.execute("""
    
        -- Create a table only if it does not already exist
        CREATE TABLE IF NOT EXISTS prediction_history (

            -- Unique ID for each prediction
            -- INTEGER = whole number
            -- PRIMARY KEY = uniquely identifies each record
            -- AUTOINCREMENT = automatically increases ID
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            -- Store Nitrogen value
            nitrogen REAL,

            -- Store Phosphorus value
            phosphorus REAL,

            -- Store Potassium value
            potassium REAL,

            -- Store Rainfall value
            rainfall REAL,

            -- Store encoded soil texture value
            soil_texture REAL,

            -- Store predicted crop name
            predicted_crop TEXT,

            -- Automatically save current date and time
            prediction_time DATETIME DEFAULT (datetime('now','localtime'))
        )
    """)

    # Save all changes permanently into the database
    conn.commit()

    # Close the database connection
    conn.close()


# Function to insert a new prediction into the database
def insert_prediction(N, P, K, rainfall, soil_texture, crop):

    # Connect to the SQLite database
    conn = sqlite3.connect(DB_NAME)

    # Create a cursor object
    cursor = conn.cursor()

    # Execute SQL INSERT statement
    cursor.execute("""
    
        -- Insert a new row into prediction_history table
        INSERT INTO prediction_history

        -- Specify the columns where values will be stored
        (
            nitrogen,
            phosphorus,
            potassium,
            rainfall,
            soil_texture,
            predicted_crop
        )

        -- ? are placeholders for actual values
        VALUES (?, ?, ?, ?, ?, ?)

    """,
    # Pass actual values safely to the placeholders
    (N, P, K, rainfall, soil_texture, crop))

    # Save inserted record permanently
    conn.commit()

    # Close the connection
    conn.close()


# Function to retrieve all prediction history
def load_history():

    # Connect to the SQLite database
    conn = sqlite3.connect(DB_NAME)

    # Read SQL query result directly into a Pandas DataFrame
    df = pd.read_sql(

        """
        -- Select all columns from the table
        SELECT *

        -- Read data from prediction_history table
        FROM prediction_history

        -- Sort records by prediction time
        -- DESC = newest prediction appears first
        ORDER BY prediction_time DESC
        """,

        # Database connection used for executing the query
        conn
    )

    # Close the database connection
    conn.close()

    # Return the DataFrame to the calling function
    return df