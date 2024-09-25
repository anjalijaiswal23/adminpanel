from api.handlers.response import send_response
from fastapi import HTTPException
from api.services.login_services import LoginService
from fastapi import status
from configs.logging_config import logger
from configs.jwt_config import JWTConfig
from api.models.user import User
from passlib.context import CryptContext
from util.mail_templates import *
from configs.config import DOMAIN_WITH_URL
from util.mailer import mailer
import uuid
import time

from api.handlers.validators import validate_email
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


async def admin_create_account(body):
    """
    Handles the creation of an admin account.

    This function extracts the necessary details from the request body,
    checks if an admin with the provided email already exists, encrypts
    the password, and creates a new admin account if the email is unique.

    Parameters:
    - body: A request body containing the admin's email, password, first name, and last name.

    Returns:
    - A response object indicating the result of the account creation attempt.

    Raises:
    - HTTPException: If an unexpected error occurs during the account creation process.
    """
    logger.info("Starting signup process for Admin.")

    # Extracting details from the body
    email = body.email
    password = body.password
    first_name = body.first_name
    last_name = body.last_name
    is_email_valid = validate_email(email)
    if not is_email_valid:
            return send_response(message="Invalid email address.",status_code=status.HTTP_400_BAD_REQUEST)
    logger.debug(f"Received signup request for email: {email}")

    try:
        # Generate a unique identifier for the admin
        generated_uuid = str(uuid.uuid4())

        # Check if the user already exists
        user_detail = await User.check_if_user_exist(email)

        if user_detail:
            logger.warning(
                f"Signup attempt failed: Admin with this email: {email} already exists.")
            return send_response(
                message=f"Admin with this email: {email} already exists, please sign in.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # Encrypt the password
        pass_encrypt = pwd_context.encrypt(password)
        logger.debug(f"Encrypted Password: {pass_encrypt}")

        # Create the admin account
        user_detail = await User.create_admin_or_user(email, pass_encrypt, first_name, last_name, generated_uuid)

        logger.info(f"Admin successfully created: {email}")
        return send_response({"email": email},  message="Admin created successfully", status_code=status.HTTP_201_CREATED)

    except HTTPException as http_exc:
        logger.error(
            f"Error during admin account creation: {http_exc.status_code}: {http_exc.detail}")
        raise http_exc

    except Exception as e:
        logger.error(
            f"Unexpected error during admin account creation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while creating the admin account."
        )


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

    is_email_valid = validate_email(email)
    if not is_email_valid:
            return send_response(message="Invalid email address.",status_code=status.HTTP_400_BAD_REQUEST)

    # Check if the user exists
    user_detail = await User.check_if_user_exist(email)

    if user_detail is None:
        logger.warning(
            f"Login attempt failed: User with email {email} does not exist.")
        return send_response(
            success = True,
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

    logger.info(
        f"Login attempt failed: Password didn't match for user {email}.")
    return send_response(
        message="Password didn't match, please try again!",
        status_code=status.HTTP_400_BAD_REQUEST
    )


async def send_invite_user(body, current_user):
    """
    Handles the process of inviting a new user.

    This function extracts the necessary details from the request body,
    checks if a user with the provided email already exists, hashes the email,
    creates an invitation, generates a verification URL, and sends an invitation
    email to the user. If the user already exists or an error occurs during the
    process, appropriate responses are returned.

    Parameters:
    - body: A request body containing the user's email, first name, and last name.
    - current_user: The current authenticated user who is sending the invite.

    Returns:
    - A response object indicating the result of the invitation process.

    """
    email = body.email
    first_name = body.first_name
    last_name = body.last_name
    role = body.role
    logger.info(f"Starting invite process for user: {email}")
    print("current_user::", current_user)

    try:
        is_email_valid = validate_email(email)
        if not is_email_valid:
            return send_response(message="Invalid email address.",status_code=status.HTTP_400_BAD_REQUEST)

        # Check if the user exists
        user_detail = await User.check_if_user_exist(email)

        if user_detail:
            logger.warning(f"User with this email {email} already exists.")
            return send_response(
                message="User already exists, please sign in.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # Hash the email
        hashed_email = pwd_context.hash(email, "bcrypt")

        # Create an invitation
        user_detail = await User.create_invitation(email, first_name, last_name, hashed_email, current_user['id'], role)

        # Generate the verification URL
        verify_url = f"{DOMAIN_WITH_URL}?token={hashed_email}"
        print("verify_url:::::", verify_url)
        try:
            email_body = ACCEPT_INVITATION.format(verify_url=verify_url)
            logger.info(":::Email content generated successfully::::")
        except Exception as e:
            logger.info(e)

        # Send the email
        try:
            mailer.send_email_with_smtp(
                email, "Accept Invitation For Tech Translate", email_body)
            logger.info(f"Email sent successfully to {email}")
        except Exception as email_error:
            logger.error(
                f"Failed to send email to {email}: {str(email_error)}")
            return send_response(
                message="Failed to send email invitation.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        logger.info(f"User {email} invited successfully.")
        return send_response(user_detail, message="User Invited successfully", status_code=status.HTTP_200_OK)

    except Exception as e:
        logger.error(
            f"An error occurred during the invitation process for {email}: {str(e)}")
        return send_response(
            message="An error occurred while inviting the user.",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


async def verify_user_invitation(token):
    """
    Verifies a user's invitation token.

    This function checks the validity of the provided token, verifies the 
    associated email, checks for token expiration, and creates a new user 
    account if the token is valid. It returns appropriate responses based 
    on the verification outcome.

    Parameters:
    - token: The invitation token to be verified.

    Returns:
    - A response object indicating the result of the verification process.
    """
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
    logger.info(
        f"User succesfully verified: {invitated_user_details['email']}")
    res = await User.create_user(invitated_user_details['email'], invitated_user_details['first_name'], invitated_user_details['last_name'], generated_uuid, invitated_user_details['role'])
    print("res:::", res)

    response_data = {
        "Token": jwt_token,
        "email": invitated_user_details['email'],
        "is_verified": True
    }

    return send_response(response_data, message="User verified successfully", status_code=status.HTTP_200_OK)


async def set_new_password(body, current_user):
    """
    Sets a new password for the current user.

    This function extracts the new password from the request body, verifies if the user exists,
    hashes the new password, and updates the user's password in the database. It returns an 
    appropriate response based on the outcome of the password update.

    Parameters:
    - body: A request body containing the new password.
    - current_user: The current authenticated user who is setting the new password.

    Returns:
    - A response object indicating the result of the password update process.
    """
    password = body.password
    print("current_user::", current_user)
    email = current_user['email']

    is_email_valid = validate_email(email)
    if not is_email_valid:
        return send_response(message="Invalid email address.",status_code=status.HTTP_400_BAD_REQUEST)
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

    return send_response(user_detail, message="Password changed successfully", status_code=status.HTTP_200_OK)


async def forget_password(body):
    """
    Handles the process of changing a user's password.

    This function validates the provided email, old password, and new password,
    checks if the user exists, verifies the old password, and updates the user's
    password if all validations pass. It returns appropriate responses based on
    the outcome of the password change process.

    Parameters:
    - body: A request body containing the user's email, old password, and new password.

    Returns:
    - A response object indicating the result of the password change process.
    """
    try:
        email = body.email
        old_password = body.old_password
        new_password = body.new_password

        is_email_valid = validate_email(email)
        if not is_email_valid:
            return send_response(message="Invalid email address.",status_code=status.HTTP_400_BAD_REQUEST)
        
        # Check if the user exists
        user_detail = await User.check_if_user_exist(email)

        if user_detail is None:
            logger.warning(f"User does not exist")
            return send_response(
                message="User does not exist",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # Verify the old password
        if not pwd_context.verify(old_password, user_detail['password']):
            return send_response(
                message="Your old password is incorrect.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # Check if the new password is the same as the old password
        if old_password == new_password:
            return send_response(
                message="Your old password and new password should not be the same.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # Hash the new password
        new_password_hashed = pwd_context.hash(new_password, "bcrypt")
        res = await User.set_user_password(email, new_password_hashed)
        logger.info(f"Password changed successfully for user: {email}")

        return send_response(res, message="Password changed successfully", status_code=status.HTTP_200_OK)
    
    except ValidationError as ve:
        logger.error(f"Validation error: {ve}")
        return send_response(
            message="Invalid input data.",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
        )
    
    except Exception as e:
        logger.error(f"An error occurred while changing password for {email}: {str(e)}")
        return send_response(
            message="An error occurred while changing the password.",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
