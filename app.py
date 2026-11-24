from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import pandas as pd
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Serve the frontend HTML directly at the root URL
@app.get("/")
async def serve_frontend():
    return FileResponse("index.html")

# 2. Keep your existing API endpoint
@app.get("/api/analyze")
async def analyze_drug(name: str):
    # ... your existing pandas lookup logic using "sahana dataset.csv" ...
    pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
