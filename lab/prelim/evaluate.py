"""Score systems against the hand-corrected gold CSVs. Pooled over videos; 95% bootstrap CI resamples rows (indicative only)."""
import sys, os, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jiwer
from gp import *
def counts(ref, hyp):
    r, h = toks(ref), toks(hyp)
    if not r: return None
    o = jiwer.process_words(' '.join(r), ' '.join(h) if h else '')
    err = o.substitutions + o.deletions + o.insertions
    terr = 0; terms = [i for i, w in enumerate(r) if LAT.search(w)]
    bad = set()
    for chunk in o.alignments[0]:
        if chunk.type in ('substitute', 'delete'): bad.update(range(chunk.ref_start_idx, chunk.ref_end_idx))
    terr = sum(1 for i in terms if i in bad)
    cr, hc = norm(ref).replace(' ', ''), norm(' '.join(h)).replace(' ', '')
    return dict(e=err, n=len(r), te=terr, tn=len(terms), ce=jiwer.process_characters(cr, hc or ' ').substitutions + jiwer.process_characters(cr, hc or ' ').deletions + jiwer.process_characters(cr, hc or ' ').insertions if cr else 0, cn=len(cr))
def agg(cs):
    s = lambda k: sum(c[k] for c in cs)
    return dict(WER=s('e') / max(1, s('n')), CER=s('ce') / max(1, s('cn')), TER=s('te') / max(1, s('tn')) if s('tn') else float('nan'), terms=s('tn'), words=s('n'))
def ci(cs, key, B=1000):
    rng = random.Random(0); v = []
    for _ in range(B):
        b = [cs[rng.randrange(len(cs))] for _ in cs]; v.append(agg(b)[key])
    v.sort(); return v[int(.025 * B)], v[int(.975 * B)]
def judge(edit, gold_row):
    g = set(toks(gold_row)); o, n = toks(edit['orig']), toks(edit['new'])
    ok_new, ok_old = all(w in g for w in n) if n else False, all(w in g for w in o) if o else False
    return 'fixed' if ok_new and not ok_old else 'harmful' if ok_old and not ok_new else 'neutral'
if __name__ == '__main__':
    runs, gold, per = {}, {}, collections.defaultdict(list); wl = collections.defaultdict(lambda: collections.defaultdict(str))
    audit = collections.defaultdict(collections.Counter)
    for v in ('v1', 'v2', 'v3'):
        R = rows(v); runs[v] = json.load(open(f'{ROOT}/runs/{v}.json', encoding='utf8'))
        keep = [k for k, r in enumerate(R) if not r['student_voice(x)'].strip()]
        gold[v] = {k: R[k]['GOLD_correct_here'] for k in keep}
        for sysn, d in runs[v].items():
            if sysn in ('edits', 'glossary'): continue
            if 'rows' in d:
                for k in keep:
                    c = counts(gold[v][k], d['rows'][k]); 
                    if c: per[sysn].append(c)
            else:
                c = counts(' '.join(gold[v].values()), d['text'])
                if c: wl[sysn]['all'] = wl[sysn]['all']; per[sysn + ' (window-level)'].append(c)
        for e in runs[v]['edits']:
            if e['row'] - 1 in gold[v]: audit[(e['sys'], e['tau'])][judge(e, gold[v][e['row'] - 1])] += 1 if e['applied'] else 0
    lines = ['| System | WER | 95% CI | CER | Term-error rate | gold terms |', '|---|---|---|---|---|---|']
    for s in sorted(per):
        a = agg(per[s]); lo, hi = ci(per[s], 'WER') if len(per[s]) > 3 else (float('nan'),) * 2
        lines.append(f"| {s} | {a['WER']:.3f} | {lo:.3f}–{hi:.3f} | {a['CER']:.3f} | {a['TER']:.3f} | {a['terms']} |")
    lines += ['', '| Edit audit (applied edits vs gold) | fixed | harmful | neutral | harmful share |', '|---|---|---|---|---|']
    for (s, t), c in sorted(audit.items(), key=lambda x: (x[0][0], str(x[0][1]))):
        n = sum(c.values())
        if n: lines.append(f"| {s}{'' if t is None else '@' + str(t)} | {c['fixed']} | {c['harmful']} | {c['neutral']} | {c['harmful'] / n:.3f} (n={n}) |")
    os.makedirs(f'{ROOT}/results', exist_ok=True); open(f'{ROOT}/results/prelim_results.md', 'w', encoding='utf8').write('\n'.join(lines))
    print('\n'.join(lines))
