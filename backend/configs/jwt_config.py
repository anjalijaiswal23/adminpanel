import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
from configs.logging_config import logger
from configs.config import *

# SECRET_KEY = "qwertyuiopasdfghjklzxcvbnm"
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

class JWTConfig:
    """
    A class to handle JWT token creation, decoding, and user authentication.
    
    This class provides methods to create and decode JWT tokens, as well as
    retrieve the current user based on a provided token. It uses the FastAPI
    dependency injection system for token retrieval.
    """

    @staticmethod
    def decode_jwt_token(token: str):
        """
        Decodes a JWT token to retrieve the user ID.

        Parameters:
        - token: The JWT token to decode.

        Returns:
        - The user ID (subject) if successful, otherwise None.
        """
        try:
            logger.info(f"Decoding JWT token: {token}")
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHM])
            logger.info(f"Decoded payload: {payload}")
            return payload.get("sub")
        except jwt.ExpiredSignatureError:
            logger.warning("JWT token has expired.")
            return None
        except jwt.PyJWTError as e:
            logger.error(f"Error decoding JWT token: {e}")
            return None

    @staticmethod
    async def get_current_user(token: str = Depends(oauth2_scheme)):
        """
        Retrieves the current user based on the provided JWT token.

        Parameters:
        - token: The JWT token from the request.

        Returns:
        - The user ID if the token is valid.

        Raises:
        - HTTPException: If the token is invalid or expired.
        """
        logger.info(f"Retrieving current user with token: {token}")
        user_id = JWTConfig.decode_jwt_token(token)
        if not user_id:
            logger.error("Invalid token; user could not be retrieved.")
            raise HTTPException(status_code=401, detail="Invalid token")
        logger.info(f"Current user ID retrieved: {user_id}")
        return user_id

    @staticmethod
    async def create_jwt_token(user_id: str):
        """
        Creates a JWT token for the specified user ID.

        Parameters:
        - user_id: The ID of the user for whom to create the token.

        Returns:
        - The generated JWT token.
        """
        logger.info(f"Creating JWT token for user ID: {user_id}")
        try:
            to_encode = {
                "exp": datetime.utcnow() + timedelta(days = JWT_EXPIRATION_TIME_IN_DAY),
                "sub": user_id
            }
            token = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=ALGORITHM)
            logger.info(f"Generated JWT token: {token}")
            return token
        except Exception as e:
            logger.error(f"Error creating JWT token: {e}")
            raise
