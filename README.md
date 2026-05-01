# 🤖 Trello Agent Automação (Google ADK)

Este projeto consiste em um **Agente de IA** desenvolvido com o Google Agent Development Kit (ADK) para automatizar a criação de tarefas no Trello. O agente utiliza o modelo **Gemini 2.5 Flash** para interpretar comandos em linguagem natural, calcular prazos e gerenciar cards através da API oficial do Trello.

## 🚀 Funcionalidades

*   **Processamento de Linguagem Natural:** Cria cards a partir de frases como "Crie um card para amanhã para varrer o chão".
*   **Cálculo Inteligente de Datas:** Instruções customizadas para identificar o "Dia 1" e prazos relativos.
*   **Arquitetura de Agentes:** Utiliza um `root_agent` para orquestração e um `trello_agent` especializado em ferramentas.
*   **Integração via API:** Comunicação direta com o Trello para inserção de cards em listas específicas.

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python 3.12
*   **Framework de IA:** Google ADK (Agent Development Kit)
*   **Modelo de LLM:** Google Gemini 2.5 Flash
*   **Bibliotecas:** `python-dotenv`, `requests`
*   **Infraestrutura:** Ambiente Linux (ThinkPad T430).

## 📋 Pré-requisitos

Antes de rodar o agente, certifique-se de ter as seguintes variáveis no seu arquivo `.env`:
```env
TRELLO_API_KEY=sua_chave_aqui
TRELLO_TOKEN=seu_token_aqui
TRELLO_LIST_ID=id_da_lista_destino