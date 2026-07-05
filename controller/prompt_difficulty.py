from __future__ import annotations

HIGH_RISK_WORDS = {
    "fast", "running", "crowd", "multiple", "camera rotating", "explosion",
    "reflection", "hands", "face", "text", "complex", "detailed", "many"
}
MEDIUM_RISK_WORDS = {
    "walking", "moving", "city", "cinematic", "smooth camera", "background"
}


def estimate_prompt_difficulty(prompt: str) -> str:
    """Rule-based prompt difficulty estimator.

    This is intentionally simple and explainable for a competition demo.
    """
    p = prompt.lower()
    high = sum(1 for w in HIGH_RISK_WORDS if w in p)
    medium = sum(1 for w in MEDIUM_RISK_WORDS if w in p)
    if high >= 2:
        return "high"
    if high == 1 or medium >= 2:
        return "medium"
    return "low"
