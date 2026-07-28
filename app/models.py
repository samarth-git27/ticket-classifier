from datetime import UTC, datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from app.database import Base


class Ticket(Base):
    """
    SQLAlchemy model representing a classified customer support ticket.
    """

    __tablename__ = "tickets"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Original Email Details
    email_id = Column(String(100), unique=True, nullable=False, index=True)
    title = Column(String(255), nullable=False)
    body = Column(String, nullable=False)

    # AI Classification Results
    category = Column(String(100), nullable=False)
    priority = Column(String(50), nullable=False)
    confidence = Column(Float, nullable=False)

    # Ticket Management
    assigned_team = Column(String(100), nullable=False)
    recommended_action = Column(String, nullable=False)
    status = Column(String(50), nullable=False, default="Open")

    # Metadata
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        nullable=False,
    )