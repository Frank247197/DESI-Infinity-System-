from pydantic import BaseModel


class AtlasPromptRequest(BaseModel):
    prompt: str
    version: str = "v6.2.0"


class AtlasPromptResponse(BaseModel):
    ai: str = "Atlas"
    version: str = "v6.2.0"
    output: str
