#!/usr/bin/env python3
# يحول صوت أو فيديو إلى نص + ملف ترجمة srt
# الاستخدام: python transcribe.py input.mp3 output
# بينتج: output.txt و output.srt
import sys, os
from faster_whisper import WhisperModel

def main():
    if len(sys.argv) < 2:
        print("الاستخدام: python transcribe.py <ملف الصوت أو الفيديو> [اسم المخرجات]")
        sys.exit(1)
    src = sys.argv[1]
    base = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0]

    # "small" توازن كويس بين السرعة والدقة. لو الجهاز قوي استخدم "medium".
    model = WhisperModel("small", device="auto", compute_type="int8")
    segments, info = model.transcribe(src, vad_filter=True, beam_size=5)
    print(f"اللغة المكتشفة: {info.language} بنسبة {info.language_probability:.0%}")

    def stamp(t):
        h, r = divmod(int(t), 3600)
        m, s = divmod(r, 60)
        ms = int((t - int(t)) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    lines, srt = [], []
    for i, seg in enumerate(segments, 1):
        lines.append(seg.text.strip())
        srt.append(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{seg.text.strip()}\n")

    with open(base + ".txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    with open(base + ".srt", "w", encoding="utf-8") as f:
        f.write("\n".join(srt))
    print("تم:", base + ".txt", "و", base + ".srt")

if __name__ == "__main__":
    main()
