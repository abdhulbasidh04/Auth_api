from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from dotenv import load_dotenv
load_dotenv()
@receiver(post_save,sender=User)
def send_motification(sender,instance,created,**kwargs):
    if created:
        send_mail(
            subject="User Register Successfully",
            message="Thank You For Signing Up For An Account",
            from_email="abdhulbasidh04@gmail.com",
            recipient_list=[instance.email, ],
            fail_silently=True)
        return instance

    # Download the helper library from https://www.twilio.com/docs/python/install
    import os
    from twilio.rest import Client

    # Find your Account SID and Auth Token at twilio.com/console
    # and set the environment variables. See http://twil.io/secure
    account_sid=os.getenv('account_sid')
    auth_token=os.getenv('auth_token')
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        to="+919495140747",
        from_="+17372212163",
        body="sms_appointment_reminders",
    )

    print(message.sid)