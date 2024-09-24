from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email
from configs.logging_config import logger
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
from configs.config import *  # Make sure to replace with your actual config import


class Mailer:
    def __init__(self):
        self.from_email = FROM_EMAIL
        self.smtp_server = SMTP_SERVER
        self.smtp_port = SMTP_PORT
        self.username = USERNAME
        self.password = SENDGRID_API_KEY
        self.label = LABEL
        # pass

    def send_email(self, to_email, subject, body):
        from_email = Email(email=self.from_email, name=self.label)
        message = Mail(
            from_email=from_email,
            to_emails=to_email,
            subject=subject,
            html_content=body
        )
        try:
            sg = SendGridAPIClient(self.password)
            logger.info(f"\n from_email::{self.from_email}")
            logger.info(f"\n to_emails::{to_email}")
            logger.info(f"\n subject::{subject}")
            logger.info(f"\n html_content::{body}")
            response = sg.send(message)
            logger.info(f"Email sent! Status code: {response.status_code}")
            return response
        except Exception as e:
            logger.info(f"Error sending email: {str(e)}")
            raise

    
    def send_email_with_smtp(self, to_email, subject, body):
        msg = MIMEMultipart()
        msg['From'] = self.from_email
        msg['To'] = to_email
        msg['Subject'] = subject

        # Attach the HTML body
        msg.attach(MIMEText(body, 'html'))

        try:
            server = smtplib.SMTP(self.smtp_server,self.smtp_port)
            server.starttls()  # Enable security
            server.login(self.username, self.password)

            # Send the email
            server.send_message(msg)
            print(f"SMTP Email sent to {to_email} with subject '{subject}'")
        except Exception as e:
            print(f"Failed to send email via SMTP: {str(e)}")
            raise
        finally:
            server.quit()  # Close the server connection


mailer = Mailer()

# mailer.send_email('anantkumary9@gmail.com', 'Test Subject', '<strong>This is a test email sent using SMTP</strong>')
# mailer.send_email_with_smtp('anantkumary9@gmail.com', 'Test Subject', '<strong>This is a test email sent using SMTP</strong>')
