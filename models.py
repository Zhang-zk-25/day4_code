
from sqlalchemy import Column, Integer, String
from .database import Base

class Researcher(Base):
    __tablename__ = "researchers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

    # 方案A：email -> contact（建议允许为空）
    contact = Column(String, index=True, nullable=True)

    # 方案A：institution -> affiliation（建议允许为空）
    affiliation = Column(String, index=True, nullable=True)
