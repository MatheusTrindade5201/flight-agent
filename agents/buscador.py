from dotenv import load_dotenv
load_dotenv()

from agno.agent import Agent
from agno.models.openrouter import OpenRouter

buscador = Agent(
    model=OpenRouter(id="nvidia/nemotron-3-super-120b-a12b:free"),
    name="BuscadorVoos",
    instructions=[
        "Você é um especialista em busca de passagens aéreas.",
        "Analise pedidos de voo e retorne informações estruturadas.",
    ],
    markdown=True,
)

# teste: ver o agent respondendo sem tools
buscador.print_response("Quero voar de GRU para LIS em julho")