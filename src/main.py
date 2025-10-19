#!/usr/bin/env python3

from pathlib import Path

import typer

from src.api import validate_single_file

app = typer.Typer()


@app.command()
def validate():
    print("START")
    file = Path("~/Code/HealthRI-assignment/tests/data/valid_dcat_ap.ttl").expanduser()
    validate_single_file(file, "dcat-ap", "v3.Full1")
    print("END")


if __name__ == "__main__":
    app()
