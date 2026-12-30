import os, sys, time, re
site = os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages', 'nvidia')
for sub in ('cublas','cudnn'):
    p = os.path.abspath(os.path.join(site, sub, 'bin'))
    if os.path.isdir(p): os.add_dll_directory(p); os.environ['PATH'] = p + os.pathsep + os.environ['PATH']
from faster_whisper import WhisperModel
import glob
t=time.time()
m = WhisperModel('small', device='cuda', compute_type='float16')
print('load s', round(time.time()-t,1), flush=True)
for f in sorted(glob.glob('probe/*.wav')):
    t=time.time()
    segs, info = m.transcribe(f, task='transcribe', vad_filter=True, beam_size=5)
    txt = ' '.join(s.text.strip() for s in segs)
    ar = len(re.findall(r'[\u0600-\u06FF]', txt)); la = len(re.findall(r'[A-Za-z]', txt))
    print('\n==', os.path.basename(f), 'lang', info.language, round(info.language_probability,2), 'time', round(time.time()-t,1), 's', 'AR chars', ar, 'LATIN chars', la)
    print(txt[:420])
