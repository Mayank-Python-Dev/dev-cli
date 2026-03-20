from devcli.commands.new import new, add
from rich.console import Console
import typer

console = Console()

app = typer.Typer()

@app.command()
def health():
    console.print("\n[bold green]🚀  dev-cli is working![/bold green]")
    console.print("[cyan]Your Python developer toolkit is ready.[/cyan]\n")


app.command()(new)
app.command()(add)

if __name__ == "__main__":
    app()