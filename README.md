# BQ-SenCache Controller for Wan2.1

本仓库用于提交“Wan2.1 + SenCache + Budget-Quality Controller”的可复现实验代码与说明。

## 项目定位

本项目不是重新训练视频生成模型，而是在 Wan2.1-T2V-1.3B 与 SenCache 的基础上，加入一个推理阶段的动态缓存控制器：

- Wan2.1：负责视频扩散生成。
- SenCache：根据 sensitivity 判断当前 timestep 是否适合复用 cache。
- BQ-Controller：根据时间预算、prompt 难度、timestep 区域和连续 cache 次数，动态调节 cache 强度并记录 trace。

## 目录结构

```text
controller/
  cache_controller.py       # BQ-SenCache 控制器最小实现
  prompt_difficulty.py      # prompt 难度规则估计器
  config.yaml               # 控制器配置
scripts/
  run_baseline.sh           # Wan2.1 baseline 命令
  run_sencache.sh           # SenCache 运行命令
  run_controller.sh         # BQ-Controller 运行命令占位
  package_submission.sh     # 打包提交材料
docs/
  method.md                 # 方法说明
  controller_design.md      # Controller 设计细节
  github_steps.md           # GitHub 建仓与上传步骤
  submission_text.md        # 平台标题、简介、说明文档模板
logs/
  placeholder.txt           # 运行后放置实验日志
```

## 环境记录

建议运行：

```bash
python - <<'PY'
import torch, sys
print('python:', sys.version)
print('torch:', torch.__version__)
print('cuda:', torch.version.cuda)
print('cuda available:', torch.cuda.is_available())
if torch.cuda.is_available():
    print('gpu:', torch.cuda.get_device_name(0))
    print('capability:', torch.cuda.get_device_capability(0))
PY
```

## 运行顺序

1. 跑 Wan2.1 baseline，确保至少生成一个 demo 视频。
2. 跑 SenCache，记录加速与生成结果。
3. 跑 BQ-Controller 或至少生成 controller trace，说明控制器如何参与决策。
4. 将日志、demo 视频、README、说明文档、PPT 一起提交。

## 核心贡献

本项目的核心贡献是把 SenCache 的局部缓存策略扩展为一个可解释的推理控制流程：

- Prompt Difficulty：复杂 prompt 更保守。
- Timestep Region：early 少 cache，middle 多 cache，late 适度 cache。
- Cache Streak Guard：连续 reuse 超过阈值则强制 refresh。
- Budget Scheduler：根据目标加速率调节 cache 强度。
- Trace Logger：记录每一步 reuse / refresh / forced refresh，便于答辩和复现。
