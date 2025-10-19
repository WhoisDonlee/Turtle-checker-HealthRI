#!/usr/bin/env python3

from pydantic import BaseModel, Field


class ValidationRequest(BaseModel):
    content_to_validate: str = Field(..., alias="contentToValidate")
    content_syntax: str = Field(default="text/turtle", alias="contentSyntax")
    validation_type: str = Field(..., alias="validationType")
