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
FROM_EMAIL =os.getenv("FROM_EMAIL")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
USERNAME = os.getenv("USERNAME")
LABEL = "Tech-Translate"


INIVITION_EXPRY_TIME_IN_DAY = 1
JWT_EXPIRATION_TIME_IN_DAY = 2
JWT_SECRET_KEY = "qwertyuiopasdfghjklzxcvbnm"


DOMAIN_WITH_URL = "https://t9g91z87-5050.inc1.devtunnels.ms/backend/api/v1"
# DOMAIN_WITH_URL = "http://35.233.192.22/backend/api/v1/"