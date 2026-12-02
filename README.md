# Accounting Agent

Projeto de estudos do curso de agentes de inteligência artificial.

## Preparação

Crie o ambiente virtual:

python3 -m venv .venv
Ative o ambiente:
    source .venv/bin/activate

Instale o projeto:
    python -m pip install -e .

Prepare a configuração local:
    cp .env.example .env

## Estrutura

- src/accounting_agent/llm/: integração com modelos de linguagem.
- src/accounting_agent/agents/: implementação dos agentes.
- src/accounting_agent/tools/: ferramentas utilizadas pelos agentes.
- src/accounting_agent/skills/: habilidades dos agentes.
- src/accounting_agent/config.py: configurações do projeto.
- tests/: testes.
- docs/: documentação e experimentos.

## Licença

MIT. Consulte o arquivo LICENSE.
