from src.agents.workflow import WorkflowManager


class AgentsService:
    def __init__(self):
        self.workflow = WorkflowManager()

    async def invoke(self, messages: str):
        try:
            result = await self.workflow.route_and_invoke(messages)
            return result
        except Exception as e:
            return f"Erro ao processar mensagem: {str(e)}"

    async def invoke_stream(self, messages: str):
        try:
            async for chunk in self.workflow.route_and_invoke_stream(messages):
                yield chunk
        except Exception as e:
            yield f"Erro ao processar mensagem: {str(e)}"


agents_service = AgentsService()
