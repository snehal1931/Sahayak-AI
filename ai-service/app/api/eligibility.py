from fastapi import APIRouter

from app.schemas.eligibility import (
    EligibilityRequest,
    EligibilityResponse
)

from app.ml.eligibility import check_eligibility


router = APIRouter(
    prefix="/eligibility",
    tags=["Eligibility Engine"]
)


@router.post("/check", response_model=EligibilityResponse)
def check_user_eligibility(request: EligibilityRequest):

    result = check_eligibility(
        request.user,
        request.scheme_rules
    )

    return result
