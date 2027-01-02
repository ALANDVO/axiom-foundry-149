from fastapi import FastAPI

app = FastAPI(
    title="Auto Ontology",
    description="Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data.",
    version="1.2.0",
)


@app.get("/", tags=["root"])
async def read_root():
    return {"message": "Auto Ontology API is running"}


@app.get("/health", tags=["root"])
async def health_check():
    return {"status": "healthy"}

@app.get("/status", tags=["root"])
async def status_check():
    import os
    return {
        "status": "ok",
        "version": "1.2.0",
        "workdir": os.path.dirname(os.path.abspath(__file__)),
    }

@app.get("/api/v1/info", tags=["api"])
async def info_check():
    return {
        "name": "Auto Ontology",
        "version": "1.2.0",
        "description": "Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data.",
    }

@app.get("/mcp", tags=["mcp"])
async def mcp_check():
    return {
        "capability": "agent_harness",
        "version": "1.2.0",
        "status": "connected",
    }
