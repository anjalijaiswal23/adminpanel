from configs.logging_config import logger
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from configs.config import *

class Mailer:
    def __init__(self):
        self.from_email = 'anant.yadav@w3villa.com'

    def send_email(self, to_email, subject, body):
        message = Mail(
        from_email= self.from_email,
        to_emails='to@example.com',
        subject='Sending with Twilio SendGrid is Fun',
        html_content='<strong>and easy to do anywhere, even with Python</strong>')
        try:
            sg = SendGridAPIClient(SENDGRID_API_KEY)
            response = sg.send(message)
            print(response.status_code)
            print(response.body)
            print(response.headers)
        except Exception as e:
            print(e.message)




mailer = Mailer()
# Example usage:
# mailer = Mailer('smtp.example.com', 587, 'user@example.com', 'password')
# mailer.send_email('recipient@example.com', 'Test Subject', '<h1>This is a test email</h1>')
