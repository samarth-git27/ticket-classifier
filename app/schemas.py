from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TicketRequest(BaseModel):
    """
    Schema for incoming ticket classification requests.
    """

    email_id: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Unique email identifier",
        examples=["EM102"]
    )

    title: str = Field(
        ...,
        min_length=5,
        max_length=255,
        description="Email subject"
    )

    body: str = Field(
        ...,
        min_length=10,
        description="Email content"
    )


class TicketResponse(BaseModel):
    """
    Schema returned after successful classification.
    """

    ticket_id: int

    email_id: str

    category: str

    priority: str

    confidence: float

    assigned_team: str

    recommended_action: str

    status: str


class TicketDBResponse(TicketResponse):
    """
    Schema representing a stored ticket.
    """

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)