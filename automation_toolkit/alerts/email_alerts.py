import smtplib
from email.mime.text import MIMEText


def send_email_alert(subject, body, recipient):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = "YOUR_EMAIL"
    msg["To"] = recipient

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("YOUR_EMAIL", "YOUR_APP_PASSWORD")
        server.sendmail("YOUR_EMAIL", recipient, msg.as_string())
