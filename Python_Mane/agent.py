from autogen_agentchat.agents import AssistantAgent


class DummyModelClient:
    """Cliente de modelo temporal para que el ejemplo funcione sin API externa."""

    @property
    def model_info(self):
        return {"model": "dummy"}

    async def create(self, *args, **kwargs):
        return None

    async def create_stream(self, *args, **kwargs):
        if False:
            yield None


traffic_agent = AssistantAgent(
    name="TrafficAgent",
    model_client=DummyModelClient(),
    system_message="""
Eres un experto en tráfico.
Analiza congestiones
y propone soluciones.
""",
)

print("Agente creado")



