from passlib.context import CryptContext
from api.models.user import User
from configs.logging_config import logger
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class LoginService:
    pass
    @staticmethod
    async def authenticate_user(email: str, password: str):
        user = User.fetch_user_details(email)
        logger.info(f"user:::{user}")
        if user and pwd_context.verify(password, user["password"]):
            return dict(user)
        return None

    @staticmethod
    def create_jwt_token(user_id: str):
        to_encode = {"exp": datetime.utcnow() + timedelta(minutes=30), "sub": user_id}
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
