from .config import AI_PROVIDER, AI_API_KEY

def expand_game_prompt(prompt: str, genre: str, dimension: str) -> dict:
    # Replace this adapter with a real AI provider. Keep secrets on the server.
    if AI_PROVIDER != "demo" and not AI_API_KEY:
        raise RuntimeError("AI_API_KEY is required for the selected provider.")
    return {
        "title": "NEXORA Adventure",
        "genre": genre,
        "dimension": dimension,
        "prompt": prompt,
        "player_goal": "Explore the level, avoid hazards and reach the exit.",
        "systems": ["player_controller", "camera", "collectibles", "level_exit"],
        "note": "Demo design brief; connect an AI provider for richer generation."
    }
