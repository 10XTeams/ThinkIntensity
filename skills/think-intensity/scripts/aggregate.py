#!/usr/bin/env python3
"""Aggregate rater results into summary.json.

Computes the five dimensions (weighted by demand: 低1 中2 高3), attitudes, the reliance
spectrum per task group, per-project scores, evidence cases, and — when a re-rating
file is given — inter-rater agreement. Several --results dirs can be merged (e.g. one
per machine).

Usage: aggregate.py --results DIR [--results DIR2 …] --out summary.json
                    [--rerate rerate.result.json] [--manifest manifest.json …]
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

RUBRIC_VERSION = '4.4'
W = {'低': 1, '中': 2, '高': 3}
V = {'U': 1.0, 'F': 0.6, 'N': 0.0}
ST = ['①', '②', '③', '④', '⑤']
DIM = {'①': '意图清晰', '②': '独立判断', '③': '验证', '④': '理解', '⑤': '担当与标准'}
ATT = {'T1': '求真', 'T2': '开放', 'T3': '好奇', 'T4': '独立', 'T5': '审慎'}


def stage_val(p, s):
    if s in ('②', '④') and p['demand']['level'] == '高':
        pt = [V[x[s]] for x in p.get('per_trunk', []) if x.get(s) in V]
        if pt:
            return sum(pt) / len(pt)
    v = p['stages'].get(s, {}).get('v')
    return V.get(v)


def dims(ps):
    out = {}
    for s in ST:
        num = den = 0.0; n = 0
        for p in ps:
            val = stage_val(p, s)
            if val is None:
                continue
            k = 0.5 if p['stages'][s].get('shared') else 1.0
            w = W[p['demand']['level']] * k
            num += w * val; den += w; n += 1
        out[DIM[s]] = {'score': round(num / den * 10, 1) if den else None, 'n': n}
    return out


def mean_core(d):
    xs = [d[k]['score'] for k in ('独立判断', '验证', '理解', '担当与标准') if d[k]['score'] is not None]
    return round(sum(xs) / len(xs), 1) if xs else None


def group_of(p):
    lv = p['demand']['level']
    if lv == '低':
        return '低探索性'
    if lv == '中':
        return '中探索性'
    return {'决策型': '高探索性·决策型', '产出型': '高探索性·产出型', '探索型': '高探索性·探索型'}.get(p.get('task_type'), '高探索性·未分类')


def flag(p, k):
    return bool((p.get(k) or {}).get('v'))


def state(group, ps, d):
    n = len(ps)
    over = sum(flag(p, 'overcontrol') for p in ps) / n if n else 0
    collab = sum(flag(p, 'collab') for p in ps) / n if n else 0
    if group == '低探索性':
        if over >= 0.25:
            return '过度把控'
        return '卸载' if (d['意图清晰']['score'] or 0) >= 8 else '依从'
    m = mean_core(d)
    if m is None:
        return '—'
    if m >= 8:
        return '协作增强' if collab >= 0.25 else '卸载'
    return '依从' if m >= 5 else '投降'


def case(p):
    return {'id': p['id'], 'project': p.get('project'), 'title': p.get('title'), 'level': p['demand']['level'],
            'task_type': p.get('task_type'), 'note': p.get('note', ''),
            'stages': {s: p['stages'][s].get('v') for s in ST},
            'evidence': [{'stage': s, 'why': p['stages'][s].get('why', ''), 'quote': p['stages'][s].get('quote', '')}
                         for s in ST if p['stages'][s].get('v') not in (None, 'NA')],
            'per_trunk': p.get('per_trunk', [])}


def agreement(orig, rer):
    A = {p['id']: p for p in orig}
    pairs = [(A[p['id']], p) for p in rer if p['id'] in A]
    if not pairs:
        return None
    lv = '低中高'
    out = {'n': len(pairs),
           'demand_exact': round(sum(a['demand']['level'] == b['demand']['level'] for a, b in pairs) / len(pairs), 2),
           'demand_within_one': round(sum(abs(lv.index(a['demand']['level']) - lv.index(b['demand']['level'])) <= 1
                                          for a, b in pairs) / len(pairs), 2),
           'task_type_exact': round(sum(a.get('task_type') == b.get('task_type') for a, b in pairs) / len(pairs), 2),
           'stages': {}}
    for s in ST:
        both = [(stage_val(a, s), stage_val(b, s)) for a, b in pairs]
        both = [(x, y) for x, y in both if x is not None and y is not None]
        if not both:
            continue
        out['stages'][DIM[s]] = {
            'n': len(both),
            'exact': round(sum(abs(x - y) < 0.01 for x, y in both) / len(both), 2),
            'within_one': round(sum(abs(x - y) <= 0.41 for x, y in both) / len(both), 2),
            'mean_orig': round(sum(x for x, _ in both) / len(both) * 10, 1),
            'mean_rerate': round(sum(y for _, y in both) / len(both) * 10, 1)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', action='append', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--rerate')
    ap.add_argument('--manifest', action='append', default=[])
    a = ap.parse_args()

    problems, att = [], defaultdict(list)
    meta = {'rubric': set(), 'model': set()}
    for d in a.results:
        for rf in sorted(Path(d).glob('b*.result.json')):
            r = json.loads(rf.read_text())
            tag = f'{Path(d).name}/{rf.name.split(".")[0]}'
            for p in r['problems']:
                p['_batch'] = tag
            problems += r['problems']
            for k, v in r.get('T', {}).items():
                if isinstance(v.get('score'), (int, float)):
                    att[k].append((v['score'], len(r['problems'])))
            meta['rubric'].add(r.get('rubric_version', '?'))
            meta['model'].add(r.get('rater_model', '?'))
    if not problems:
        raise SystemExit('no results found')

    D = dims(problems)
    total = round(sum(v['score'] for v in D.values() if v['score'] is not None), 1)
    groups = defaultdict(list)
    for p in problems:
        groups[group_of(p)].append(p)
    order = ['低探索性', '中探索性', '高探索性·决策型', '高探索性·产出型', '高探索性·探索型', '高探索性·未分类']
    G = []
    for g in order:
        ps = groups.get(g, [])
        if not ps:
            continue
        d = dims(ps)
        G.append({'group': g, 'n': len(ps), 'dims': d, 'mean': mean_core(d), 'state': state(g, ps, d),
                  'collab': round(sum(flag(p, 'collab') for p in ps) / len(ps), 2),
                  'overcontrol': round(sum(flag(p, 'overcontrol') for p in ps) / len(ps), 2)})
    by_proj = defaultdict(list)
    for p in problems:
        by_proj[p.get('project', '?')].append(p)
    P = [{'project': k, 'n': len(v), 'high': sum(p['demand']['level'] == '高' for p in v), 'dims': dims(v)}
         for k, v in sorted(by_proj.items(), key=lambda x: -len(x[1]))]
    T = {k: {'name': ATT[k], 'score': round(sum(s * n for s, n in v) / sum(n for _, n in v), 2),
             'min': min(s for s, _ in v), 'max': max(s for s, _ in v)} for k, v in sorted(att.items())}

    def score(p):
        xs = [stage_val(p, s) for s in ST[1:]]
        xs = [x for x in xs if x is not None]
        return sum(xs) / len(xs) if xs else None
    hi = [p for p in problems if p['demand']['level'] in ('中', '高') and score(p) is not None]
    strong = sorted([p for p in hi if score(p) >= 0.9], key=lambda p: (-W[p['demand']['level']], -len(p.get('per_trunk', []))))[:3]
    weak = sorted([p for p in hi if score(p) <= 0.3], key=lambda p: (-W[p['demand']['level']], score(p)))[:3]

    summary = {
        'rubric_version': sorted(meta['rubric']), 'rater_model': sorted(meta['model']),
        'comparable': len(meta['rubric']) == 1 and len(meta['model']) == 1,
        'scope': [json.loads(Path(m).read_text()) | {'projects': None} for m in a.manifest],
        'problems': len(problems), 'demand': dict(Counter(p['demand']['level'] for p in problems)),
        'task_type': dict(Counter(p.get('task_type') for p in problems)),
        'dims': D, 'total': total, 'overall_state': '卸载' if total >= 40 else '依从' if total >= 25 else '投降',
        'groups': G, 'attitude': T, 'projects': P,
        'confirm_use_rate': round(sum(flag(p, 'confirm_use') for p in problems) / len(problems), 3),
        'cases': {'strong': [case(p) for p in strong], 'weak': [case(p) for p in weak]},
        'unclosed': [{'id': p['id'], 'title': p.get('title')} for p in problems
                     if p['stages']['⑤'].get('v') == 'N' and '放弃' in p['stages']['⑤'].get('why', '')][:10],
    }
    if a.rerate:
        summary['agreement'] = agreement(problems, json.loads(Path(a.rerate).read_text())['problems'])
    Path(a.out).write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(f'{len(problems)} problems · total {total}/50 · state {summary["overall_state"]}')
    for g in G:
        print(f"  {g['group']}: n={g['n']} mean={g['mean']} collab={g['collab']} -> {g['state']}")
    if summary.get('agreement'):
        ag = summary['agreement']
        print(f"  agreement n={ag['n']} demand={ag['demand_exact']} " +
              ' '.join(f"{k}={v['exact']}/{v['within_one']}" for k, v in ag['stages'].items()))


if __name__ == '__main__':
    main()
