from dotenv import load_dotenv
import os

# Config Details

# Load environment variables from .env file
load_dotenv()                                                                                                                                                                                                                                    
                             

# MySQL Configuration
MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")


# Twilio Send Grid Configuration
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")


INIVITION_EXPRY_TIME_IN_DAY = 1
JWT_EXPIRATION_TIME_IN_DAY = 2
JWT_SECRET_KEY = "qwertyuiopasdfghjklzxcvbnm"