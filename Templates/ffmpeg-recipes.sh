#!/usr/bin/env bash
# أوامر المونتاج الجاهزة
# عدّل السطور اللي تحت دي بس، وبعدها شغّل: bash ffmpeg-recipes.sh

set -u

VOICE="voice.wav"      # ملف الصوت الأصلي
SCENE="scene01.png"    # الصورة اللي هتتحط على الصوت
SUBS="subs.srt"        # ملف الترجمة
OUT="out"              # بداية اسم أي ملف بيطلع من هنا

# ---------------------------------------------------------------
# ١) تنظيف الصوت: شيل الوشوشة ووحّد مستوى الصوت
ffmpeg -y -i "$VOICE" -af "afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 "${OUT}_voice.wav"

# ---------------------------------------------------------------
# ٢) صورة ثابتة + صوت = مقطع
ffmpeg -y -loop 1 -i "$SCENE" -i "${OUT}_voice.wav" -shortest \
  -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac "${OUT}_scene.mp4"

# ---------------------------------------------------------------
# ٣) دمج مقاطع بالترتيب
# لازم يكون فيه ملف list.txt فيه سطور بالشكل ده:
#   file 'clip01.mp4'
#   file 'clip02.mp4'
# ffmpeg -y -f concat -safe 0 -i list.txt -c copy "${OUT}_joined.mp4"

# ---------------------------------------------------------------
# ٤) حرق الترجمة العربية على الفيديو
ffmpeg -y -i "${OUT}_joined.mp4" \
  -vf "subtitles=${SUBS}:force_style='FontName=Arial,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2'" \
  -c:v libx264 -crf 20 -preset medium -c:a aac "${OUT}_final.mp4"

# ---------------------------------------------------------------
# ٥) نسخة ريلز 1080x1920
ffmpeg -y -i "${OUT}_final.mp4" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" \
  -c:v libx264 -crf 20 -c:a aac "${OUT}_reel.mp4"

# ---------------------------------------------------------------
# ٦) تقطيع مقطع من فيديو (من الثانية 0 لمدة 3.5 ثانية)
# ffmpeg -y -i "${OUT}_final.mp4" -ss 0 -t 3.5 -c copy "${OUT}_part.mp4"

# ---------------------------------------------------------------
# ٧) شيل السكتات أوتوماتيك (محتاج auto-editor: pip install auto-editor)
# auto-editor "${OUT}_joined.mp4" --no-open

echo "خلص. الملفات اللي طلعت: ${OUT}_voice.wav و ${OUT}_scene.mp4 و ${OUT}_final.mp4 و ${OUT}_reel.mp4"
