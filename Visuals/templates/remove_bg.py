#!/usr/bin/env python3
# إزالة خلفية كل الصور في مجلد
# الاستخدام: python remove_bg.py images/ images_nobg/
import sys, os
from rembg import remove
from PIL import Image

def main():
    if len(sys.argv) < 3:
        print("الاستخدام: python remove_bg.py <مجلد الإدخال> <مجلد الإخراج>")
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    exts = (".jpg", ".jpeg", ".png", ".webp")
    files = [f for f in os.listdir(src) if f.lower().endswith(exts)]
    if not files:
        print("مفيش صور في المجلد")
        return
    for name in files:
        inp = Image.open(os.path.join(src, name))
        out = remove(inp)
        out_path = os.path.join(dst, os.path.splitext(name)[0] + ".png")
        out.save(out_path)
        print("تم:", out_path)
    print(f"خلصنا {len(files)} صورة")

if __name__ == "__main__":
    main()
