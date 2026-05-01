import os
import requests
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent

load_dotenv()

# 1. Definição da Ferramenta
def create_trello_card(name: str, desc: str, idList: str = None):
    url = "https://api.trello.com/1/cards"
    query = {
        'key': os.getenv("TRELLO_API_KEY"),
        'token': os.getenv("TRELLO_TOKEN"),
        'idList': idList if idList else os.getenv("TRELLO_LIST_ID"),
        'name': name,
        'desc': desc
    }
    response = requests.post(url, params=query)
    return response.json()

# 2. Onde as instruções devem estar:
TRELLO_INSTRUCTIONS = """
Você é um especialista em Trello e organização de estudos. 
Sua função é converter pedidos do usuário em cards de tarefas.
REGRAS DE DATA:
- Hoje é dia 01/05/2026 (Dia 1).
- Se o usuário pedir para 'amanhã', o prazo é 02/05/2026.
- Sempre escreva na descrição: 'Iniciado em: 01/05/2026 (Dia 1)'.
- Seja conciso no título do card.
"""

# 3. Configuração dos Agentes (O root_agent herda a capacidade do trello_agent)
trello_agent = Agent(
    model='gemini-2.5-flash',
    name='trello_card_creator',
    instruction=TRELLO_INSTRUCTIONS, # <--- ELAS VOLTARAM PARA CÁ
    tools=[create_trello_card]
)

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Assistente principal para automação de tarefas.',
    instruction='Ajude o usuário com o Trello. Delegue a criação de cards para o trello_card_creator.',
    sub_agents=[trello_agent],
    tools=[create_trello_card]
)