# التجهيز أول مرة

الملف ده بيتنفذ مرة واحدة على الجهاز اللي هتشتغل عليه. لو مشيت خطوة خطوة، مش هتحتاج تفهم أي حاجة في البرمجة.

---

## 1. FFmpeg — أهم برنامج

هو اللي بيقص ويركب الصوت والفيديو. كل حاجة تانية بتعتمد عليه.

**ويندوز:** نزل النسخة الجاهزة من [ffmpeg.org/download.html](https://ffmpeg.org/download.html)، فك الضغط في `C:\ffmpeg`، وبعدين ضيف المسار `C:\ffmpeg\bin` في إعدادات `PATH` (ابحث في ويندوز عن "Environment Variables").

**ماك:** لو عندك Homebrew اكتب في الترمنال: `brew install ffmpeg`

**لينكس:** `sudo apt install ffmpeg`

**التأكد إنه شغال:** افتح الترمنال واكتب `ffmpeg -version`. لو طلع كلام كتير، يبقى تمام.

---

## 2. Python — لغة الأدوات

نزل بايثون 3.10 أو أحدث من [python.org](https://www.python.org/downloads/). في ويندوز، علّم على "Add Python to PATH" وقت التنزيل.

**التأكد:** اكتب في الترمنال `python --version`.

---

## 3. أدوات بايثون الأساسية

افتح الترمنال واكتب الأوامر دي مرة واحدة:

```
pip install faster-whisper moviepy pillow rembg gradio
```

ودي اختيارية لو هتشتغل على الصور بالذكاء الاصطناعي:

```
pip install diffusers transformers
```

---

## 4. Ollama — عشان الأفكار والسكربت

نزل من [ollama.com/download](https://ollama.com/download)، وبعد التنزيل اكتب في الترمنال:

```
ollama pull qwen2.5:7b
```

ده بينزل نموذج بيفهم عربي كويس. لو جهازك ضعيف، استخدم النسخة الأصغر:

```
ollama pull qwen2.5:3b
```

---

## 5. الصوت العربي — Piper

نزل برنامج Piper من صفحة المشروع [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) حسب نظامك.

بعدين نزل الصوت العربي (صوت "كريم")، ملفين لازم يكونوا في نفس المجلد:

- الموديل: [ar_JO-kareem-medium.onnx](https://huggingface.co/rhasspy/piper-voices/resolve/main/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx)
- الإعدادات: [ar_JO-kareem-medium.onnx.json](https://huggingface.co/rhasspy/piper-voices/resolve/main/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx.json)

حط مسار الموديل في متغير اسمه `PIPER_VOICE`، أو حط الملفين في نفس مجلد التشغيل — القالب بيلاقيه لوحده.

---

## 6. توليد الصور — ComfyUI أو InvokeAI

دي محتاجة جهاز بكارت رسومات. نزل واحدة بس:

- **ComfyUI** — [github.com/Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) — أقوى وأكثر تحكم.
- **InvokeAI** — [github.com/invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) — أسهل في الاستخدام.

لو جهازك من غير كارت رسومات، متوقفش هنا. صور المشاهد ممكن تتولد من أي أداة مجانية على الويب، والباقي في المستودع بيكمل شغل عادي.

---

## 7. جرّب إن كل حاجة شغالة

من داخل مجلد `workflows`، نفذ الوصفة `video-from-script.md` على فيديو تجريبي قصير. لو طلع فيديو، يبقى الجهاز جاهز.

---

## لو حصلت مشكلة

اكتب رسالة الخطأ زي ما هي، أو صورها، وابعتلي. أغلب المشاكل بتبقى إما FFmpeg مش متسجل في PATH، أو مسار فيه حروف عربية أو مسافات.
