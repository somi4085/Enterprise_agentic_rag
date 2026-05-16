from fastapi import FastAPI
import uvicorn

# Routers
from backend.websocket.ws import router as ws_router
from backend.api.upload import router as upload_router
from backend.api.query import router as query_router
from backend.agents.agents import router as agent_router


# FastAPI App
app = FastAPI(
    title="Enterprise RAG System",
    version="1.0.0"
)


# Include Routes
app.include_router(upload_router)
app.include_router(query_router)
app.include_router(agent_router)
app.include_router(ws_router)


# Home Route
@app.get("/")
async def home():
    return {
        "message": "Enterprise RAG Running"
    }


# Run Server
if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
