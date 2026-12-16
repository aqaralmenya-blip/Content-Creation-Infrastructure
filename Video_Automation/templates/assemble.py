#!/usr/bin/env python3
# تجميع مشاهد بمنطق MoviePy: صور + صوت + انتقالات
# الاستخدام: python assemble.py images/ voice.wav out.mp4
import sys, os
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

def main():
    if len(sys.argv) < 3:
        print("الاستخدام: python assemble.py <مجلد الصور> <ملف الصوت> [الإخراج]")
        sys.exit(1)
    img_dir, voice = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else "out.mp4"

    exts = (".png", ".jpg", ".jpeg")
    files = sorted(f for f in os.listdir(img_dir) if f.lower().endswith(exts))
    if not files:
        print("مفيش صور")
        return

    audio = AudioFileClip(voice)
    per = max(0.5, audio.duration / len(files))
    clips = [
        ImageClip(os.path.join(img_dir, f)).with_duration(per).resized(height=1920).with_position("center")
        for f in files
    ]
    video = concatenate_videoclips(clips, method="compose").with_audio(audio)
    video.write_videofile(out, fps=30, codec="libx264", audio_codec="aac")
    print("تم:", out)

if __name__ == "__main__":
    main()
