# AI Customer Support Agent

API de atendimento inteligente construída com FastAPI, arquitetura modular e integração com OpenAI. O projeto foi organizado para estar pronto para evoluir para fluxos mais robustos de atendimento.

## O que o projeto faz

- Expõe um endpoint `POST /chat`
- Mantém memória de conversa por `session_id`
- Usa o modelo `gpt-4o-mini` para gerar respostas
- Simula uso de ferramentas internas para pedido e cliente
- Retorna respostas estruturadas em JSON

## Estrutura

```text
ai-agent/
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── llm.py
│   ├── main.py
│   ├── memory.py
│   ├── prompts.py
│   ├── schemas.py
│   └── tools.py
├── .env.example
├── README.md
└── requirements.txt
```

## Arquitetura resumida

- `app/main.py`: inicializa a API, configura logging e expõe os endpoints
- `app/agent.py`: coordena memória, contexto, tools e chamada ao LLM
- `app/llm.py`: concentra a integração com OpenAI
- `app/memory.py`: mantém histórico em memória por sessão
- `app/tools.py`: simula consultas a serviços externos
- `app/prompts.py`: guarda o prompt de sistema
- `app/schemas.py`: define contratos de entrada e saída com Pydantic
- `app/config.py`: centraliza configuração e variáveis de ambiente

## Requisitos

- Python 3.11+
- Chave válida da OpenAI

## Como rodar

1. Crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure o ambiente:

```bash
cp .env.example .env
```

Depois preencha `OPENAI_API_KEY` no arquivo `.env`.

4. Inicie a aplicação:

```bash
uvicorn app.main:app --reload
```

## Exemplo de request

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"session_id": "123", "message": "Qual o status do meu pedido 98765?"}'
```

## Exemplo de resposta

```json
{
  "response": "Seu pedido 98765 esta em transporte e a previsao de entrega e 2026-04-25.",
  "session_id": "123"
}
```

## Observacoes

- A memória é mantida em processo, em um dicionário global.
- O histórico é limitado às últimas 10 interações por sessão.
- As tools são simuladas e servem como base para integrações futuras.
- O projeto já possui logging básico e tratamento simples de erros.

## Escalabilidade

Pontos naturais de evolução:

- persistir memória em Redis ou banco relacional
- adicionar roteamento real de ferramentas com function calling
- incluir autenticação
- adicionar testes automatizados e observabilidade
