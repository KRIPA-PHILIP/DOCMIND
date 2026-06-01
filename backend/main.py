from __future__ import annotations

import os
import traceback
import asyncio

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse, FileResponse
from pydantic import BaseModel
from typing import Optional

from backend.ingestion.ingest import ingest
from backend.generation.generator import stream_answer
from backend.vectorstore.qdrant_store import list_docs
from backend.history.chat_history import get_history

app = FastAPI(title="DocMind RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")


@app.get("/history/{session_id}")
def history(session_id: str):
    return get_history(session_id)


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        if not file.filename.endswith((".pdf", ".txt")):
            raise HTTPException(
                status_code=400,
                detail="Only PDF and TXT files are supported."
            )

        content = await file.read()
        result = ingest(file.filename, content)

        return JSONResponse(content=result)

    except HTTPException:
        raise

    except Exception as e:
        traceback.print_exc()

        return JSONResponse(
            status_code=500,
            content={"detail": str(e)}
        )


class QueryRequest(BaseModel):
    question: str
    doc_id: Optional[str] = None
    session_id: Optional[str] = "default"


@app.post("/query")
async def query(req: QueryRequest):

    async def event_stream():
        try:
            for token in stream_answer(
                req.question,
                req.doc_id,
                req.session_id
            ):
                yield f"data: {token}\n\n"
                await asyncio.sleep(0)

        except Exception as e:
            traceback.print_exc()
            yield f"data: Error: {str(e)}\n\n"

        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream"
    )


@app.get("/documents")
def documents():
    return list_docs()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model": os.getenv(
            "LITELLM_MODEL",
            "groq/llama-3.1-8b-instant"
        )
    }