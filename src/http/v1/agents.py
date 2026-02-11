import json

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from src.services.agents_service import AgentsService


class AgentRequest(BaseModel):
    messages: str


router = APIRouter(tags=["agents"])
agents_service = AgentsService()


async def _stream_generator(messages: str):
    async for chunk in agents_service.invoke_stream(messages):
        yield f"data: {json.dumps({'content': chunk})}\n\n"


@router.post("/agents/completions")
async def completions(request: AgentRequest, stream: bool = False):
    if request.messages is None or request.messages == "":
        raise HTTPException(status_code=400, detail="Messages is required")

    if stream:
        return StreamingResponse(
            _stream_generator(request.messages),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"}
        )

    return await agents_service.invoke(request.messages)
