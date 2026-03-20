import subprocess
from pathlib import Path

class DependenciesService:

    def run(self, command: list, cwd: str):
        subprocess.run(command, cwd=cwd, check=True)

    def get_project_path(self, path=None):
        project = Path(path).resolve() if path else Path.cwd()

        if not (project / "pyproject.toml").exists():
            raise Exception(
                "❌ No project found here.\n"
                "Use --path or run inside a project folder."
            )

        return project

    def add_dependencies(self):
        current_dir = self.get_project_path(path = None)
        if current_dir:
            print(current_dir)
            cmd = "uv export --format requirements-txt > requirements.txt"
            subprocess.run(cmd, shell=True, check=True)
            # self.run(
            #     ["uv", "init", "--python", version],
            #     cwd=path,
            # )