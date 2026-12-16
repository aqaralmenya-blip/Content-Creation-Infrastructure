#!/usr/bin/env python3
# تحويل الصور لمقاس 1080x1920 بدون تشويه (بيضيف خلفية)
# الاستخدام: python resize_vertical.py images/ images_vertical/ [لون_الخلفية]
import sys, os
from PIL import Image

W, H = 1080, 1920

def main():
    if len(sys.argv) < 3:
        print("الاستخدام: python resize_vertical.py <مجلد الإدخال> <مجلد الإخراج> [لون]")
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    bg_color = sys.argv[3] if len(sys.argv) > 3 else "#0B1B33"
    os.makedirs(dst, exist_ok=True)
    exts = (".jpg", ".jpeg", ".png", ".webp")
    files = [f for f in os.listdir(src) if f.lower().endswith(exts)]
    for name in files:
        im = Image.open(os.path.join(src, name)).convert("RGBA")
        scale = min(W / im.width, H / im.height)
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        canvas = Image.new("RGBA", (W, H), bg_color)
        canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2), im)
        out = os.path.join(dst, os.path.splitext(name)[0] + ".png")
        canvas.convert("RGB").save(out)
        print("تم:", out)
    print(f"خلصنا {len(files)} صورة")

if __name__ == "__main__":
    main()
