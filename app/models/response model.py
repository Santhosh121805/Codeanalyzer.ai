from pydantic import BaseModel

class CodeAnalysisResponse(BaseModel):
    explanation: str
    diagram: str | None = None   # Mermaid / ASCII / Image URL if generated