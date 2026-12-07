from django.dispatch import receiver
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.core.mail import send_mail
from twilio.rest import Client
import os
from dotenv import load_dotenv
load_dotenv()
@receiver(post_save, sender=User)
def fun(sender, instance, created, **kwargs):
    if created:
        # Welcome Email
        send_mail(
            subject="Welcome to Our Application",
            message="Thank You For Signing up for an account",
            from_email="abhijithps0910@gmail.com",
            recipient_list=[instance.email],
            fail_silently=True
        )
        # Twilio Configuration
        account_sid = os.getenv('account_sid')
        auth_token = os.getenv('auth_token')
        if not account_sid or not auth_token:
            print("Twilio credentials not found!")
            return
        client = Client(account_sid, auth_token)
        message = client.messages.create(
            to="+917510807315",
            from_="+17372508034",
            body="sms_appointment_reminders",
        )
        print(message.sid)


