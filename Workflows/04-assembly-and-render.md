# ٤. التجميع والإخراج

**الهدف:** فيديو نهائي مرتّب، بالصوت والترجمة، بمقاس ثابت.

**الأدوات:** FFmpeg (أساسي)، MoviePy (لما التجميع يبقى معقّد)، auto-editor.

**الوقت المتوقع:** ٢٠ دقيقة.

---

## الخطوات

### ١. جهّز الملفات
حط كل حاجة في فولدر واحد بأسماء مرتّبة:

```
project/
  scene01.png   scene01.wav
  scene02.png   scene02.wav
  scene03.png   scene03.wav
  subs.srt
```

### ٢. صورة + صوت = مقطع
لكل مشهد:

```
ffmpeg -y -loop 1 -i scene01.png -i scene01.wav -shortest -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac clip01.mp4
```

`-shortest` معناها: المقطع يخلص لما الصوت يخلص. ده اللي بيمنع الفراغ في آخر المشهد.

### ٣. رتّب المقاطع
اكتب ملف اسمه `list.txt` فيه أسماء المقاطع بالترتيب:

```
file 'clip01.mp4'
file 'clip02.mp4'
file 'clip03.mp4'
```

وبعدين:

```
ffmpeg -y -f concat -safe 0 -i list.txt -c copy joined.mp4
```

### ٤. اقطع السكتات (اختياري)

```
pip install auto-editor
auto-editor joined.mp4 --no-open
```

### ٥. احرق الترجمة

```
ffmpeg -y -i joined.mp4 -vf "subtitles=subs.srt:force_style='FontName=Arial,FontSize=22,Outline=2'" -c:v libx264 -crf 20 -preset medium -c:a aac final.mp4
```

### ٦. طلّع نسخة الريلز

```
ffmpeg -y -i final.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" -c:v libx264 -crf 20 -c:a aac reel.mp4
```

### ٧. اتفرّج على الفيديو كامل
ده أهم خطوة. اتفرّج من الأول للآخر، بالصوت. دور على: ترجمة مش ظاهرة، صوت واطي، مشهد واقف كتير، آخر مشهد مقطوع.

---

## الناتج

ملف MP4 نهائي جاهز للنشر، ونسخة ريلز لو محتاج.

---

## الأوامر كلها في مكان واحد

`Templates/ffmpeg-recipes.sh` فيه نفس الأوامر دي جاهزة، بتعدّل ٤ سطور فوق وتشغّله.
