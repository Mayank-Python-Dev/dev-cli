import subprocess, os

class EnvService:

    def run(self, command: list, cwd: str):
        subprocess.run(command, cwd=cwd, check=True)

    def init_project(self, path: str, version: str):
        self.run(
            ["uv", "init", "--python", version],
            cwd=path,
        )

    def create_env(self, path: str, version: str):
        # Create virtual environment with selected Python
        self.run(
            ["uv", "venv"],
            cwd=path
        )

    # def remove_main(self, path:str):
    #     # add login
    #     main_file = os.path.join(path, "main.py")  # uv puts it here by default
    #     if os.path.exists(main_file):
    #         os.remove(main_file)
    #         print(f"Removed default main.py at {main_file}")
    #     else:
    #         print("No main.py to remove.")