"""
This module defines request models for various user-related operations.

We use Pydantic's BaseModel to define and validate the structure of request bodies
for different API endpoints. This ensures that the incoming data is correctly
formatted and contains all necessary fields, providing a clear contract for
API consumers and simplifying data validation within the application.
"""

from pydantic import BaseModel


class LoginRequest(BaseModel):
    email: str
    password: str


class AdminSignupRequest(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str

class InviteUserRequest(BaseModel):
    email: str
    first_name:str
    last_name: str
    role: str

class VerifyInvitedUser(BaseModel):
    token: str

class SetPassword(BaseModel):
    password: str

class ForgetPasswordRequest(BaseModel):
    email: str
    old_password: str
    new_password: str