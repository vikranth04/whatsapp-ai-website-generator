import sys

packages = [
    "fastapi",
    "uvicorn",
    "pydantic",
    "google.genai",
    "dotenv",
    "pydantic_settings",
    "tenacity",
    "jinja2"
]

print("Verifying installed packages...\n")
all_good = True

for pkg in packages:
    try:
        __import__(pkg)
        print(f"✅ {pkg} is installed successfully.")
    except ImportError:
        print(f"❌ {pkg} is NOT installed.")
        all_good = False

print("\n")
if all_good:
    print("All required packages are installed and ready to use! 🎉")
else:
    print("Some packages are missing. Please run 'pip install -r requirements.txt' again.")
