import os
import logging
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("app.log", encoding="utf-8")
    ]
)
logger = logging.getLogger(__name__)

def validate_env():
    required = ["SUPABASE_URL", "SUPABASE_KEY", "ZAPI_INSTANCE_ID", "ZAPI_TOKEN"]
    missing = [var for var in required if not os.getenv(var)]
    if missing:
        raise ValueError(f"Variáveis de ambiente ausentes: {', '.join(missing)}")