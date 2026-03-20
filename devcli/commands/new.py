import typer, os
from enum import Enum

from devcli.services.env_service import EnvService
from devcli.services.project_service import ProjectService
from devcli.services.fastapi_service import FastAPIService

from devcli.services.dependencies_service import DependenciesService
from rich.console import Console

console = Console()

app = typer.Typer(help="Dev-CLI commands")

def resolve_project_path(name: str) -> str:
    current_dir = os.getcwd()

    # if current dir has pyproject.toml → move one level up
    if os.path.exists(os.path.join(current_dir, "pyproject.toml")):
        parent_dir = os.path.dirname(current_dir)
        return os.path.join(parent_dir, name)

    return os.path.join(current_dir, name)


# ✅ Framework Enum (clean + scalable)
class Framework(str, Enum):
    fastapi = "fastapi"


@app.command(help = "Create a new FastAPI project")
def new(
        name: str,
        framework: Framework = typer.Option(
            Framework.fastapi, "--framework", "-f", help="Select framework",
        ),
        python: str = typer.Option(
            "3.11", "--python", "-p", help="Python version"
        ),
        no_main: bool = typer.Option(
            False, "--no-main", help="Skip main.py creation"
        )
    ):

    console.print()
    console.print(f"[green]📁  Creating project:[/green] {name}")
    console.print()

    console.print(f"[cyan]⚙️  Framework:[/cyan] {framework}")
    console.print()

    console.print(f"[yellow]🐍  Python:[/yellow] {python}")
    console.print()

    # initialize services
    project_service = ProjectService()
    env_service = EnvService()
    fastapi_service = FastAPIService()

    # 1. Create project folder
    project_path = resolve_project_path(name)

    print(project_path)
    project_service.create(project_path)

    # 2. Setup environment
    env_service.init_project(project_path, python)
    # if no_main:
    #     env_service.remove_main(project_path)

    env_service.create_env(project_path, python)

    # 3. Framework setup
    if framework == Framework.fastapi:
        fastapi_service.setup(project_path, create_main=not no_main)

    typer.echo("✅ Project created successfully!")


@app.command(help = "Create requirements.txt file!")
def add(
        dependencies: bool = typer.Option(
            False, "--dependencies", help="Create requirements.txt file!"
        )
    ):
    install_dependencies = DependenciesService()
    install_dependencies.add_dependencies()
