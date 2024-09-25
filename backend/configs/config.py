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


DOMAIN_WITH_URL = "http://35.233.192.22/set_password"


#Admin User credentials
ADMIN_EMAIL = 'anant.yadav@w3villa.com'
ADMIN_FIRST_NAME = 'Anant'
ADMIN_LAST_NAME = 'Yadav'
ADMIN_PASSWORD = '$2b$12$UG/YAChwcE3g3./ong.VRe1nHN/zgvjc9Fqr3LE0VMRmYPLMYsxv2'
ADMIN_ROLE = 'ADMIN'