from pydantic import BaseModel

class RequestBody(BaseModel):
    contents: list