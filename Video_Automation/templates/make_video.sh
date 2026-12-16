#!/usr/bin/env bash
# يبني فيديو طولي من صور + تعليق صوتي + ترجمة
# الاستخدام: ./make_video.sh images/ voice.wav subs.srt out.mp4
set -euo pipefail

IMG_DIR="${1:?مجلد الصور}"
VOICE="${2:?ملف الصوت}"
SUBS="${3:?ملف الترجمة}"
OUT="${4:-out.mp4}"

shopt -s nullglob
IMAGES=("$IMG_DIR"/*.png "$IMG_DIR"/*.jpg "$IMG_DIR"/*.jpeg)
COUNT=${#IMAGES[@]}
if [ "$COUNT" -eq 0 ]; then echo "مفيش صور في $IMG_DIR"; exit 1; fi

DUR=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$VOICE")
PER=$(python3 -c "print(max(0.5, float('$DUR')/$COUNT))")
echo "عدد الصور: $COUNT — مدة الصوت: $DUR ثانية — مدة كل صورة: $PER ثانية"

LIST=$(mktemp)
for img in "${IMAGES[@]}"; do
  echo "file '$img'" >> "$LIST"
  echo "duration $PER" >> "$LIST"
done
echo "file '${IMAGES[$((COUNT-1))]}'" >> "$LIST"

ffmpeg -y -f concat -safe 0 -i "$LIST" -i "$VOICE" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,subtitles='$SUBS':force_style='FontSize=14,Outline=2,Alignment=2'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -shortest "$OUT"
rm -f "$LIST"
echo "تم إنشاء الفيديو: $OUT"
