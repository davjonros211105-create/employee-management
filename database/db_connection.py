import mysql.connector
from mysql.connector import Error

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_USER
from utils.exceptions import DatabaseConnectionError


class DatabaseConnection:
    _connection = None

    @classmethod
    def get_connection(cls):
        try:
            if cls._connection is None or not cls._connection.is_connected():
                cls._connection = mysql.connector.connect(
                    host=DB_HOST,
                    user=DB_USER,
                    password=DB_PASSWORD,
                    database=DB_NAME,
                )

            return cls._connection

        except Error as error:
            print ("MySQL Error:", error)
            raise

    @classmethod
    def close_connection(cls):
        if cls._connection and cls._connection.is_connected():
            cls._connection.close()
            cls._connection = None