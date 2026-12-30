
from pydantic import BaseModel, Field
from typing import Optional


class Scheme(BaseModel):
    scheme_id: str
    name: str
    department: str
    state: str = "Maharashtra"
    description: str

    beneficiary_categories: list[str] = Field(
        default_factory=list
    )

    benefits: Optional[str] = None
    official_url: str

    verification_status: str = "pending"
    last_verified: Optional[str] = None
