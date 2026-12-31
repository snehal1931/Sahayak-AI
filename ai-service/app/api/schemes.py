
import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.schemas.scheme import (
    Scheme,
    RecommendationRequest,
    RecommendedScheme
)

router = APIRouter(
    prefix="/schemes",
    tags=["Government Schemes"]
)

DATA_FILE = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "schemes"
    / "schemes.json"
)


def load_schemes() -> list[Scheme]:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [Scheme.model_validate(item) for item in data]


@router.get("/", response_model=list[Scheme])
def get_all_schemes():
    return load_schemes()


@router.get("/{scheme_id}", response_model=Scheme)
def get_scheme(scheme_id: str):
    schemes = load_schemes()

    for scheme in schemes:
        if scheme.scheme_id == scheme_id:
            return scheme

    raise HTTPException(
        status_code=404,
        detail="Scheme not found"
    )


@router.post(
    "/recommend",
    response_model=list[RecommendedScheme]
)
def recommend_schemes(request: RecommendationRequest):

    requested_categories = {
        category.strip().lower()
        for category in request.beneficiary_categories
        if category.strip()
    }

    if not requested_categories:
        raise HTTPException(
            status_code=422,
            detail="Provide at least one beneficiary category"
        )

    schemes = load_schemes()
    recommendations = []

    for scheme in schemes:

        if scheme.state.lower() != request.state.strip().lower():
            continue

        scheme_categories = {
            category.strip().lower()
            for category in scheme.beneficiary_categories
        }

        matching_categories = (
            requested_categories & scheme_categories
        )

        if matching_categories:

            score = (
                len(matching_categories)
                / len(requested_categories)
            ) * 100

            recommendations.append({
                "scheme_id": scheme.scheme_id,
                "name": scheme.name,
                "description": scheme.description,
                "official_url": scheme.official_url,
                "matching_categories": sorted(
                    matching_categories
                ),
                "match_score": round(score, 2),
                "verification_status": scheme.verification_status
            })

    recommendations.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return recommendations
