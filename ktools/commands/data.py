from pathlib import Path

import pandas as pd
import typer
from rich import print

app = typer.Typer(help="Data utilities.")


def load_table(file: Path) -> pd.DataFrame:
    if file.suffix.lower() == ".csv":
        return pd.read_csv(file)

    if file.suffix.lower() in [".xls", ".xlsx"]:
        return pd.read_excel(file)

    print(f"[red]Unsupported file format: {file.suffix}[/red]")
    raise typer.Exit(code=1)


def save_table(df: pd.DataFrame, file: Path) -> None:
    if file.suffix.lower() == ".csv":
        df.to_csv(file, index=False)
        return

    if file.suffix.lower() in [".xls", ".xlsx"]:
        df.to_excel(file, index=False)
        return

    print(f"[red]Unsupported output format: {file.suffix}[/red]")
    raise typer.Exit(code=1)


@app.command("vlookup")
def vlookup(
    base_file: Path = typer.Argument(..., help="Base dataset"),
    lookup_file: Path = typer.Argument(..., help="Lookup dataset"),
    base_key: str = typer.Option(..., help="Key column in base file"),
    lookup_key: str = typer.Option(..., help="Key column in lookup file"),
    columns: str = typer.Option(..., help="Comma-separated lookup columns"),
    output: Path | None = typer.Option(None, help="Output file"),
    inplace: bool = typer.Option(False, help="Overwrite base file"),
):
    """VLOOKUP-style left join. Base file is the left table."""

    df_base = load_table(base_file)
    df_lookup = load_table(lookup_file)

    lookup_columns = [col.strip() for col in columns.split(",")]

    missing_lookup_cols = [
        col for col in [lookup_key, *lookup_columns] if col not in df_lookup.columns
    ]

    if base_key not in df_base.columns:
        print(f"[red]Base key not found: {base_key}[/red]")
        raise typer.Exit(code=1)

    if missing_lookup_cols:
        print(f"[red]Missing lookup columns: {missing_lookup_cols}[/red]")
        raise typer.Exit(code=1)

    df_lookup = df_lookup[[lookup_key, *lookup_columns]]

    merged = df_base.merge(
        df_lookup,
        how="left",
        left_on=base_key,
        right_on=lookup_key,
    )

    target_file = base_file if inplace else output or Path("output.csv")

    if inplace:
        print(f"[yellow]Overwriting base file: {base_file}[/yellow]")

    save_table(merged, target_file)
    print(f"[green]Saved to {target_file}[/green]")
