from fastapi import Request, Depends
from fastapi.security import OAuth2PasswordBearer
from starlette.middleware.base import BaseHTTPMiddleware
from configs.logging_config import logger
from util.mysql_connection import mysql_connection
import traceback
from configs.jwt_config import JWTConfig
from api.handlers.response import send_response

# Define the token authentication scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

class JWTMiddleware(BaseHTTPMiddleware):
    """
    Middleware to validate JWT tokens, fetch user information, and attach it to the request state.
    """

    async def dispatch(self, request: Request, call_next):
        """
        Main middleware function that intercepts incoming requests, verifies JWT tokens, 
        fetches user information, and attaches the user data to the request.
        """
        full_path = request.url.path
        logger.info(f"Processing request path: {full_path}")
        # List of paths to bypass JWT validation
        exempt_paths = ["/ping", "/login", "/signup", "/verify_invited_user", "/admin_signup", "/forget_password"]

        print("request.url.path::::::::::::", full_path)

        
        # is_exempt = request.url.path[len("/backend/api/v1"):] in exempt_paths
        # is_exempt = any(full_path.endswith(exempt) for exempt in exempt_paths)
        # print("is_exempt::", is_exempt)

        cleaned_path = full_path.replace("/backend/api/v1", "")
        is_exempt = cleaned_path in exempt_paths
        print("is_exempt::", is_exempt)

        # Check if the current request path is exempt from token validation
        if is_exempt:
            logger.info(f"Bypassing JWT validation for path: {request.url.path}")
            return await call_next(request)

        # Fetch token from the Authorization header
        token = request.headers.get("Authorization")
        logger.info(f"Received token: {token}")

        # Validate token format
        if token is None or not token.startswith("Bearer "):
            logger.error("No token provided or malformed token.")
            return send_response(
                message="Invalid token provided",
                status_code=401
            )

        # Extract the actual token value (strip "Bearer " prefix)
        token = token[7:]
        decoded_uuid = JWTConfig.decode_jwt_token(token)

        # Custom exception structure for invalid tokens
        credentials_exception = {
            "success": False,
            "message": "Invalid token provided",
            "code": "invalid_token",
            "data": {}
        }

        try:
            # Log token verification attempt and fetch user details
            logger.info(f"Verifying token and fetching user information for token: {token}")

            # Ensure that `mysql_connection.execute_query` is awaited
            query = f"SELECT * FROM users WHERE uuid = '{decoded_uuid}'"
            result = await mysql_connection.execute_query(query)
            logger.info(f"Query result: {result}")

            # Check if the user exists in the database
            if result:
                user_data = result[0]
            else:
                user_data = None

            # If user data is not found, raise an exception
            if not user_data:
                logger.error("Error while validating token: User not found.")
                return send_response(
                    message="User not found",
                    status_code=401
                )

            # Log success and attach user data to the request
            logger.info(f"User found: {user_data}")
            request.state.user = user_data

        except Exception as e:
            # Log any errors encountered during the token validation process
            logger.error(f"Error while validating token: {str(e)}")
            logger.error("Stack trace: %s", "".join(traceback.format_exception_only(type(e), e)).strip())

            # Return the response using the common error response format
            return send_response(
                message="Invalid token provided",
                status_code=401
            )

        # Proceed to the next middleware or route handler
        return await call_next(request)

# Function to retrieve the current user from the request's state
async def get_current_user(request: Request):
    """
    Function to extract and return the current authenticated user from the request's state.
    """
    try:
        user = request.state.user
        if not user:
            return send_response(
                message="User not authenticated",
                status_code=401
            )
        return user
    except AttributeError:
        return send_response(
            message="User not authenticated",
            status_code=401
        )
