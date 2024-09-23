from util.mysql_connection import mysql_connection
from configs.config import *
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

    @staticmethod
    async def create_invitation(email, token, created_by):
        try:
            # Set expiration time (e.g., 1 days from now)
            expires_at = int(time.time()) + INIVITION_EXPRY_TIME_IN_DAY * 24 * 60 * 60
            created_at = int(time.time())

            query = f"""
            INSERT INTO invitations (email, token, expires_at, created_at, created_by)
            VALUES ('{email}', '{token}', {expires_at}, {created_at}, {created_by})
            """
            await mysql_connection.execute_query(query)
            return {
                "email": email,
                "token": token,
                "expires_at": expires_at,
                "created_at": created_at,
                "created_by": created_by
            }
        except Exception as e:
            logging.error(f"Error creating invitation for email: {email}, Error: {str(e)}")
            raise HTTPException(status_code=500, detail="Internal Server Error")
    
    @staticmethod
    async def fetch_verification_token(token):
        query = f"SELECT * FROM invitations WHERE token = '{token}'"  # Use single quotes for string values
        result = await mysql_connection.execute_query(query)  # Make sure this function is async
        if len(result) > 0:
            return result[0]
        else:
            return None

    @staticmethod
    async def set_user_password(email, password):
        try:
            query = f"""UPDATE users set password = '{password}' WHERE email = '{email}' """
            print("query::", query)
            res = await mysql_connection.execute_query(query)
            return res
        except Exception as e:
            logging.error(f"Error creating invitation for email: {email}, Error: {str(e)}")
            raise HTTPException(status_code=500, detail="Internal Server Error")
    

    @staticmethod
    async def create_user(email, uuid):
        try:
            created_at = int(time.time())
            query = f"""INSERT INTO users (uuid, email,created_at) VALUES ('{uuid}', '{email}', {created_at})"""
            res = await mysql_connection.execute_query(query)
            return res
        except Exception as e:
            logging.error(f"Error creating invitation for email: {email}, Error: {str(e)}")
            raise HTTPException(status_code=500, detail="Internal Server Error")