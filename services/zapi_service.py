import logging
import requests
from config.settings import ZAPI_INSTANCE_ID, ZAPI_TOKEN

logger = logging.getLogger(__name__)

class ZApiService:
    def __init__(self):
        self.url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
        self.headers = {
            "Content-Type": "application/json"
        }

    def send_message(self, phone: str, text: str) -> bool:
        payload = {
            "phone": phone,
            "message": text
        }
        try:
            logger.info(f"Enviando mensagem para o número: {phone}")
            response = requests.post(self.url, json=payload, headers=self.headers, timeout=10)
            
            if response.status_code in [200, 201]:
                logger.info(f"Mensagem enviada com sucesso para {phone}.")
                return True
                
            logger.warning(f"Falha no envio para {phone}. Status: {response.status_code} - Resposta: {response.text}")
            return False
        except requests.exceptions.RequestException as e:
            logger.error(f"Erro de comunicação com a Z-API ao enviar para {phone}: {str(e)}")
            return False