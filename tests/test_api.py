#!/usr/bin/env python3

from pathlib import Path

from src.api import validate_single_file


class TestValidateSingleFile:
    def test_validate_single_file_dcatap_success(self):
        valid_file = Path("tests/data/valid_dcat_ap.ttl")
        domain = "dcat-ap"
        validation_type = "v3.Full1"

        result = validate_single_file(valid_file, domain, validation_type)
        assert result.result == "SUCCESS"
        assert result.name == "SHACL Validation"
        assert result.counters.nr_of_errors == 0

    def test_validate_single_file_dcatap_fail(self):
        valid_file = Path("tests/data/invalid_dcat_ap.ttl")
        domain = "dcat-ap"
        validation_type = "v3.Full1"

        result = validate_single_file(valid_file, domain, validation_type)
        assert result.result == "FAILURE"
        assert result.name == "SHACL Validation"
        assert result.counters.nr_of_errors == 1
        assert (
            result.reports.error[0].description
            == "Value must be an instance of skos:Concept"
        )
