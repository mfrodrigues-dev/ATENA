
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Date
)

from database.connection import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String, nullable=True)

    completed = Column(Boolean, default=False)

    created_at = Column(DateTime)

    priority = Column(
        String,
        default="Média",
        nullable=False,
        server_default="Média"
    )

    due_date = Column(Date, nullable=True)
