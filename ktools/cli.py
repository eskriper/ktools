from datetime import datetime

import typer
from rich import print

from ktools.commands.data import app as data_app

app = typer.Typer(help="Personal daily CLI tools.")

app.add_typer(data_app, name="data")


@app.command()
def hello(name: str = "World"):
    """Say hello"""
    print(f"[bold green]Hello {name}![/bold green]")


@app.command()
def today():
    """Show current date/time"""
    now = datetime.now()
    print(f"[cyan]{now}[/cyan]")


if __name__ == "__main__":
    app()
