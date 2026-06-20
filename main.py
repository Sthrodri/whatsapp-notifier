from config.settings import validate_env, logger
from services.supabase_service import SupabaseService
from services.zapi_service import ZApiService

def main() -> None:
    try:
        validate_env()
    except ValueError as e:
        logger.critical(f"Erro de configuração inicial: {str(e)}")
        return

    supabase_service = SupabaseService()
    zapi_service = ZApiService()

    contacts = supabase_service.fetch_contacts(limit=3)

    if not contacts:
        logger.info("Nenhum contato encontrado para processamento.")
        return

    logger.info(f"{len(contacts)} contatos selecionados para envio.")

    template_message = "Olá, <nome_contato> tudo bem com você?"

    for contact in contacts:
        name = contact.get("nome")
        phone = contact.get("telefone")

        if not name or not phone:
            logger.warning(f"Dados incompletos para o contato: {contact}. Pulando.")
            continue

        personalized_message = template_message.replace("<nome_contato>", name)

        success = zapi_service.send_message(phone=phone, text=personalized_message)
        if not success:
            logger.error(f"Não foi possível processar o envio para {name} ({phone}).")

if __name__ == "__main__":
    logger.info("Iniciando a aplicação de envio automatizado...")
    main()
    logger.info("Aplicação finalizada.")