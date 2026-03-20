import os

class ProjectService:

    def create(self, name: str):
        os.makedirs(name, exist_ok=True)

        # basic structure
        os.makedirs(f"{name}/app", exist_ok=True)
        os.makedirs(f"{name}/tests", exist_ok=True)

        # create __init__.py
        open(f"{name}/app/__init__.py", "w").close()

        # .gitignore
        with open(f"{name}/.gitignore", "w") as f:
            f.write(".venv/\n__pycache__/\n*.pyc\n.env\n")

        # README
        with open(f"{name}/README.md", "w") as f:
            f.write(f"# {name}\n")