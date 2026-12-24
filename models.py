from sqlalchemy import Column, Integer, String, Float
from sqlalchemy import Boolean, DateTime, ForeignKey
from database import Base


class Wesbite(Base):
    __tablename__ = "websites"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    url = Column(String, unique=True, nullable=False)


class Check(Base):
    __tablename__ = "checks"

    id = Column(Integer, primary_key=True)

    website_id = Column(
        Integer,
        ForeignKey("websites.id"),
        nullable=False
    )

    status_code = Column(Integer, nullable=True)
    response_time = Column(Float, nullable=True)
    is_successful = Column(Boolean, nullable=False)
    error = Column(String, nullable=True)
    checked_at = Column(DateTime, nullable=False)
