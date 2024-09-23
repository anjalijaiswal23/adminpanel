from api.handlers.response import send_response
from fastapi import HTTPException
from api.services.login_services import LoginService
from fastapi import status
from configs.logging_config import logger
from configs.jwt_config import JWTConfig
from api.models.user import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def login_user(body):
    """
    Handles user login by verifying credentials and generating a JWT token.

    This function checks if the user exists based on the provided email,
    verifies the password, and if successful, generates a JWT token for
    the user. It returns a response indicating the success or failure of 
    the login attempt.

    Parameters:
    - body: A request body containing the user's email and password.

    Returns:
    - A response object indicating the result of the login attempt.
    """
    logger.info("Starting login process for user.")

    email = body.email
    password = body.password

    logger.debug(f"Received login request for email: {email}")

    # Check if the user exists
    user_detail = await User.check_if_user_exist(email)
    
    if user_detail is None:
        logger.warning(f"Login attempt failed: User with email {email} does not exist.")
        return send_response(
            message="User doesn't exist, please sign up.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    logger.info("User found, verifying password.")

    # Verify the password
    if pwd_context.verify(password, user_detail["password"]):
        logger.info(f"Password verified for user: {email}")

        # Create JWT token
        token = await JWTConfig.create_jwt_token(user_detail['uuid'])
        logger.info(f"JWT token created for user ID: {user_detail['uuid']}")

        response_data = {
            "uuid": user_detail['uuid'],
            "email": user_detail['email'],
            "role": user_detail['role'],
            "token": token,
            "created_at": user_detail['created_at']
        }

        logger.info(f"Login successful for user: {email}")
        return send_response(response_data, message="User logged in successfully", status_code=status.HTTP_200_OK)

    logger.info(f"Login attempt failed: Password didn't match for user {email}.")
    return send_response(
        message="Password didn't match, please try again!",
        status_code=status.HTTP_400_BAD_REQUEST
    )
