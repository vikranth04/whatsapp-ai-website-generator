import subprocess
import os
import time
import sys

# Paths
root = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(root, "backend")
frontend_dir = os.path.join(root, "frontend")
bot_dir = os.path.join(root, "whatsapp-bot")

# Commands
backend_cmd = [os.path.join(backend_dir, "venv", "Scripts", "python.exe"), "-m", "uvicorn", "main:app", "--port", "8000"]
frontend_cmd = ["cmd", "/c", "set PATH=C:\\Program Files\\nodejs;%PATH% && npx vite --port 5173 --force"]
bot_cmd = ["cmd", "/c", "set PATH=C:\\Program Files\\nodejs;%PATH% && node bot.js"]

print("🚀 Starting WhatsApp AI Website Generator...")

# Start Backend
print("-> Launching Backend (Port 8000)...")
subprocess.Popen(backend_cmd, cwd=backend_dir, creationflags=subprocess.CREATE_NEW_CONSOLE)
time.sleep(5)

# Start Frontend
print("-> Launching Frontend Dashboard (Port 5173)...")
subprocess.Popen(frontend_cmd, cwd=frontend_dir, creationflags=subprocess.CREATE_NEW_CONSOLE)
time.sleep(5)

# Start WhatsApp Bot
print("-> Launching WhatsApp Bot...")
subprocess.Popen(bot_cmd, cwd=bot_dir, creationflags=subprocess.CREATE_NEW_CONSOLE)

print("\n✅ ALL SYSTEMS GO!")
print("1. Open Dashboard: http://localhost:5173")
print("2. WhatsApp: Send a message to your bot number.")
print("\n(Note: Keep the new terminal windows open while testing)")
