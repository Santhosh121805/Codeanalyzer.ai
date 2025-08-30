import aiohttp
import os
from app.models.request_models import CodeAnalysisRequest
from app.models.response_models import CodeAnalysisResponse
from app.utils.formatter import format_response

OLLAMA_API = os.getenv("OLLAMA_API", "http://localhost:11434/api/generate")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "codellama")   # force codellama

async def analyze_with_ollama(request: CodeAnalysisRequest) -> CodeAnalysisResponse:
    prompt = f"""
    You are a code analyzer powered by CodeLlama.
    Code Input:
    {request.code}

    Mode: {request.mode}

    - If mode = "workflow" → Return workflow steps as a Mermaid diagram.
    - If mode = "neural" → Return neural network style explanation of code.
    - If mode = "text" → Return plain text explanation.
    """

    async with aiohttp.ClientSession() as session:
        async with session.post(
            OLLAMA_API,
            json={"model": MODEL_NAME, "prompt": prompt}
        ) as resp:
            data = await resp.json()

    return format_response(request.mode, data.get("response", "No output"))