import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

class TwilioService:

    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.phone = os.getenv("TWILIO_PHONE")

        print("SID:", self.account_sid)
        print("TOKEN:", self.auth_token)

        self.client = Client(self.account_sid, self.auth_token)

    def send_whatsapp(self, phone, message):

        msg = self.client.messages.create(
            body=message,
            from_=f"whatsapp:{self.phone}",
            to=f"whatsapp:{phone}"
        )

        return msg.sid


# TESTE DIRETO
if __name__ == "__main__":

    service = TwilioService()

    sid = service.send_whatsapp(
        "+5511980780102",
        "Teste WhatsApp Flask API"
    )

    print("Mensagem enviada:", sid)





# from twilio.rest import Client
# import os
# from dotenv import load_dotenv

# load_dotenv()

# client = Client(
#     os.getenv("TWILIO_ACCOUNT_SID"),
#     os.getenv("TWILIO_AUTH_TOKEN")
# )

# account = client.api.accounts(os.getenv("TWILIO_ACCOUNT_SID")).fetch()

# print(account.friendly_name)