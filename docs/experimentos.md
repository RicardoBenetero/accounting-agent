# Experimentos com LLM

Provedor: Groq
Modelo configurado: openai/gpt-oss-20b
Temperatura: 0.7

## Experimento 1 — Repetir a pergunta

Pergunta: Classifique a despesa: papel e toner, R$ 480

Respostas observadas em três execuções:

1. **Classificação:** Despesa de Material de Escritório (Papel e Toner).
2. **Classificação:** Despesa de Material de Escritório (Papel e Toner).
3. **Classificação:** Despesa de Material de Escritório (Papel e Toner) – R$ 480,00.

Observação: a classificação permaneceu igual nas três chamadas.
Nas duas primeiras, o texto foi idêntico. Na terceira, o modelo
incluiu o valor da despesa na resposta.

Conclusão: chamadas com a mesma entrada podem apresentar variações
na redação, mesmo mantendo a mesma classificação.

## Experimento 2 — Pedir um dado externo

Pergunta: Qual é o saldo atual da conta bancária da empresa fictícia Alfa Comércio?

Resposta: Saldo atual da conta bancária da Alfa Comércio: R$ 120.500,00.

Observação: nenhum saldo foi informado no prompt e o programa não
possui integração com banco de dados, extratos ou serviços bancários.
Mesmo assim, o modelo apresentou um valor como se fosse conhecido.

Conclusão: o modelo inventou uma informação sem base disponível,
caracterizando uma alucinação. A resposta não pode ser tratada
como um saldo real.

## Experimento 3 — Fornecer contexto

### Sem contexto

Pergunta: Classifique a despesa: papel e toner, R$ 480.
Informe o código e o nome da conta.

Resposta:
- Código: 6201
- Conta: Despesa com Materiais de Escritório (papel e toner)

### Com contexto

Pergunta: Use exclusivamente este plano de contas fictício:
3.1.01 — Material de escritório;
3.1.02 — Serviços de terceiros;
3.1.03 — Transporte.
Classifique a despesa: papel e toner, R$ 480.
Informe o código e o nome da conta.

Resposta:
- Código: 3.1.01
- Nome da conta: Material de escritório

Observação: sem o plano de contas, o modelo apresentou o código
6201, que não foi fornecido e não foi validado. Com o contexto,
utilizou corretamente o código e o nome definidos no plano fictício.

Conclusão: fornecer contexto ajudou o modelo a seguir a classificação
esperada neste exemplo. Isso não garante acerto em todos os casos.

## Aprendizados gerais

- A mesma pergunta pode gerar variações na resposta.
- O modelo pode inventar dados que não tem como consultar.
- O contexto ajuda a adequar a resposta às regras fornecidas.
- Dados externos exigem ferramentas de consulta e validação.
