# WhatsApp Notifier

Projeto em Python que busca contatos no Supabase e envia mensagens via Z-API para até 3 números diferentes.

## Setup da tabela no Supabase

```sql
CREATE TABLE public.contatos (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR NOT NULL,
    telefone VARCHAR(13) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

INSERT INTO public.contatos (nome, telefone) VALUES
('Sthe', '5582988637459');
```

## Variáveis de ambiente

Crie um arquivo `.env` na raiz com:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
ZAPI_INSTANCE_ID=your_instance_id
ZAPI_TOKEN=your_zapi_token
```

## Como rodar

É necessário primeiro criar um novo ambiente:

```cmd
py -m venv .venv
py -m pip install -r requirements.txt
```

E depois executar o comando:

```cmd
py main.py
```