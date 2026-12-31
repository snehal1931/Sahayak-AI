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
    source_url: Optional[str] = None
    source_type: Optional[str] = None
    academic_year: Optional[str] = None
    reviewed_by: Optional[str] = None

class RecommendationRequest(BaseModel):
    beneficiary_categories: list[str]
    state: str = "Maharashtra"


class RecommendedScheme(BaseModel):
    scheme_id: str
    name: str
    description: str
    official_url: str
    matching_categories: list[str]
    match_score: float
    verification_status: str
