#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHONPATH=. python -m controller.cache_controller
mkdir -p logs
mv controller_trace_demo.json logs/controller_trace_demo.json
