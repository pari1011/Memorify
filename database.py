import os
import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector
load_dotenv()


def get_connection():
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    register_vector(connection)
    return connection

def execute_query(query, params=None, fetchone=False, fetchall=True):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(query, params)

        if fetchone:
            result = cursor.fetchone()
        elif fetchall:
            result = cursor.fetchall()
        else:
            result = None

        connection.commit()

        cursor.close()

        return result

    finally:
        connection.close()