#!/usr/bin/env python3
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape
from src.model import ValidationResponse


def format_validation_result(result: ValidationResponse, file_path: str) -> None:
    """Display validation result with Rich formatting."""
    console = Console()

    console.print(f"Validation results for: {file_path}")

    if result.result == "SUCCESS":
        console.print(Panel("SUCCES", border_style="green"))
    else:
        console.print(Panel("ERROR", border_style="red"))

        if result.reports.error:
            table = Table(show_header=True, header_style="red")
            table.add_column("#", style="dim", width=4)
            table.add_column("Description")
            table.add_column("Location")
            table.add_column("Test")

            for i, error in enumerate(result.reports.error, 1):
                table.add_row(
                    str(i),
                    escape(error.description),
                    escape(error.location),
                    escape(error.test),
                )

            console.print(table)
