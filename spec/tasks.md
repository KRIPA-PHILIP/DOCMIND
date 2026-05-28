# DocMind — Tasks & Roadmap

## Completed 
- [x] FastAPI backend with upload, query, documents, health routes
- [x] PDF and TXT text extraction
- [x] 500-word chunking with 50-word overlap
- [x] sentence-transformers embeddings (local, no API key)
- [x] Qdrant in-memory vector store
- [x] LiteLLM integration (swap any LLM via .env)
- [x] SSE streaming responses
- [x] React frontend (single HTML file, no build step)
- [x] Drag-and-drop file upload
- [x] Per-document or all-documents query scope
- [x] Source citations shown under answers
- [x] Groq/llama-3.1-8b-instant as default LLM
- [x] .gitignore to protect API keys
- [x] Fix: UUID as object not string (Qdrant compatibility)
- [x] Fix: Optional[str] for Pydantic v2 compatibility
- [x] Fix: query_points() for qdrant-client v1.7+
- [x] Fix: FileResponse instead of StaticFiles mount (405 bug)

## In Progress 
- [ ] Persistent storage (replace in-memory Qdrant with disk-based)
- [ ] Better error messages shown in UI

## Planned 

### Short Term
- [ ] Persistent vector storage — documents survive server restarts
- [ ] Support for more file types (DOCX, CSV, Markdown)
- [ ] Delete document functionality
- [ ] Better chunking — sentence-aware instead of word-count
- [ ] Show confidence/relevance scores on sources

### Medium Term
- [ ] Multi-file upload at once
- [ ] Conversation history — follow-up questions with context
- [ ] Copy answer button
- [ ] Download answer as PDF or TXT
- [ ] Dark/light mode toggle

### Long Term
- [ ] User authentication
- [ ] Per-user document collections
- [ ] Docker deployment
- [ ] Cloud deployment guide (Railway, Render, etc.)
- [ ] Evaluation framework — measure answer quality

## Known Issues 
- Documents reset on server restart (in-memory Qdrant)
- No file size limit on uploads
- Long documents may hit LLM context window limits
- No loading indicator during model download on first run
