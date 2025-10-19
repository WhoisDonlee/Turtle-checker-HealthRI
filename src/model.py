#!/usr/bin/env python3

from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class ValidationRequest(BaseModel):
    content_to_validate: str = Field(..., serialization_alias="contentToValidate")
    content_syntax: str = Field(
        default="text/turtle", serialization_alias="contentSyntax"
    )
    validation_type: str = Field(..., serialization_alias="validationType")


class ValidationCounters(BaseModel):
    nr_of_assertions: int = Field(validation_alias="nrOfAssertions")
    nr_of_errors: int = Field(validation_alias="nrOfErrors")
    nr_of_warnings: int = Field(validation_alias="nrOfWarnings")


class ValidationError(BaseModel):
    description: str
    location: str
    test: str


class ValidationReports(BaseModel):
    error: list[ValidationError] = Field(default_factory=list)


class ValidationResponse(BaseModel):
    date: str
    result: Literal["SUCCESS", "FAILURE"]
    overview: dict[str, str]
    counters: ValidationCounters
    reports: ValidationReports
    name: str
