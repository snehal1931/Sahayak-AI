from pydantic import BaseModel
from typing import Any


class EligibilityRequest(BaseModel):
    user: dict[str, Any]
    scheme_rules: dict[str, dict[str, Any]]


class EligibilityResponse(BaseModel):
    status: str
    reasons: list[str]
    missing_information: list[str]
class BeneficiaryRequest(BaseModel):
    user: dict[str, Any]
