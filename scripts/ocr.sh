#!/usr/bin/env bash
set -euo pipefail

# Swift Vision OCR for a screenshot (macOS only).
# Usage: ./scripts/ocr.sh <image.png>
# Output: one line per recognized text:  text<TAB>[x,y WxH]  (top-left pixel coords)

if [ "$#" -lt 1 ]; then
  echo "usage: $0 <image.png>" >&2
  exit 1
fi

script_dir="$(cd "$(dirname "$0")" && pwd)"
skill_dir="$(cd "$script_dir/.." && pwd)"
module_cache="${OCR_MODULE_CACHE:-$skill_dir/.cache/modules}"
mkdir -p "$module_cache"

exec swift -module-cache-path "$module_cache" "$script_dir/ocr.swift" "$1"
