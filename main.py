from fastapi import FastAPI

app = FastAPI(
    title="Auto Ontology",
    description="Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data.",
    version="0.1.0",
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
        "version": "1.0.0",
        "workdir": os.path.dirname(os.path.abspath(__file__)),
    }
