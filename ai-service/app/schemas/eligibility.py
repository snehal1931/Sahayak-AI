from pydantic import BaseModel
from typing import Any


class BeneficiaryRequest(BaseModel):
    user: dict[str, Any]
    scheme_id: str


class EligibilityResponse(BaseModel):
    status: str
    reasons: list[str]
    missing_information: list[str]
    scheme_id: str
    verification_status: str
