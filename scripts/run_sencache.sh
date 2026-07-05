#!/usr/bin/env bash
set -euo pipefail
cd ~/autodl-tmp/heikesong/Wan2.1
mkdir -p ../submit_logs
START_TIME=$(date +%s)
python sencache.py \
  --ckpt_dir ~/autodl-tmp/Wan2.1-T2V-1.3B \
  --task t2v-1.3B \
  --size 832*480 \
  --output_dir ./output_sencache_steps20 \
  --offload_model True \
  --prompt_file ./test_prompt_competition.json \
  --frame_num 81 \
  --sample_steps 20 \
  --sencache_K 3 \
  --sencache_thresh_main 2 \
  --sencache_thresh_start 0.045 \
  2>&1 | tee ../submit_logs/21_sencache_steps20.log
STATUS=${PIPESTATUS[0]}
END_TIME=$(date +%s)
echo "ELAPSED_SECONDS: $((END_TIME - START_TIME))" | tee -a ../submit_logs/21_sencache_steps20.log
exit $STATUS
