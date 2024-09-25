import logging
import aiomysql  # Ensure aiomysql is imported
from configs import config
from util.mysql_schema import CREATE_DB_QUERY, CREATE_USERS_TABLE_QUERY, CREATE_INVITATIONS_TABLE_QUERY, INSERT_ADMIN_QUERY
import time
import uuid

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
    
    async def setup_database_and_tables(self):
        """Checks if the database and tables exist. Creates them if they do not exist."""
        try:
            # First, check if the database exists. If not, create it.
            async with self.pool.acquire() as connection:
                async with connection.cursor() as cursor:
                    # Check if the database exists
                    await cursor.execute(f"SHOW DATABASES LIKE '{config.MYSQL_DATABASE}';")
                    db_exists = await cursor.fetchone()

                    if not db_exists:
                        await cursor.execute(CREATE_DB_QUERY)
                        logger.info(f"Database created: {config.MYSQL_DATABASE}")
                    else:
                        logger.info(f"Database already exists: {config.MYSQL_DATABASE}")

                    # Switch to the new database
                    await cursor.execute(f"USE {config.MYSQL_DATABASE};")

                    # Check and create the `users` table if it doesn't exist
                    await cursor.execute(f"SHOW TABLES LIKE 'users';")
                    if not await cursor.fetchone():
                        await cursor.execute(CREATE_USERS_TABLE_QUERY)
                        logger.info("Table created: users")
                    else:
                        logger.info("Table already exists: users")

                    # Check and create the `invitations` table if it doesn't exist
                    await cursor.execute(f"SHOW TABLES LIKE 'invitations';")
                    if not await cursor.fetchone():
                        await cursor.execute(CREATE_INVITATIONS_TABLE_QUERY)
                        logger.info("Table created: invitations")
                    else:
                        logger.info("Table already exists: invitations")

                    # Insert default admin if it does not exist
                    async with connection.cursor(aiomysql.DictCursor) as cursor:
                        await cursor.execute(f"SELECT COUNT(*) AS count FROM users WHERE email = '{config.ADMIN_EMAIL}';")
                        result = await cursor.fetchone()
                        if result['count'] == 0:
                            # Execute the query with dynamic values
                            await cursor.execute(INSERT_ADMIN_QUERY,
                                (
                                    int(time.time()),
                                    f'{config.ADMIN_EMAIL}',
                                    f'{config.ADMIN_FIRST_NAME}',
                                    f'{config.ADMIN_LAST_NAME}',
                                    f'{config.ADMIN_PASSWORD}',
                                    f'{config.ADMIN_ROLE}',
                                    str(uuid.uuid4())
                                )
                            )
                            logger.info("Inserted default admin user")
                            await connection.commit()
                        else:
                            logger.info("Admin user already exists, no need to insert.")
        except aiomysql.Error as err:
            logger.error(f"Error setting up database or tables: {err}")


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
    await mysql_connection.setup_database_and_tables()
