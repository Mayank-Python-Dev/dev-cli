import os
import subprocess
import textwrap

class FastAPIService:

    def run(self, command: list, cwd: str):
        subprocess.run(command, cwd=cwd, check=True)

    def setup(self, path: str, create_main: bool = True):
        self.run(["uv", "add", "fastapi[standard]", "uvicorn"], cwd=path)

        self.create_main(path)

    def create_main(self, path: str):
        content = """\
                from fastapi import FastAPI

                app = FastAPI()

                @app.get("/")
                def home():
                    return {"message": "Hello from dev-cli 🚀"}
            """
        # Remove unwanted indentation
        content = textwrap.dedent(content)
        file_path = os.path.join(path, "app", "main.py")

        with open(file_path, "w") as f:
            f.write(content)

        req_file = os.path.join(path, "requirements.txt")
        with open(req_file, "w") as f:
            pass

