from pydantic import BaseModel
from typing import Optional

class GenerateRequest(BaseModel):
    prompt: str
    negative: Optional[str] = ""
    count: int = 1
    steps: int = 25
    guidance: float = 6.5
    seed: Optional[int] = None
    width: int = 1024
    height: int = 1024
    sampler: Optional[str] = None
