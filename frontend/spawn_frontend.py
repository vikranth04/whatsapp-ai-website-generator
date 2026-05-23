import subprocess
import os

frontend_dir = r"C:\Users\butti\OneDrive\Desktop\INTERN\frontend"
env = os.environ.copy()
env["PATH"] = r"C:\Program Files\nodejs;" + env.get("PATH", "")

log_file = os.path.join(frontend_dir, "frontend.log")
with open(log_file, "w") as log:
    subprocess.Popen(
        ["cmd", "/c", "npx vite --port 5173 --strictPort"],
        cwd=frontend_dir,
        env=env,
        stdout=log,
        stderr=log,
        creationflags=0x00000008 | 0x00000200
    )
print("Frontend spawned")
