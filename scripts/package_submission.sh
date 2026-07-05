#!/usr/bin/env bash
set -euo pipefail
ROOT=${1:-~/autodl-tmp/heikesong}
cd "$ROOT"
mkdir -p submission_package/logs
cp -r submit_logs/* submission_package/logs/ 2>/dev/null || true
find Wan2.1 -type f \( -name "*.mp4" -o -name "*.png" \) -exec cp {} submission_package/ \; 2>/dev/null || true
tar -czvf submission_package.tar.gz submission_package
