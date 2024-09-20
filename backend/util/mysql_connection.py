import logging
import aiomysql  # Ensure aiomysql is imported
from configs import config

# Get the custom logger
logger = logging.getLogger(__name__)

class MySQLConnection:
    def __init__(self):
        self.pool = None  # Initialize pool to None

    async def init_pool(self):
        """Initializes the connection pool."""
        try:
            self.pool = await aiomysql.create_pool(
                host=config.MYSQL_HOST,
                db=config.MYSQL_DATABASE,  # Change 'database' to 'db'
                user=config.MYSQL_USER,
                password=config.MYSQL_PASSWORD,
                minsize=1,
                maxsize=5
            )
            logger.info("MySQL connection pool initialized.")
        except Exception as e:
            logger.error(f"Error initializing MySQL connection pool: {e}")

    async def execute_query(self, query, params=None):
        """Executes a query on the database and returns the result.

        Parameters:
            query (str): The query to execute.
            params (tuple): The parameters to pass to the query.

        Returns:
            list: The result of the query as a list of dictionaries.
        """
        async with self.pool.acquire() as connection:
            async with connection.cursor(aiomysql.DictCursor) as cursor:
                try:
                    await cursor.execute(query, params)
                    result = await cursor.fetchall()
                    await connection.commit()
                    return result
                except aiomysql.Error as err:
                    logger.error(f"Error executing query: {err}")
                    return None

    async def check_connection(self):
        """Checks if the MySQL connection is established."""
        try:
            async with self.pool.acquire() as connection:
                logger.info("MySQL connection is established.")
        except aiomysql.Error as err:
            logger.warning(f"Error connecting to MySQL: {err}")

# Instantiate the MySQLConnection object
mysql_connection = MySQLConnection()

async def init_db():
    await mysql_connection.init_pool()
