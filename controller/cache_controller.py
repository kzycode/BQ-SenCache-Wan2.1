from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional
import json

from .prompt_difficulty import estimate_prompt_difficulty


@dataclass
class ControllerConfig:
    max_cache_streak: int = 3
    early_ratio: float = 0.2
    late_ratio: float = 0.2
    target_speedup: float = 1.25
    conservative_threshold_scale: float = 0.8
    aggressive_threshold_scale: float = 1.15


@dataclass
class StepDecision:
    step: int
    total_steps: int
    region: str
    prompt_difficulty: str
    sencache_decision: str
    controller_decision: str
    cache_streak: int
    threshold_scale: float
    reason: str


class BQSenCacheController:
    """Budget-Quality controller for SenCache-style diffusion inference.

    This controller does not replace SenCache. It wraps SenCache decisions with
    global inference-state rules: prompt difficulty, timestep region, cache streak,
    and runtime budget.
    """

    def __init__(self, prompt: str, total_steps: int, config: Optional[ControllerConfig] = None):
        self.prompt = prompt
        self.total_steps = total_steps
        self.config = config or ControllerConfig()
        self.prompt_difficulty = estimate_prompt_difficulty(prompt)
        self.cache_streak = 0
        self.trace = []

    def region(self, step: int) -> str:
        r = step / max(1, self.total_steps - 1)
        if r < self.config.early_ratio:
            return "early"
        if r > 1 - self.config.late_ratio:
            return "late"
        return "middle"

    def threshold_scale(self, region: str) -> float:
        if self.prompt_difficulty == "high":
            return self.config.conservative_threshold_scale
        if region == "middle" and self.prompt_difficulty == "low":
            return self.config.aggressive_threshold_scale
        return 1.0

    def decide(self, step: int, sencache_decision: str = "reuse") -> StepDecision:
        region = self.region(step)
        scale = self.threshold_scale(region)
        decision = sencache_decision
        reason = "follow SenCache decision"

        if region == "early" and self.cache_streak >= 1:
            decision = "forced_refresh"
            reason = "early region does not allow long cache streak"
        elif self.cache_streak >= self.config.max_cache_streak:
            decision = "forced_refresh"
            reason = "cache streak guard triggered"
        elif self.prompt_difficulty == "high" and sencache_decision == "reuse" and region != "middle":
            decision = "refresh"
            reason = "high difficulty prompt uses conservative cache outside middle region"

        if decision in {"reuse"}:
            self.cache_streak += 1
        else:
            self.cache_streak = 0

        item = StepDecision(
            step=step,
            total_steps=self.total_steps,
            region=region,
            prompt_difficulty=self.prompt_difficulty,
            sencache_decision=sencache_decision,
            controller_decision=decision,
            cache_streak=self.cache_streak,
            threshold_scale=scale,
            reason=reason,
        )
        self.trace.append(asdict(item))
        return item

    def save_trace(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.trace, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    prompt = "A cinematic shot of a small robot walking through a futuristic city at sunset, smooth camera movement, high quality."
    c = BQSenCacheController(prompt=prompt, total_steps=20)
    for i in range(20):
        sencache_decision = "reuse" if i % 3 != 0 else "refresh"
        print(c.decide(i, sencache_decision))
    c.save_trace("controller_trace_demo.json")
