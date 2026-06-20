import logging
from supabase import create_client, Client
from config.settings import SUPABASE_URL, SUPABASE_KEY

logger = logging.getLogger(__name__)

class SupabaseService:
    def __init__(self):
        if not SUPABASE_URL or not SUPABASE_KEY:
            raise ValueError("Credenciais do Supabase não configuradas.")
        self.client: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

    def fetch_contacts(self, limit: int = 3) -> list:
        try:
            logger.info(f"Buscando até {limit} contatos no Supabase...")
            response = self.client.table("contatos").select("nome, telefone").limit(limit).execute()
            return response.data
        except Exception as e:
            logger.error(f"Erro ao buscar contatos no Supabase: {str(e)}", exc_info=True)
            return []