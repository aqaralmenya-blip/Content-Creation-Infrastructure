# جدول الأدوات

كل الأدوات هنا مجانية ومفتوحة المصدر. الرخص المكتوبة هي رخصة المشروع كما هي معلنة على GitHub، وكلها رخص حرة بتسمح بالاستخدام الشخصي والتجاري.

آخر فحص للجدول: ديسمبر 2026. العدد: 35 أداة.

---

## 1. الأفكار والبحث وكتابة السكربت — مجلد `Scripts`

| الأداة | الرخصة | وظيفتها ببساطة |
|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | تشغيل نماذج ذكاء اصطناعي على جهازك بدون إنترنت وبدون فلوس. ده اللي هيكتب معاك الأفكار والسكربت. |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | نفس الفكرة، محرك أخف بيشتغل على أي جهاز تقريباً. |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | MIT | بيعمل بحث على موضوع ويكتب مسودة مقال منظمة بالمصادر. |
| [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | MIT | بتتكلم معاه عن ملفاتك ومصادرك ويرد عليك منها. مفيد وقت البحث. |
| [huggingface/transformers](https://github.com/huggingface/transformers) | Apache-2.0 | المكتبة الأم اللي معظم أدوات الذكاء الاصطناعي بتعتمد عليها. |
| [gradio-app/gradio](https://github.com/gradio-app/gradio) | Apache-2.0 | تعمل واجهة بسيطة بأزرار لأي سكربت، بدل ما تكتب أوامر. |
| [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | MIT | ترجمة بدون إنترنت. مفيدة لترجمة السكربت أو الترجمة على الفيديو. |

## 2. الصوت — مجلد `Audio`

| الأداة | الرخصة | وظيفتها ببساطة |
|---|---|---|
| [openai/whisper](https://github.com/openai/whisper) | MIT | يحول الكلام المسجل إلى نص مكتوب. ده أساس الترجمة على الفيديو. |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | نفس Whisper بس أسرع وأخف. ده اللي بنستخدمه عملياً. |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | نسخة خفيفة جداً تشتغل على أي جهاز، حتى من غير كارت رسومات. |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | تفريغ بتوقيت دقيق لكل كلمة. بيفرق لما نعمل ترجمة على الفيديو. |
| [chidiwilliams/buzz](https://github.com/chidiwilliams/buzz) | MIT | برنامج جاهز بواجهة، بيفرغ الصوت من غير أي أوامر. |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Apache-2.0 | تشغيل تحويل الكلام وتحويل النص لكلام بدون إنترنت على أي جهاز. |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | تعليق صوتي محلي سريع، وليه أصوات عربية. |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | تعليق صوتي بجودة عالية وحجم صغير (قوي في الإنجليزي). |
| [espeak-ng/espeak-ng](https://github.com/espeak-ng/espeak-ng) | GPL-3.0 | صوت احتياطي بسيط بيدعم العربي، مش جميل بس بيشتغل دايماً. |
| [xiph/rnnoise](https://github.com/xiph/rnnoise) | BSD-3-Clause | بيشيل ضوضاء الخلفية من التسجيل. |
| [spotify/pedalboard](https://github.com/spotify/pedalboard) | GPL-3.0 | تعديل الصوت بالكود: تسوية المستوى، تقوية، فلترة. |
| [audacity/audacity](https://github.com/audacity/audacity) | GPL-2.0 | برنامج تحرير صوت باليد، للي عايز يقطع ويظبط بنفسه. |
| [librosa/librosa](https://github.com/librosa/librosa) | ISC | تحليل الصوت بالكود (مدة، سرعة، مستوى). |

## 3. الصور — مجلد `Visuals`

| الأداة | الرخصة | وظيفتها ببساطة |
|---|---|---|
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | أقوى برنامج مجاني لتوليد الصور بالذكاء الاصطناعي على جهازك. |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Apache-2.0 | توليد وتعديل صور بواجهة أسهل من ComfyUI. |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | مكتبة توليد الصور بالكود، للي عايز يشغل الدفعات. |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | يشيل خلفية الصورة ويخليها شفافة. |
| [nadermx/backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | نفس الفكرة، وبيدعم الفيديو كمان. |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | قص، تغيير مقاس، وكتابة نص على الصور. العمود الفقري لأي تجهيز صور. |
| [opencv/opencv](https://github.com/opencv/opencv) | Apache-2.0 | معالجة صور وفيديو بالكود (قص، تثبيت، تحسين). |
| [upscayl/upscayl](https://github.com/upscayl/upscayl) | AGPL-3.0 | بيكبر الصورة الضعيفة ويحسنها. |

## 4. الفيديو والمونتاج — مجلد `Video_Automation`

| الأداة | الرخصة | وظيفتها ببساطة |
|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2.0 | المحرك الأساسي لكل حاجة في الفيديو والصوت. أهم أداة في المستودع. |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | مونتاج بالكود: تركب مشاهد، نصوص، وصوت في سكربت واحد. |
| [kkroening/ffmpeg-python](https://github.com/kkroening/ffmpeg-python) | Apache-2.0 | يخليك تكتب أوامر FFmpeg المعقدة من داخل بايثون. |
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | MIT | تحرير وضبط توقيت الترجمة باليد. |
| [modelscope/FunClip](https://github.com/modelscope/FunClip) | MIT | يفرغ الفيديو، يعمل الترجمة، ويقص المقاطع تلقائياً. |
| [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) | GPL-3.0 | يترجم الفيديو ويدبلجه بصوت تاني. |
| [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | GPL-2.0 | قص سريع للفيديو من غير إعادة ترميز (بدون فقدان جودة). |

---

## أدوات فحصتها وشيلتها (عشان متضيعش وقتك)

| الأداة | سبب الاستبعاد |
|---|---|
| rhasspy/piper (النسخة القديمة) | المشروع اتنقل، والنسخة الجديدة موجودة في الجدول. |
| facebookresearch/demucs | المشروع متوقف عن التطوير (مؤرشف). |
| Sanster/IOPaint | المشروع متوقف عن التطوير (مؤرشف). |
| coqui-ai/TTS | الشركة قفلت، ومفيش تحديث من 2024. |
| suno-ai/bark | مفيش تحديث من 2024. |
| fishaudio/fish-speech | نموذج الأصوات مرخص للاستخدام غير التجاري فقط. |
| nomic-ai/gpt4all | اتخطى، وOllama بيعمل نفس الشغل أحسن. |

## قبل ما تعتمد على أي أداة

افتح لينك الأداة وشوف آخر تحديث. لو آخر تحديث بقاله أكتر من سنة، اعتبرها غير مضمونة ودور على بديل، أو اسألني وأنا أفحصلك.
