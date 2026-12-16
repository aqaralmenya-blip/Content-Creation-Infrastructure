#!/usr/bin/env bash
# يبعت ملف برومبت لـOllama ويحفظ الرد في ملف نصي
# الاستخدام: ./ask_ollama.sh prompt.md output.md
set -euo pipefail

PROMPT_FILE="${1:?اكتب مسار ملف البرومبت}"
OUT_FILE="${2:-output.md}"
MODEL="${MODEL:-qwen2.5:7b}"

if [ ! -f "$PROMPT_FILE" ]; then
  echo "مش لاقي الملف: $PROMPT_FILE"
  exit 1
fi

echo "بشغل النموذج $MODEL ... استنى شوية"
ollama run "$MODEL" < "$PROMPT_FILE" > "$OUT_FILE"
echo "تم. الرد محفوظ في: $OUT_FILE"
