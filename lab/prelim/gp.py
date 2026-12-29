"""Shared helpers: normalization, script skeletons, distance, OCR slide text, Ollama client."""
import re, json, os, csv, urllib.request, collections
ROOT = os.path.dirname(os.path.abspath(__file__))
AR = re.compile(r'[\u0600-\u06FF]'); LAT = re.compile(r'[A-Za-z]')
_AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
def norm(t):
    t = re.sub(r'[\u064B-\u065F\u0670\u0640]', '', t.translate(_AD))
    t = re.sub('[إأآٱ]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه')
    t = re.sub(r'[^\w\s]', ' ', t.lower())
    return re.sub(r'\s+', ' ', t).strip()
_SPLIT = re.compile(r'(?<=[\u0600-\u06FF])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])(?=[\u0600-\u06FF])')
def toks(t):
    """Tokens for metrics: split at Arabic/Latin boundaries and ignore the article 'al' written before a Latin term (applies to gold and system alike)."""
    w = _SPLIT.sub(' ', norm(t)).split()
    return [x for i, x in enumerate(w) if not (x == 'ال' and i + 1 < len(w) and LAT.search(w[i + 1]))]
_A2L = dict(zip('بتثجحخدذرزسشصضطظغفقكلمنه', 'btsgh' + 'kddrzssstdz' + 'gfkklmnh'))
_A2L.update({'ث': 's', 'ج': 'g', 'ح': 'h', 'خ': 'k', 'ز': 'z', 'ظ': 'z', 'ط': 't', 'ض': 'd', 'ذ': 'd', 'ص': 's', 'ش': 's'})
def skel(w):
    w = norm(w).replace(' ', '')
    if AR.search(w):
        w = re.sub(r'^ال', '', w); s = ''.join(_A2L.get(c, '') for c in w)
    else:
        s = w
        for a, b in (('ph', 'f'), ('th', 's'), ('sh', 's'), ('ch', 's'), ('ck', 'k'), ('x', 'ks'), ('c', 'k'), ('q', 'k'), ('v', 'f'), ('p', 'b'), ('z', 's'), ('j', 'g')):
            s = s.replace(a, b)
        s = re.sub(r'[aeiouyw0-9]', '', s)
    return re.sub(r'(.)\1+', r'\1', s)
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[-1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]
def sdist(a, b):
    sa, sb = skel(a), skel(b)
    return 1.0 if not sa or not sb else lev(sa, sb) / max(len(sa), len(sb))
def rows(v):
    with open(f'{ROOT}/gold/{v}_gold.csv', encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def rows_orig(v):
    with open(f'{ROOT}/gold/orig/{v}_gold.csv', encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def ocr(v): return json.load(open(f'{ROOT}/slides/{v}_ocr.json', encoding='utf8'))
def slide_text(o, a, b, minconf=0.4):
    return ' '.join(i['text'] for fr in o if a - 10 <= fr['t'] <= b + 5 for i in fr['items'] if i['conf'] >= minconf)
def latin_set(txt): return {w for w in re.findall(r"[A-Za-z][A-Za-z\-']{1,}", txt.lower())}
STOP = set("the and with for are was were this that from have has had not you your our can will its into than then them they their what when who how why all any but out one two use used using also more most such each both been being there here which while about over under between after before only just very like make made show gives give right left age ago".split())
def glossary(o, maxw=110):
    c = collections.Counter(w.lower() for fr in o for i in fr['items'] if i['conf'] >= 0.5 for w in re.findall(r"[A-Za-z][A-Za-z\-']{2,}", i['text']))
    return [w for w, _ in c.most_common() if w not in STOP][:maxw]
def chat(msg, system, model=os.environ.get('GP_MODEL', 'qwen3:4b-instruct-2507-q4_K_M'), n=220):
    body = {'model': model, 'stream': False, 'keep_alive': '10m', 'options': {'temperature': 0, 'seed': 0, 'num_predict': n},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': msg}]}
    r = urllib.request.Request('http://localhost:11434/api/chat', json.dumps(body).encode(), {'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=300))['message']['content'].strip()

