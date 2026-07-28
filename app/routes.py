"""
API routes for the Ticket Classifier.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.classifier import classify_ticket
from app.database import get_db
from app.models import Ticket
from app.priority import get_ticket_metadata
from app.schemas import TicketDBResponse, TicketRequest

router = APIRouter(
    prefix="/api/v1",
    tags=["Ticket Classifier"]
)


@router.post(
    "/classify",
    response_model=TicketDBResponse,
    summary="Classify a customer support email"
)
def classify_email(
    request: TicketRequest,
    db: Session = Depends(get_db)
):
    """
    Classify an incoming customer support email,
    generate ticket metadata,
    store it in the database,
    and return the created ticket.
    """

    classification = classify_ticket(
        email_id=request.email_id,
        title=request.title,
        body=request.body
    )

    metadata = get_ticket_metadata(
        classification["category"]
    )

    ticket = Ticket(
        email_id=request.email_id,
        title=request.title,
        body=request.body,
        category=classification["category"],
        priority=metadata["priority"],
        confidence=classification["confidence"],
        assigned_team=metadata["assigned_team"],
        recommended_action=metadata["recommended_action"],
        status="Open"
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket