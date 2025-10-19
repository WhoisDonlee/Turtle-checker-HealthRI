#!/usr/bin/env python3

from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class ValidationRequest(BaseModel):
    content_to_validate: str = Field(..., serialization_alias="contentToValidate")
    content_syntax: str = Field(
        default="text/turtle", serialization_alias="contentSyntax"
    )
    validation_type: str = Field(..., serialization_alias="validationType")


class ValidationResponse(BaseModel):
    date: str
    result: Literal["SUCCESS", "FAILURE"]
    overview: dict[str, str]
    counters: dict[str, int]
    reports: dict[str, list[dict[str, str]]]
    name: str
