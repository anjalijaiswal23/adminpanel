from api.handlers.response import send_response
from fastapi import HTTPException
from api.services.login_services import LoginService
from fastapi import status
from configs.logging_config import logger
from configs.jwt_config import JWTConfig
from api.models.user import User
from passlib.context import CryptContext
from util.mailer import mailer
import uuid
import time 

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


async def send_invite_user(body, current_user):
    email = body.email
    logger.info(f"Starting invite process for user.{email}")
    print("current_user::", current_user)

    # Check if the user exists
    user_detail = await User.check_if_user_exist(email)

    if user_detail:
        logger.warning(f"User with this email {email} is exist.")
        return send_response(
            message="User already exist, please sign in.",
            status_code=status.HTTP_400_BAD_REQUEST
        )
    
    hashed_email = pwd_context.hash(email,"bcrypt")

    user_detail = await User.create_invitation(email, hashed_email, current_user['id'])
    subject = "TESTING"
    body = "TESTING"
    # mailer.send_email(email, subject, body)

    logger.info(f"successfully invited the user: {email}")
    return send_response(user_detail, message="User Invited successfully", status_code=status.HTTP_200_OK)


async def verify_user_invitation(token):
    if not token:
         return send_response(
            message="Verification key is invaild",
            status_code=status.HTTP_400_BAD_REQUEST
        )
    invitated_user_details = await User.fetch_verification_token(token)
    print("invitated_user_details::::", invitated_user_details)
    if invitated_user_details is None:
        logger.warning(f"This user is not invited")
        return send_response(
            message="User already exist, please sign in.",
            status_code=status.HTTP_400_BAD_REQUEST
        )
    is_valid = pwd_context.verify(invitated_user_details['email'], token)
    if is_valid == False:
        return send_response(
            message="Incorrect verification key",
            status_code=status.HTTP_400_BAD_REQUEST
        )
    current_time = int(time.time())
    if invitated_user_details['expires_at'] < current_time:
        return send_response(
            message="Verification token is expired.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    generated_uuid = str(uuid.uuid4())
    # Create JWT token
    jwt_token = await JWTConfig.create_jwt_token(generated_uuid)
    logger.info(f"User succesfully verified: {invitated_user_details['email']}")
    res = await User.create_user(invitated_user_details['email'], generated_uuid)
    print("res:::", res)
    response_data = {
        "Token": jwt_token,
        "email": invitated_user_details['email'],
        "is_verified":True
    }

    return send_response(response_data, message="User verified successfully", status_code=status.HTTP_200_OK)

async def set_new_password(body, current_user):
    password = body.password
    print("current_user::", current_user)
    email = current_user['email']

    # Check if the user exists
    user_detail = await User.check_if_user_exist(email)

    if user_detail is None:
        logger.warning(f"User is not exist")
        return send_response(
            message="User not exist",
            status_code=status.HTTP_400_BAD_REQUEST
        )
    
    password_hashed = pwd_context.hash(password, "bcrypt")
    res = await User.set_user_password(email, password_hashed)
    print ("res::::", res)
    
    logger.info(f"successfully invited the user: {email}")
    return send_response(user_detail, message="User Invited successfully", status_code=status.HTTP_200_OK)