"""Expose the local MLX model under an OpenAI-compatible model alias for n8n."""

from typing import Any

import httpx
from fastapi import FastAPI, Request, Response
from fastapi.responses import StreamingResponse


LOCAL_MODEL = (
    "/Users/vipin/.codex/.chatgpt-projects/"
    "g-p-6a0b40b74b04819180d20dffba9d6e04/"
    "week7-llama-work/models/llama-3.1-8b-instruct-4bit"
)
MODEL_ROUTES = {
    "classifier-llama": "http://127.0.0.1:8006",
    "insight-llama": "http://127.0.0.1:8007",
    # Retained temporarily for compatibility with the baseline workflow.
    "gpt-3.5-turbo": "http://127.0.0.1:8006",
}

app = FastAPI(title="n8n → local Llama adapter")


@app.get("/v1/models")
async def list_models() -> dict[str, Any]:
    return {
        "object": "list",
        "data": [
            {
                "id": model_id,
                "object": "model",
                "created": 0,
                "owned_by": "local-mlx",
            }
            for model_id in ("classifier-llama", "insight-llama")
        ],
    }


@app.post("/v1/chat/completions")
async def chat_completions(request: Request) -> Response:
    payload = await request.json()
    requested_model = payload.get("model", "")
    backend_url = MODEL_ROUTES.get(requested_model)
    if backend_url is None:
        return Response(
            content=f'{{"error":{{"message":"Unknown local model alias: {requested_model}"}}}}',
            status_code=404,
            media_type="application/json",
        )
    payload["model"] = LOCAL_MODEL
    print(
        "n8n request:",
        {
            "requested_model": requested_model,
            "messages": len(payload.get("messages", [])),
            "message_roles": [
                message.get("role") for message in payload.get("messages", [])
            ],
            "message_content": [
                message.get("content") for message in payload.get("messages", [])
            ],
            "tools": len(payload.get("tools", [])),
            "temperature": payload.get("temperature"),
            "max_tokens": payload.get("max_tokens"),
        },
        flush=True,
    )

    client = httpx.AsyncClient(timeout=300)
    backend_request = client.build_request(
        "POST",
        f"{backend_url}/v1/chat/completions",
        json=payload,
        headers={"content-type": "application/json"},
    )
    result = await client.send(backend_request, stream=True)

    if payload.get("stream"):
        async def relay():
            try:
                async for chunk in result.aiter_raw():
                    yield chunk
            finally:
                await result.aclose()
                await client.aclose()

        return StreamingResponse(
            relay(),
            status_code=result.status_code,
            media_type="text/event-stream",
            headers={"cache-control": "no-cache", "x-accel-buffering": "no"},
        )

    content = await result.aread()
    await result.aclose()
    await client.aclose()

    return Response(
        content=content,
        status_code=result.status_code,
        media_type=result.headers.get("content-type", "application/json"),
    )
