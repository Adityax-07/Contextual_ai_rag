from fastapi import FastAPI
from app.api.routes import datastore, agent, query, evaluation
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(datastore.router)
app.include_router(agent.router)
app.include_router(query.router)
app.include_router(evaluation.router)

@app.get("/")
def health():
    return {"status": "running"}