#!/usr/bin/env bash
# حرق ترجمة على فيديو موجود
# الاستخدام: ./burn_subtitles.sh input.mp4 subs.srt output.mp4
set -euo pipefail

IN="${1:?ملف الفيديو}"
SUBS="${2:?ملف الترجمة}"
OUT="${3:-out.mp4}"

ffmpeg -y -i "$IN" -vf "subtitles='$SUBS':force_style='FontSize=14,Outline=2,Alignment=2'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy "$OUT"
echo "تم: $OUT"
