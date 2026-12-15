# -*- coding: utf-8 -*-
"""
بيحوّل ملف صوت لملف ترجمة عربي (SRT).

التسطيب:
    pip install faster-whisper

التشغيل:
    python whisper-to-srt.py voice.wav

بيطلّع ملف اسمه voice.srt جنب ملف الصوت.

لو الجهاز قوي وفيه كارت شاشة، غيّر device لـ "cuda" و compute_type لـ "float16"
عشان يخلص أسرع بكتير.
"""

import sys
import pathlib

from faster_whisper import WhisperModel

# حجم الموديل: "small" أسرع وأقل دقة، "medium" متوازن، "large-v3" الأدق والأبطأ
MODEL_SIZE = "medium"
DEVICE = "cpu"           # "cuda" لو عندك كارت شاشة
COMPUTE = "int8"         # "float16" مع كارت الشاشة
LANGUAGE = "ar"          # عربي


def srt_time(seconds: float) -> str:
    """بيحوّل الثواني لصيغة الوقت اللي ملف الترجمة بيفهمها."""
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    if len(sys.argv) < 2:
        print("استخدم: python whisper-to-srt.py ملف_الصوت")
        raise SystemExit(1)

    source = sys.argv[1]
    if not pathlib.Path(source).exists():
        print(f"مفيش ملف بالاسم ده: {source}")
        raise SystemExit(1)

    print("بحمّل الموديل... أول مرة بس هياخد وقت")
    model = WhisperModel(MODEL_SIZE, device=DEVICE, compute_type=COMPUTE)

    print("بفرّغ الصوت...")
    segments, info = model.transcribe(
        source,
        language=LANGUAGE,
        beam_size=5,
        vad_filter=True,   # بيتجاهل أجزاء الصمت
    )
    print(f"اللغة المكتشفة: {info.language}")

    output = pathlib.Path(source).with_suffix(".srt")
    count = 0
    with output.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, start=1):
            text = seg.text.strip()
            if not text:
                continue
            f.write(f"{i}\n{srt_time(seg.start)} --> {srt_time(seg.end)}\n{text}\n\n")
            count += 1

    print(f"خلص. {count} سطر في: {output}")
    print("افتح الملف وراجع السطور قبل ما تحرقه على الفيديو.")


if __name__ == "__main__":
    main()
