from pydantic import BaseModel, Field


class TodoCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class TodoUpdateRequest(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    done: bool | None = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str | None
    done: bool

    model_config = {"from_attributes": True}
