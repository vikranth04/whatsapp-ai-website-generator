import subprocess
import os
import time
import socket

root = r"C:\Users\butti\OneDrive\Desktop\INTERN"
backend_dir = os.path.join(root, "backend")
frontend_dir = os.path.join(root, "frontend")

env = os.environ.copy()
env["PATH"] = r"C:\Program Files\nodejs;" + env.get("PATH", "")

def is_port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        return s.connect_ex(('127.0.0.1', port)) == 0

# Start Backend
if not is_port_open(8000):
    print("Starting Backend...")
    with open(os.path.join(backend_dir, "server.log"), "w") as log:
        subprocess.Popen(
            [os.path.join(backend_dir, "venv", "Scripts", "python.exe"), "-m", "uvicorn", "main:app", "--port", "8000"],
            cwd=backend_dir,
            stdout=log,
            stderr=log,
            creationflags=0x00000008 | 0x00000200
        )
else:
    print("Backend already running on 8000")

# Start Frontend
if not is_port_open(5173):
    print("Starting Frontend...")
    # Use direct path to vite.cmd
    vite_path = os.path.join(frontend_dir, "node_modules", ".bin", "vite.cmd")
    with open(os.path.join(frontend_dir, "frontend.log"), "w") as log:
        subprocess.Popen(
            [vite_path, "--port", "5173", "--force"],
            cwd=frontend_dir,
            env=env,
            stdout=log,
            stderr=log,
            creationflags=0x00000008 | 0x00000200
        )
else:
    print("Frontend already running on 5173")

print("Waiting for services to initialize...")
time.sleep(15)

if is_port_open(8000):
    print("✅ Backend is LIVE on http://127.0.0.1:8000")
else:
    print("❌ Backend failed to start. Check backend/server.log")

if is_port_open(5173):
    print("✅ Frontend is LIVE on http://localhost:5173")
else:
    # Try 5174 just in case it auto-switched
    if is_port_open(5174):
        print("✅ Frontend is LIVE on http://localhost:5174")
    else:
        print("❌ Frontend failed to start. Check frontend/frontend.log")
