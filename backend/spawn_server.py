import subprocess
import os
import sys

backend_dir = r"C:\Users\butti\OneDrive\Desktop\INTERN\backend"
venv_python = os.path.join(backend_dir, "venv", "Scripts", "python.exe")

log_file = os.path.join(backend_dir, "server.log")
with open(log_file, "w") as log:
    subprocess.Popen(
        [venv_python, "-m", "uvicorn", "main:app", "--port", "8000"],
        cwd=backend_dir,
        stdout=log,
        stderr=log,
        creationflags=0x00000008 | 0x00000200 # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    )
print("Server spawned")
