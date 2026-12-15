# -*- coding: utf-8 -*-
"""
بيركّب صور وصوت في فيديو واحد، مشهد ورا مشهد.

التسطيب:
    pip install moviepy

التشغيل:
    python montage.py scenes.json

شكل ملف scenes.json:
[
  {"image": "scene01.png", "voice": "scene01.wav"},
  {"image": "scene02.png", "voice": "scene02.wav"}
]

طول كل مشهد = طول الصوت بتاعه. مفيش حساب بالثانية، الصوت هو الحاكم.

ملاحظة: ده بيعمل الفيديو من غير نص. الترجمة العربية بتتحرق بعد كده بـ FFmpeg
(شوف ffmpeg-recipes.sh)، لأن FFmpeg بيفهم اتجاه الكتابة العربي صح.
"""

import json
import sys
import pathlib

from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

FPS = 30
OUTPUT = "montage.mp4"


def main() -> None:
    if len(sys.argv) < 2:
        print("استخدم: python montage.py scenes.json")
        raise SystemExit(1)

    plan = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))

    clips = []
    for i, scene in enumerate(plan, start=1):
        image = scene["image"]
        voice = scene["voice"]
        if not pathlib.Path(image).exists() or not pathlib.Path(voice).exists():
            print(f"المشهد {i}: ملف ناقص ({image} أو {voice})")
            raise SystemExit(1)

        audio = AudioFileClip(voice)
        clip = (
            ImageClip(image)
            .with_duration(audio.duration)
            .with_audio(audio)
        )
        clips.append(clip)
        print(f"المشهد {i}: {audio.duration:.1f} ثانية")

    final = concatenate_videoclips(clips, method="compose")
    final.write_videofile(OUTPUT, fps=FPS, codec="libx264", audio_codec="aac")
    print(f"خلص: {OUTPUT}")
    print("الخطوة الجاية: احرق الترجمة بـ FFmpeg.")


if __name__ == "__main__":
    main()
