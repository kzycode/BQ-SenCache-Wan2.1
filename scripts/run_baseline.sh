#!/usr/bin/env bash
set -euo pipefail
cd ~/autodl-tmp/heikesong/Wan2.1
mkdir -p ../submit_logs
START_TIME=$(date +%s)
python generate.py \
  --task t2v-1.3B \
  --size 832*480 \
  --ckpt_dir ~/autodl-tmp/Wan2.1-T2V-1.3B \
  --offload_model True \
  --t5_cpu \
  --sample_shift 8 \
  --sample_guide_scale 6 \
  --frame_num 81 \
  --sample_steps 20 \
  --base_seed 42 \
  --prompt "A cinematic shot of a small robot walking through a futuristic city at sunset, smooth camera movement, high quality." \
  2>&1 | tee ../submit_logs/10_wan21_baseline_steps20.log
STATUS=${PIPESTATUS[0]}
END_TIME=$(date +%s)
echo "ELAPSED_SECONDS: $((END_TIME - START_TIME))" | tee -a ../submit_logs/10_wan21_baseline_steps20.log
exit $STATUS
