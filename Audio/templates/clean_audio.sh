#!/usr/bin/env bash
# تنظيف تسجيل صوتي: إزالة ضوضاء + ضبط المستوى لفيديو
# الاستخدام: ./clean_audio.sh input.wav output.wav
set -euo pipefail

IN="${1:?اكتب ملف الإدخال}"
OUT="${2:?اكتب ملف الإخراج}"

# highpass: يشيل الهدير المنخفض
# afftdn: يشيل الضوضاء الثابتة
# loudnorm: يظبط المستوى لمعيار الفيديو
ffmpeg -y -i "$IN" -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 "$OUT"
echo "تم التنظيف: $OUT"
