from pydantic import BaseModel, Field
from typing import Literal

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=70)
    prompt: str = Field(min_length=10, max_length=4000)
    genre: str = "adventure"
    dimension: Literal["2d", "3d"] = "2d"

class BuildCreate(BaseModel):
    platform: Literal["android"] = "android"
