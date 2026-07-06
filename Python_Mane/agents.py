from autogen_agentchat.agents import AssistantAgent
from autogen_core.models import CreateResult, LLMMessage, RequestUsage
from autogen_core.models._model_client import ChatCompletionClient


class DummyModelClient(ChatCompletionClient):
    @property
    def model_info(self):
        return {
            "model": "dummy",
            "vision": False,
            "function_calling": False,
            "json_output": False,
            "family": "unknown",
            "structured_output": False,
        }

    async def create(self, messages, *, tools=None, tool_choice="auto", json_output=None, extra_create_args=None, cancellation_token=None) -> CreateResult:
        return CreateResult(
            finish_reason="stop",
            content="Respuesta de prueba desde el agente dummy.",
            usage=RequestUsage(prompt_tokens=0, completion_tokens=0),
            cached=False,
            logprobs=None,
            thought=None,
        )

    async def create_stream(self, messages, *, tools=None, tool_choice="auto", json_output=None, extra_create_args=None, cancellation_token=None):
        yield CreateResult(
            finish_reason="stop",
            content="Respuesta de prueba desde el agente dummy.",
            usage=RequestUsage(prompt_tokens=0, completion_tokens=0),
            cached=False,
            logprobs=None,
            thought=None,
        )

    async def close(self) -> None:
        return None

    def actual_usage(self) -> RequestUsage:
        return RequestUsage(prompt_tokens=0, completion_tokens=0)

    def total_usage(self) -> RequestUsage:
        return RequestUsage(prompt_tokens=0, completion_tokens=0)

    def count_tokens(self, messages, *, tools=None) -> int:
        return 0

    def remaining_tokens(self, messages, *, tools=None) -> int:
        return 0

    @property
    def capabilities(self):
        return {"vision": False, "function_calling": False, "json_output": False}


analista = AssistantAgent(
    name="Analista",
    model_client=DummyModelClient(),
    system_message="Analiza tráfico urbano",
)

semaforo = AssistantAgent(
    name="Semaforo",
    model_client=DummyModelClient(),
    system_message="Controla luces",
)

print("Agentes creados")
