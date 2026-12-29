"""B* retrieval test: R1 native multilingual embedding vs R2 translate-to-English-then-embed, on gold rows or corrected rows.
Input: questions.csv (q_id,video,lang,question,gold_rows)  gold_rows = ids joined by ';' (row ids of <v>_gold.csv)
Usage: python bstar.py [corpus]   corpus = gold | A | E@0.3 | D@0.3 ...  (default gold)"""
import sys, os, json, csv, math, urllib.request, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gp import *
CORPUS = sys.argv[1] if len(sys.argv) > 1 else 'gold'
def embed(texts):
    r = urllib.request.Request('http://localhost:11434/api/embed', json.dumps({'model': 'bge-m3', 'input': texts, 'keep_alive': '10m'}).encode(), {'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=300))['embeddings']
def cos(a, b): return sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
CACHE = f'{ROOT}/results/translations.json'; tr_cache = json.load(open(CACHE, encoding='utf8')) if os.path.exists(CACHE) else {}
def to_en(t):
    if not AR.search(t): return t
    k = hashlib.md5(t.encode()).hexdigest()
    if k not in tr_cache:
        tr_cache[k] = chat(t, 'Translate the text to English. Keep English technical terms as they are. Output only the translation.', n=200)
    return tr_cache[k]
def corpus(v):
    """(ids, texts) of the rows kept in the gold file; system corpora use the same ids."""
    R = rows(v); ids = [int(r['id']) for r in R]
    if CORPUS == 'gold': return ids, [r['GOLD_correct_here'] for r in R]
    sysrows = json.load(open(f'{ROOT}/runs/{v}.json', encoding='utf8'))[CORPUS]['rows']
    return ids, [sysrows[i - 1] for i in ids]
Q = list(csv.DictReader(open(f'{ROOT}/questions.csv', encoding='utf-8-sig')))
res = {}
try:
  for v in sorted({q['video'] for q in Q}):
      ids, C = corpus(v); qs = [q for q in Q if q['video'] == v]
      E1 = embed(C); E2 = embed([to_en(c) for c in C])
      for q in qs:
          gold = {ids.index(int(x)) for x in q['gold_rows'].split(';')}
          for arm, qe, E in (('R1', embed([q['question']])[0], E1), ('R2', embed([to_en(q['question'])])[0], E2)):
              rank = sorted(range(len(C)), key=lambda i: -cos(qe, E[i])); pos = min(rank.index(g) for g in gold) + 1
              res.setdefault((arm, q['lang']), []).append(pos)
finally:
    json.dump(tr_cache, open(CACHE, 'w', encoding='utf8'), ensure_ascii=False)
json.dump(tr_cache, open(CACHE, 'w', encoding='utf8'), ensure_ascii=False)
out = ['| Arm | question language | n | recall@1 | recall@3 | recall@5 | MRR |', '|---|---|---|---|---|---|---|']
for (arm, lang), p in sorted(res.items()):
    n = len(p); out.append(f"| {arm} | {lang} | {n} | {sum(x <= 1 for x in p) / n:.2f} | {sum(x <= 3 for x in p) / n:.2f} | {sum(x <= 5 for x in p) / n:.2f} | {sum(1 / x for x in p) / n:.2f} |")
os.makedirs(f'{ROOT}/results', exist_ok=True); open(f'{ROOT}/results/bstar_{CORPUS}.md', 'w', encoding='utf8').write('\n'.join(out)); print('\n'.join(out))
