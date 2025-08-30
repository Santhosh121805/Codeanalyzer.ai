from pydantic import BaseModel
from typing import Literal

class CodeAnalysisRequest(BaseModel):
    code: str
    mode: Literal["workflow", "neural", "text"] = "text"