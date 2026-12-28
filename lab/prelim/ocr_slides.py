"""Sample a frame every 10 s of the first 10 min, OCR (ar+en, CPU), save text per frame."""
import json, os, subprocess, sys, glob
import easyocr
ROOT = os.path.dirname(os.path.abspath(__file__)); FF = os.environ.get('FFMPEG', 'ffmpeg')
rd = easyocr.Reader(['ar', 'en'], gpu=True, verbose=False)
for v in ('v1', 'v2', 'v3'):
    d = f'{ROOT}/slides/{v}'; os.makedirs(d, exist_ok=True)
    subprocess.run([FF, '-y', '-v', 'error', '-t', '600', '-i', f'{ROOT}/videos/{v}.mp4', '-vf', 'fps=1/10', f'{d}/f%03d.jpg'], check=True)
    out = []
    for i, p in enumerate(sorted(glob.glob(f'{d}/f*.jpg'))):
        res = rd.readtext(p, detail=1, paragraph=False)
        out.append({'t': i * 10, 'frame': os.path.basename(p), 'items': [{'text': t, 'conf': round(float(c), 2)} for _, t, c in res]})
        print(v, i, len(res), flush=True)
    json.dump(out, open(f'{ROOT}/slides/{v}_ocr.json', 'w', encoding='utf8'), ensure_ascii=False)
