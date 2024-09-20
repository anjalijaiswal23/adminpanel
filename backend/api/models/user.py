from util.mysql_connection import mysql_connection
import json
import uuid
import time
class User:
    @staticmethod
    async def check_if_user_exist(email):
        query = f"SELECT * FROM users WHERE email = '{email}'"  # Use single quotes for string values
        result = await mysql_connection.execute_query(query)  # Make sure this function is async
        if len(result) > 0:
            return result[0]
        else:
            return None
    
    @staticmethod
    async def fetch_user_details(email):
        query = f"SELECT * FROM users WHERE email = '{email}'"
        result = await mysql_connection.execute_query(query)
        if len(result) > 0:
            return result[0]
        else:
            return None

