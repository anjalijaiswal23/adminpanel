
import logging
import mysql.connector
from mysql.connector import pooling
from configs import config

# Get the custom logger
logger = logging.getLogger(__name__)

class MySQLConnection:
    def __init__(self):
        """Initializes the MySQLConnection object with a connection pool.

        The pool size is set to 5 and the reset session is set to True.
        The connection pool is created with the config parameters from
        the configs module.
        """
        self.pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            pool_reset_session=True,
            host=config.MYSQL_HOST,
            database=config.MYSQL_DATABASE,
            user=config.MYSQL_USER,
            password=config.MYSQL_PASSWORD
        )

    def execute_query(self, query, params=None):
        """Executes a query on the database and returns the result.

        Parameters:
            query (str): The query to execute.
            params (tuple): The parameters to pass to the query.

        Returns:
            list: The result of the query as a list of dictionaries.
        """
        connection = self.pool.get_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            result = cursor.fetchall()
            connection.commit()
        except mysql.connector.Error as err:
            logger.error(f"Error: {err}")
            result = None
        finally:
            cursor.close()
            connection.close()
        return result

    def check_connection(self):
        """Checks if the MySQL connection is established.

        Tries to get a connection from the connection pool and close it.
        If the connection is established, logs an info message.
        If not, logs a warning message with the error.
        """
        try:
            connection = self.pool.get_connection()
            connection.close()
            logger.info("MySQL connection is established.")
        except mysql.connector.Error as err:
            logger.warning(f"Error connecting to MySQL: {err}")

# Instantiate the MySQLConnection object
mysql_connection = MySQLConnection()
