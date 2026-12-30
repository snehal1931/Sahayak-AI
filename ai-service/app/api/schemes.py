
import json
from pathlib import Path

from fastapi import APIRouter, HTTPException
from app.schemas.scheme import Scheme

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
