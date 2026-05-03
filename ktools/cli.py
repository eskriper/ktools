from datetime import datetime
from pathlib import Path

import typer
from rich import print

app = typer.Typer()


@app.command()
def hello(name: str = "World"):
    """Say hello"""
    print(f"[bold green]Hello {name}![/bold green]")


@app.command()
def today():
    """Show current date/time"""
    now = datetime.now()
    print(f"[cyan]{now}[/cyan]")


@app.command()
def count_lines(file: Path):
    """Count lines in a file"""
    if not file.exists():
        print("[red]File not found[/red]")
    raise typer.Exit(code=1)
    with open(file) as f:
        lines = f.readlines()
        print(f"[yellow]{len(lines)} lines[/yellow]")


@app.command()
def make_note(text: str):
    """Append a note to ~/notes.txt"""
    notes_file = Path.home() / "notes.txt"
    with open(notes_file, "a") as f:
        f.write(text + "\n")
    print("[green]Note saved[/green]")


if __name__ == "__main__":
    app()
