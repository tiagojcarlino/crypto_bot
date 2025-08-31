import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client as TwilioClient
from config import Config

def send_email(subject, message):
    try:
        msg = MIMEMultipart()
        msg['From'] = Config.EMAIL_USER
        msg['To'] = Config.EMAIL_TO
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        server = smtplib.SMTP(Config.SMTP_SERVER, Config.SMTP_PORT)
        server.starttls()
        server.login(Config.EMAIL_USER, Config.EMAIL_PASS)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")

def send_whatsapp(message):
    try:
        client = TwilioClient(Config.TWILIO_SID, Config.TWILIO_TOKEN)
        client.messages.create(
            from_=Config.TWILIO_WHATSAPP,
            to=Config.WHATSAPP_TO,
            body=message
        )
    except Exception as e:
        print(f"Erro ao enviar WhatsApp: {e}")
