"""Pick a seeded 3-min gold window per video and write an editable CSV + audio clip.
Usage: python prep_gold.py [seed]   (needs out/<v>_medium.json and out/<v>.wav)"""
import json, random, csv, subprocess, sys, os
ROOT = os.path.dirname(os.path.abspath(__file__)); SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
FF = os.environ.get('FFMPEG', 'ffmpeg'); WIN = 180
rng = random.Random(SEED); info = {}
for v in ('v1', 'v2', 'v3'):
    segs = json.load(open(f'{ROOT}/out/{v}_medium.json', encoding='utf8'))['segments']
    dur = max(s['end'] for s in segs)
    def speech(a, b): return sum(max(0, min(s['end'], b) - max(s['start'], a)) for s in segs) / (b - a)
    start = None
    for _ in range(1000):                      # draw before looking at quality of any system
        a = rng.uniform(0, max(0, dur - WIN)); b = min(a + WIN, dur)
        if speech(a, b) >= 0.8: start = a; break
    if start is None: start = 0
    end = min(start + WIN, dur); info[v] = (round(start, 1), round(end, 1))
    rows = [s for s in segs if s['end'] > start and s['start'] < end]
    with open(f'{ROOT}/gold/{v}_gold.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'start_s', 'end_s', 'whisper_medium', 'GOLD_correct_here', 'student_voice(x)'])
        for i, s in enumerate(rows, 1): w.writerow([i, round(s['start'], 1), round(s['end'], 1), s['text'], s['text'], ''])
    subprocess.run([FF, '-y', '-v', 'error', '-ss', str(start), '-t', str(end - start), '-i', f'{ROOT}/out/{v}.wav', f'{ROOT}/gold/{v}_clip.wav'], check=True)
    print(v, info[v], len(rows), 'segments')
json.dump({'seed': SEED, 'windows': info}, open(f'{ROOT}/gold/windows.json', 'w'))
