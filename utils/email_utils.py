import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

def send_magic_link(email: str, link: str, sender_email: str, sender_name: str, smtp_server: str, smtp_port: int, smtp_user: str, smtp_pass: str):
    msg = MIMEMultipart()
    msg['From'] = formataddr((sender_name, sender_email))
    msg['To'] = email
    msg['Subject'] = 'Your Assessment Link'
    body = f"Click the link to access your assessment: {link}"
    msg.attach(MIMEText(body, 'plain'))
    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
        server.login(smtp_user, smtp_pass)
        server.sendmail(sender_email, email, msg.as_string())
