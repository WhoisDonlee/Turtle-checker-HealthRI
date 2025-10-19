#!/usr/bin/env python3

from pathlib import Path

BASE_URL = "https://www.itb.ec.europa.eu/shacl"
DOMAIN_CONFIG = {
    "dcat-ap": "v3.Full1",
    "healthri": "v2.0.0",
}


def validate_single_file(file: Path, domain: str, validation_type: str):
    print(f"{file}, {domain}, {validation_type}")
    pass
