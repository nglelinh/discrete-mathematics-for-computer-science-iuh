#!/bin/bash
# usage: gm.sh <key>  — thu Gemini (tiếp tục từ cache), in kế hoạch; thoát 9 nếu hết quota
cd "$(dirname "$0")/.."
set -a; source ~/.config/gemini/tts.env; set +a
python3 vo/dm_vo.py gemini "$1" > media/vo_cache/gm_$1.log 2>&1
if grep -q QuotaExhausted media/vo_cache/gm_$1.log; then echo "QUOTA HẾT: $(grep -c '^  gm' media/vo_cache/gm_$1.log) đoạn đã có"; exit 9; fi
python3 vo/dm_vo.py plan "$1" | cut -c1-100
