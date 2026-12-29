"""Run systems on the gold windows (no gold needed): A, A+, G, B, C, D/E with gate at tau in {.2,.3,.4}.
Output: runs/<v>.json  {system: {text, rows?}, edits: [...]}"""
import sys, os, json, re, difflib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gp import *
TAUS = (0.2, 0.3, 0.4)
SYS = ("You correct speech-recognition errors in a transcript of an Arabic university lecture that mixes Arabic and English technical terms. "
       "Fix only words that are clearly misrecognized. Write English technical terms in Latin letters. Do not paraphrase, add or remove content. "
       "Keep the sentence in its original language: never translate Arabic into English. If the sentence is already correct, output it unchanged. "
       "Output only the corrected sentence, nothing else.\n"
       "Example: input 'هاد النموذج بستخدم سوبرفايزد ليرنينج' -> output 'هاد النموذج بستخدم supervised learning'.\n"
       "Example: input 'نبدأ المحاضرة اليوم' -> output 'نبدأ المحاضرة اليوم'.")
TRANSLATED = [0]
def fix(sent, out):
    """Reject outputs that left the original language (a 4B model sometimes translates)."""
    ar_in, ar_out = len(AR.findall(sent)), len(AR.findall(out))
    if ar_in > 20 and ar_out < 0.5 * ar_in: TRANSLATED[0] += 1; return sent
    return out
def prompt(sent, slide=None, prev='', nxt=''):
    p = ''
    if slide: p += f'Slide text (may contain the correct spelling of terms):\n{slide[:700]}\n\n'
    if prev or nxt: p += f'Context (do not output):\nBefore: {prev}\nAfter: {nxt}\n\n'
    return p + f'Sentence to correct:\n{sent}'
def gate(orig, new, slide_lat, tau, sysname, rid, edits):
    """Apply an LLM correction only where slide evidence supports it. Returns final text."""
    o, n = orig.split(), new.split()
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=[norm(x) for x in o], b=[norm(x) for x in n], autojunk=False).get_opcodes():
        if tag == 'equal': out += o[i1:i2]; continue
        os_, ns_ = ' '.join(o[i1:i2]), ' '.join(n[j1:j2])
        rec = dict(sys=sysname, tau=tau, row=rid, orig=os_, new=ns_, tier=2, applied=False, reason='')
        if tag == 'replace' and LAT.search(ns_):
            lat = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z\-']*", ns_)]
            d = sdist(os_, ns_); acr = len(''.join(lat)) <= 4
            ok_slide = all(w in slide_lat for w in lat)
            rec['d'] = round(d, 2)
            if ok_slide and d <= (0.0 if acr else tau): rec.update(tier=1, applied=True, reason='slide+distance')
            else: rec['reason'] = 'no slide evidence' if not ok_slide else 'distance>tau'
        else: rec['reason'] = f'{tag} without Latin term'
        edits.append(rec); out += n[j1:j2] if rec['applied'] else o[i1:i2]
    return ' '.join(out)
def whisper_plus(v, prompt_txt, win):
    site = os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages', 'nvidia')
    for sub in ('cublas', 'cudnn'):
        p = os.path.abspath(os.path.join(site, sub, 'bin'))
        if os.path.isdir(p): os.add_dll_directory(p); os.environ['PATH'] = p + os.pathsep + os.environ['PATH']
    from faster_whisper import WhisperModel
    m = WhisperModel('medium', device='cuda', compute_type='float16')
    segs, _ = m.transcribe(f'{ROOT}/gold/{v}_clip.wav', vad_filter=True, beam_size=5, initial_prompt=prompt_txt)
    return ' '.join(s.text.strip() for s in segs)
if __name__ == '__main__':
    os.makedirs(f'{ROOT}/runs', exist_ok=True)
    wins = json.load(open(f'{ROOT}/gold/windows.json'))['windows']; skip_llm = '--no-llm' in sys.argv
    VIDS = next((a.split('=')[1].split(',') for a in sys.argv if a.startswith('--v=')), ['v1', 'v2', 'v3']); LIM = next((int(a.split('=')[1]) for a in sys.argv if a.startswith('--limit=')), None)
    for v in VIDS:
        R = rows_orig(v)[:LIM]; O = ocr(v); res = {'edits': []}; ed = res['edits']
        res['A'] = {'text': ' '.join(r['whisper_medium'] for r in R), 'rows': [r['whisper_medium'] for r in R]}
        gl = glossary(O); res['glossary'] = gl
        MODEL = os.environ.get('GP_MODEL'); TAG = os.environ.get('GP_TAG', 'alt')
        if not MODEL: res['A+'] = {'text': whisper_plus(v, 'Lecture terms: ' + ', '.join(gl[:70]) + '.', wins[v])}
        for t in (TAUS if not MODEL else ()):   # G: deterministic glossary replacement, no LLM
            out = []
            for k, r in enumerate(R, 1):
                ws = []
                for w in r['whisper_medium'].split():
                    best = min(((sdist(w, g), g) for g in gl), default=(1, ''))
                    if AR.search(w) and len(norm(w)) >= 4 and best[0] <= t:
                        ed.append(dict(sys='G', tau=t, row=k, orig=w, new=best[1], tier=1, applied=True, d=round(best[0], 2))); ws.append(best[1])
                    else: ws.append(w)
                out.append(' '.join(ws))
            res[f'G@{t}'] = {'text': ' '.join(out), 'rows': out}
        if not skip_llm:
            B, C, Dn = [], [], []
            for k, r in enumerate(R):
                s = r['whisper_medium']; sl = slide_text(O, float(r['start_s']), float(r['end_s']))
                prev = R[k - 1]['whisper_medium'] if k else ''; nxt = R[k + 1]['whisper_medium'] if k + 1 < len(R) else ''
                B.append(fix(s, chat(prompt(s), SYS))); C.append(fix(s, chat(prompt(s, sl), SYS))); Dn.append(fix(s, chat(prompt(s, sl, prev, nxt), SYS)))
                if k % 10 == 0: print(v, k, len(R), flush=True)
            res['B'] = {'text': ' '.join(B), 'rows': B}; res['C'] = {'text': ' '.join(C), 'rows': C}
            for t in TAUS:
                for name, src in (('E', C), ('D', Dn)):
                    out = [gate(R[k]['whisper_medium'], src[k], latin_set(slide_text(O, float(R[k]['start_s']), float(R[k]['end_s']))), t, name, k + 1, ed) for k in range(len(R))]
                    res[f'{name}@{t}'] = {'text': ' '.join(out), 'rows': out}
            for name, src in (('B', B), ('C', C)):    # unfiltered edits for the harm audit
                for k in range(len(R)):
                    if norm(src[k]) != norm(R[k]['whisper_medium']): ed.append(dict(sys=name, tau=None, row=k + 1, orig=R[k]['whisper_medium'], new=src[k], tier=0, applied=True, reason='ungated'))
        json.dump(res, open(f'{ROOT}/runs/{v}{"_smoke" if LIM else ""}{("_" + TAG) if MODEL else ""}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        res['rejected_translations'] = TRANSLATED[0]; print(v, 'done; edits', len(ed), 'rejected_translations', TRANSLATED[0], flush=True)
