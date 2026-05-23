import subprocess
import os

frontend_dir = r"C:\Users\butti\OneDrive\Desktop\INTERN\frontend"
env = os.environ.copy()
env["PATH"] = r"C:\Program Files\nodejs;" + env.get("PATH", "")

res = subprocess.run(["cmd", "/c", "npm -v"], capture_output=True, text=True, env=env)
print(f"STDOUT: {res.stdout}")
print(f"STDERR: {res.stderr}")
