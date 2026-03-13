import json
import smtplib
from email.mime.text import MIMEText


def send_email(event, context):

    to_email = event["email"]

    sender = "hospital@gmail.com"
    password = "APP_PASSWORD"

    msg = MIMEText("Your appointment has been confirmed.")

    msg["Subject"] = "Hospital Appointment"
    msg["From"] = sender
    msg["To"] = to_email

    server = smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()

    server.login(sender,password)

    server.sendmail(sender,[to_email],msg.as_string())

    server.quit()

    return {"status":"email sent"}