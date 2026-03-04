import os
from datetime import datetime
from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel, create_engine

class Location(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    city: str = Field(index=True)
    district: str = Field(index=True)
    properties: List["Property"] = Relationship(back_populates="location")

class Property(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    location_id: int = Field(foreign_key="location.id")
    url: str = Field(unique=True, index=True)
    title: str
    area: float
    rooms: int
    location: Optional[Location] = Relationship(back_populates="properties")
    prices: List["PriceHistory"] = Relationship(back_populates="property")

class PriceHistory(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    property_id: int = Field(foreign_key="property.id")
    price: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
    property: Optional[Property] = Relationship(back_populates="prices")

DATABASE_URL = "sqlite:///database.db"
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    print("Створення локальної бази SQLite...")
    SQLModel.metadata.create_all(engine)
    print("База готова! Файл database.db з'явився у папці.")

if __name__ == "__main__":
    init_db()