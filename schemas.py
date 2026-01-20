# app/schemas.py
from pydantic import BaseModel
from typing import Optional

class ResearcherBase(BaseModel):
    name: str
    contact: Optional[str] = None
    affiliation: Optional[str] = None

class ResearcherCreate(ResearcherBase):
    pass

class ResearcherUpdate(BaseModel):
    # Update 应该全部 optional（这是工程模板）
    name: Optional[str] = None
    contact: Optional[str] = None
    affiliation: Optional[str] = None

class Researcher(ResearcherBase):
    id: int

    class Config:
        from_attributes = True

class ResearcherList(BaseModel):
    items: list[Researcher]
    total: int
    limit: int
    offset: int
