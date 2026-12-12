import subprocess, uuid
from .config import GODOT_BIN, BUILDS_DIR, PROJECTS_DIR

JOBS = {}

def start_android_build(project_id: str):
    job_id = str(uuid.uuid4())
    project_dir = PROJECTS_DIR / project_id
    output = BUILDS_DIR / f"{project_id}.apk"
    if not project_dir.exists():
        raise FileNotFoundError("Project not found")
    if not (project_dir / "export_presets.cfg").exists():
        job = {"id": job_id, "project_id": project_id, "status": "blocked",
               "message": "Android export preset missing. Configure Android export in Godot and save export_presets.cfg."}
        JOBS[job_id] = job
        return job
    try:
        result = subprocess.run(
            [GODOT_BIN, "--headless", "--path", str(project_dir),
             "--export-release", "Android", str(output)],
            capture_output=True, text=True, timeout=1800
        )
        if result.returncode == 0 and output.exists():
            job = {"id": job_id, "project_id": project_id, "status": "completed",
                   "message": "APK generated.", "download_url": f"/api/builds/{job_id}/download"}
        else:
            job = {"id": job_id, "project_id": project_id, "status": "failed",
                   "message": (result.stderr or result.stdout or "Godot export failed.")[-2000:]}
    except FileNotFoundError:
        job = {"id": job_id, "project_id": project_id, "status": "blocked",
               "message": f"Godot not found ({GODOT_BIN}). Install Godot and configure GODOT_BIN."}
    except subprocess.TimeoutExpired:
        job = {"id": job_id, "project_id": project_id, "status": "failed", "message": "Build timed out."}
    JOBS[job_id] = job
    return job

def get_job(job_id):
    return JOBS.get(job_id)

def apk_path_for_job(job_id):
    job = get_job(job_id)
    if not job or job.get("status") != "completed":
        return None
    return BUILDS_DIR / f"{job['project_id']}.apk"
