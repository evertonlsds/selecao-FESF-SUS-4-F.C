# Testes Unitários e de Integração – FESF-SUS (Item 04)

Este repositório contém a entrega do **Item 04** do Barema de Seleção Técnica da FESF-SUS. O objetivo é demonstrar proficiência em Qualidade de Software através da implementação de Testes Unitários e de Integração utilizando o framework **Pytest**.

## 🚀 Tecnologias Utilizadas

- **Python + FastAPI:** Para construção de uma API minimalista de triagem de pacientes.
- **Pytest:** Framework principal de testes.
- **HTTPX (TestClient):** Para simulação de requisições HTTP internas sem precisar subir o servidor real.

## 🧠 Cenários Testados

1.  **Teste Unitário (Caminho Feliz):** Valida a criação correta de um paciente na triagem (Status 201).
2.  **Teste Unitário (Prevenção de Erros):** Valida se o sistema bloqueia inputs incorretos, como um nível de risco inexistente (Status 400).
3.  **Teste de Integração:** Simula um fluxo completo do usuário (End-to-End da API), inserindo um dado via `POST` e em seguida consumindo a rota `GET` para garantir que o estado da aplicação foi alterado corretamente.

## 🛠️ Instruções de Execução (Como rodar os testes)

**1. Instale as dependências necessárias:**
\`\`\`bash
pip install -r requirements.txt
\`\`\`

**2. Execute a suíte de testes do Pytest:**
\`\`\`bash
pytest -v
\`\`\`

_(A flag `-v` (verbose) mostrará detalhadamente cada teste passando no terminal com a cor verde)._
