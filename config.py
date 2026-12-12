import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
DATA_DIR = Path(os.getenv("DATA_DIR", "./data")).resolve()
PROJECTS_DIR = DATA_DIR / "projects"
BUILDS_DIR = DATA_DIR / "builds"
GODOT_BIN = os.getenv("GODOT_BIN", "godot")
AI_PROVIDER = os.getenv("AI_PROVIDER", "demo")
AI_API_KEY = os.getenv("AI_API_KEY", "")
for directory in (PROJECTS_DIR, BUILDS_DIR):
    directory.mkdir(parents=True, exist_ok=True)
