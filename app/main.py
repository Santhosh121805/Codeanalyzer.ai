from fastapi import FastAPI
from app.routes import analyze

app = FastAPI(title="Code Analyzer API (Codellama)", version="1.0")

# Register routes
app.include_router(analyze.router, prefix="/analyze", tags=["Analyzer"])

@app.get("/")
def root():
    return {"message": "Code Analyzer Backend (codellama) Running 🚀"}