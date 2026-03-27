
from typing import Optional

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

class Category(Base):
    __tablename__ = "categories"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100))

    news:Mapped[list["New"]]=relationship("New", back_populates="category")

class New(Base):
    __tablename__ = "news"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100))
    summary:Mapped[str]=mapped_column(String(100))
    picture:Mapped[Optional[str]]=mapped_column(nullable=True)
    video:Mapped[Optional[str]]=mapped_column(nullable=True)
    category_id:Mapped[int]=mapped_column(ForeignKey("categories.id"))

    category:Mapped[Category]=relationship("Category", back_populates="news")