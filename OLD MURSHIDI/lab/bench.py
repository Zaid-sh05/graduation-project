import os, sys, time, json, subprocess, threading, re
site = os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages', 'nvidia')
for sub in ('cublas','cudnn'):
    p = os.path.abspath(os.path.join(site, sub, 'bin'))
    if os.path.isdir(p): os.add_dll_directory(p); os.environ['PATH'] = p + os.pathsep + os.environ['PATH']
from faster_whisper import WhisperModel
def vram():
    return int(subprocess.run(['nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits'],capture_output=True,text=True).stdout.strip().split()[0])
peak = [0]; run = [True]
def poll():
    while run[0]:
        peak[0] = max(peak[0], vram()); time.sleep(0.5)
rows = []
for model, ctype in (('small','float16'), ('medium','float16')):
    peak[0] = 0; run[0] = True; th = threading.Thread(target=poll, daemon=True); th.start()
    t = time.time(); m = WhisperModel(model, device='cuda', compute_type=ctype); load = time.time()-t
    for n in ('v1','v2','v3'):
        f = f'out/{n}.wav'; t = time.time()
        segs, info = m.transcribe(f, vad_filter=True, beam_size=5, word_timestamps=True)
        out = []
        for s in segs:
            out.append({'start': s.start, 'end': s.end, 'text': s.text.strip(),
                        'words': [{'w': w.word, 'p': round(w.probability,3), 's': w.start, 'e': w.end} for w in (s.words or [])]})
        dt = time.time()-t; dur = info.duration
        txt = ' '.join(o['text'] for o in out)
        ar = len(re.findall(r'[\u0600-\u06FF]', txt)); la = len(re.findall(r'[A-Za-z]', txt)); other = len(re.findall(r'[\u3000-\u9fff\uac00-\ud7af]', txt))
        json.dump({'model': model, 'video': n, 'language': info.language, 'segments': out}, open(f'out/{n}_{model}.json','w',encoding='utf8'), ensure_ascii=False)
        rows.append(dict(model=model, video=n, audio_s=round(dur), time_s=round(dt,1), rtf=round(dt/dur,3), ar=ar, latin=la, cjk=other, load_s=round(load,1)))
        print(rows[-1], flush=True)
    run[0] = False; th.join(); print(model, 'peak VRAM MiB (whole GPU used):', peak[0], flush=True)
    del m
json.dump(rows, open('out/bench.json','w'), indent=1)
