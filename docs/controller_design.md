# BQ-SenCache Controller 设计细节

## Controller 名称

Budget-Quality SenCache Controller，简称 BQ-SenCache Controller。

## 设计目标

SenCache 本身负责判断当前 timestep 是否适合复用；BQ-Controller 负责在实际工程场景中进一步处理：

1. 时间预算：是否需要更积极地 cache。
2. prompt 难度：复杂场景是否需要保守。
3. timestep 区域：early / middle / late 的 cache 强度不同。
4. 连续 cache 风险：连续 reuse 过多时强制 refresh。
5. trace 记录：把每一步决策保存下来，形成可答辩、可复现的证据。

## 最小规则

```text
if region == early and cache_streak >= 1:
    forced_refresh
elif cache_streak >= max_cache_streak:
    forced_refresh
elif prompt_difficulty == high:
    use conservative threshold
elif runtime_speedup < target_speedup:
    slightly relax threshold
else:
    follow SenCache decision
```

## Trace 示例

```json
{
  "step": 18,
  "region": "middle",
  "prompt_difficulty": "medium",
  "sencache_decision": "reuse",
  "controller_decision": "reuse",
  "cache_streak": 2,
  "reason": "middle region allows reuse"
}
```
