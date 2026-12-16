#!/usr/bin/env bash
# تحويل نص مكتوب إلى صوت بالعربي باستخدام Piper
# الاستخدام: ./tts_piper.sh script.txt voice.wav
# لازم تكون نزلت صوت عربي وحفظت مساره في المتغير PIPER_VOICE
set -euo pipefail

TXT="${1:?اكتب ملف النص}"
OUT="${2:-voice.wav}"
VOICE="${PIPER_VOICE:-ar_JO-kareem-medium.onnx}"

if [ ! -f "$VOICE" ]; then
  echo "مش لاقي ملف الصوت: $VOICE"
  echo "نزّل صوت عربي من صفحة أصوات Piper، وحط المسار في PIPER_VOICE"
  exit 1
fi

cat "$TXT" | piper -m "$VOICE" -f "$OUT"
echo "تم: $OUT"
