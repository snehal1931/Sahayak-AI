import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.schemas.eligibility import (
    BeneficiaryRequest,
    EligibilityResponse
)

from app.ml.eligibility import check_eligibility


router = APIRouter(
    prefix="/eligibility",
    tags=["Eligibility Engine"]
)

DATA_FILE = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "schemes"
    / "scheme_rules.json"
)


def load_scheme_rules():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@router.post("/check", response_model=EligibilityResponse)
def check_user_eligibility(request: BeneficiaryRequest):

    all_schemes = load_scheme_rules()

    selected_scheme = next(
        (
            scheme for scheme in all_schemes
            if scheme["scheme_id"] == request.scheme_id
        ),
        None
    )

    if selected_scheme is None:
        raise HTTPException(
            status_code=404,
            detail="Scheme rules not found"
        )

    result = check_eligibility(
        request.user,
        selected_scheme["rules"]
    )

    return {
        **result,
        "scheme_id": request.scheme_id,
        "verification_status": selected_scheme["verification_status"]
}
