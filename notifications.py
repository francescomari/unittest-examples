from email.message import EmailMessage
from smtplib import SMTP


class SMTPMailer:
    def __init__(self, host, port=25, timeout=5):
        self.host = host
        self.port = port
        self.timeout = timeout

    def send(self, message):
        with SMTP(self.host, self.port, timeout=self.timeout) as connection:
            connection.send_message(message)


def send_notice(recipient, subject, body, mailer):
    message = EmailMessage()
    message["From"] = "reports@example.test"
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    mailer.send(message)
