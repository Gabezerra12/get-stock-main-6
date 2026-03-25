import os
from twilio.rest import Client


class TwilioService:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.phone = os.getenv("TWILIO_PHONE")

        if not all([self.account_sid, self.auth_token, self.phone]):
            print("[TwilioService] Aviso: credenciais ausentes. Twilio desativado.")
            self.enabled = False
            self.client = None
            return

        self.enabled = True
        self.client = Client(self.account_sid, self.auth_token)
        print("[TwilioService] Cliente Twilio inicializado com sucesso")

    def _normalize_phone(self, phone):
        if phone.startswith("whatsapp:"):
            phone = phone.split(":", 1)[1]
        return phone.strip()

    def send_whatsapp(self, phone: str, message: str):
        if not self.enabled:
            print("[TwilioService] Twilio desabilitado; mensagem não enviada.")
            return None

        # normaliza números
        from_number = self._normalize_phone(self.phone)
        to_number = self._normalize_phone(phone)

        if not from_number.startswith("+") or not to_number.startswith("+"):
            raise ValueError("Números devem estar no formato +5511999999999")

        try:
            mensagem = self.client.messages.create(
                body=message,
                from_=f"whatsapp:{from_number}",
                to=f"whatsapp:{to_number}"
            )
            print(f"[TwilioService] Mensagem enviada com SID: {mensagem.sid}")
            return mensagem.sid

        except Exception as e:
            print(f"[TwilioService] Erro ao enviar WhatsApp: {e}")
            return None
