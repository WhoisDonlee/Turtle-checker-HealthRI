#!/usr/bin/env python3

from typing import Annotated

import typer

from src.api import validate_single_file
from src.utils import format_validation_result

app = typer.Typer()


@app.command()
def validate(
    file_path: Annotated[
        str, typer.Argument(help="Path to Turtle (.ttl) file to validate")
    ],
    domain: Annotated[
        str, typer.Option(help="Validation domain (e.g., dcat-ap, healthri)")
    ] = "dcat-ap",
    type: Annotated[
        str, typer.Option(help="Validation type for domain (e.g, v3.Full1, v2.0.0)")
    ] = "v3.Full1",
):
    result = validate_single_file(file_path, domain, type)
    output = format_validation_result(result, str(file_path))
    typer.echo(output)


if __name__ == "__main__":
    app()
