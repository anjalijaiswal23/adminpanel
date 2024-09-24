from pydantic import BaseModel


class LoginRequest(BaseModel):
    email: str
    password: str


class InviteUserRequest(BaseModel):
    email: str
    first_name:str
    last_name: str

class VerifyInvitedUser(BaseModel):
    token: str

class SetPassword(BaseModel):
    password: str