import smtplib
from email.mime.text import MIMEText


def send_email(to_email, subject, message):

    sender_email = "anushriget01@gmail.com"
    app_password = "astr ztxl tgmw twxs"

    msg = MIMEText(message)

    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = to_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender_email, app_password)

    server.sendmail(sender_email, to_email, msg.as_string())

    server.quit()