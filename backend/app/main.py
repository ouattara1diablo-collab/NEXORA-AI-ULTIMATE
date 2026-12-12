import json, uuid
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from .config import PROJECTS_DIR
from .models import ProjectCreate, BuildCreate
from .ai import expand_game_prompt
from .godot_generator import create_godot_game
from .builds import start_android_build, get_job, apk_path_for_job

app = FastAPI(title="NEXORA AI API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"status": "online", "product": "NEXORA AI ULTIMATE"}

@app.get("/api/projects")
def list_projects():
    result = []
    for folder in PROJECTS_DIR.iterdir():
        meta = folder / "project.json"
        if meta.exists():
            result.append(json.loads(meta.read_text(encoding="utf-8")))
    return sorted(result, key=lambda x: x.get("created_at", ""), reverse=True)

@app.post("/api/projects")
def create_project(payload: ProjectCreate):
    project_id = str(uuid.uuid4())[:8]
    project_dir = PROJECTS_DIR / project_id
    try:
        design = expand_game_prompt(payload.prompt, payload.genre, payload.dimension)
        create_godot_game(project_dir, design)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    meta = {"id": project_id, "name": payload.name, "prompt": payload.prompt,
            "genre": payload.genre, "dimension": payload.dimension,
            "status": "starter-generated", "created_at": datetime.now(timezone.utc).isoformat()}
    (project_dir / "project.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return {**meta, "message": "Starter Godot project created. Not yet a complete AI-generated game."}

@app.post("/api/projects/{project_id}/builds")
def build_project(project_id: str, payload: BuildCreate):
    try:
        return start_android_build(project_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@app.get("/api/builds/{job_id}")
def build_status(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Build job not found")
    return job

@app.get("/api/builds/{job_id}/download")
def download_build(job_id: str):
    path = apk_path_for_job(job_id)
    if not path or not path.exists():
        raise HTTPException(status_code=404, detail="APK is not available")
    return FileResponse(path, media_type="application/vnd.android.package-archive", filename=path.name)
