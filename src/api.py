#!/usr/bin/env python3

from pathlib import Path

import requests
from urllib3 import response

from src.model import ValidationRequest, ValidationResponse

BASE_URL = "https://www.itb.ec.europa.eu/shacl"
DOMAIN_CONFIG = {
    "dcat-ap": "v3.Full1",
    "healthri": "v2.0.0",
}


def validate_single_file(
    file_path: Path, domain: str, validation_type: str
) -> ValidationResponse:
    """Validate a Turtle file with the specified domain and type."""
    print(f"{file_path}, {domain}, {validation_type}")

    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    file_content = file_path.read_text(encoding="utf-8")

    payload = ValidationRequest(
        content_to_validate=file_content, validation_type=validation_type
    )

    url = f"{BASE_URL}/{domain}/api/validate"
    repsonse = requests.post(
        url,
        json=payload.model_dump(by_alias=True),
        headers={"Accept": "application/json", "Content-Type": "application/json"},
    )
    repsonse.raise_for_status()

    return ValidationResponse.model_validate(repsonse.json())
