from google.adk.agents import Agent
from google.adk.tools import AgentTool, google_search

# 1. Agente Especialista
search_agent = Agent(
    model='gemini-2.5-flash',
    name='search_agent',
    description='Agente especializado em realizar buscas na internet.',
    instruction='Você é um pesquisador. Use a ferramenta de busca para encontrar dados atualizados.',
    tools=[google_search]
)

# 2. Agente Principal (O ADK vai procurar por este objeto)
root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Responda às perguntas do usuário. Se precisar de informações em tempo real, use o search_agent.',
    tools=[AgentTool(agent=search_agent)]
)

# REMOVA AS LINHAS ABAIXO:
# runner = Runner(agent=root_agent)