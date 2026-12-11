
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import chromadb
import httpx
import os

app = FastAPI(
    title="Company Document RAG API",
    description="Permission-aware company document question answering system",
    version="1.0.0"
)

CHROMA_HOST = os.getenv("CHROMA_HOST", "chromadb")
CHROMA_PORT = int(os.getenv("CHROMA_PORT", "8000"))

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://ollama:11434"
)


@app.get("/")
def root():
    return {
        "message": "Company RAG API is running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    services = {}

    # Check ChromaDB
    try:
        client = chromadb.HttpClient(
            host=CHROMA_HOST,
            port=CHROMA_PORT
        )
        client.heartbeat()
        services["chromadb"] = "healthy"

    except Exception as exc:
        services["chromadb"] = "unavailable"

    # Check Ollama
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(
                f"{OLLAMA_BASE_URL}/api/tags"
            )
            response.raise_for_status()

        services["ollama"] = "healthy"

    except Exception as exc:
        services["ollama"] = "unavailable"

    all_healthy = all(
        status == "healthy"
        for status in services.values()
    )

    return JSONResponse(
        status_code=200 if all_healthy else 503,
        content={
            "status": "healthy" if all_healthy else "degraded",
            "services": services
        }
    )
