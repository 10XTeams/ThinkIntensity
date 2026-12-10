#!/usr/bin/env python3
"""Check a rater's result against its batch. Exit code 0 = valid.

Usage: verify.py --batch bNN.json --result bNN.result.json [--rerate]
  --rerate: the result re-rates given problems (sample mode); turn_map is not required.
"""
import argparse
import json
import sys

LEVELS = {'低', '中', '高'}
VALS = {'U', 'F', 'N', 'NA'}
STAGES = ['①', '②', '③', '④', '⑤']
FEATS = ['不确定性', '主干决定数', '后果', '新颖度', '冲突']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--batch', required=True)
    ap.add_argument('--result', required=True)
    ap.add_argument('--rerate', action='store_true')
    a = ap.parse_args()
    batch = json.load(open(a.batch))
    if isinstance(batch, list):                        # sample file: [{id, turns:[…]}]
        turns = {t['tid']: t for p in batch for t in p['turns']}
    else:
        turns = {t['tid']: t for ts in batch.values() for t in ts}
    res = json.load(open(a.result))
    errs = []

    def quote_ok(q, tid):
        if not q:
            return True
        src = [turns[tid]] if tid in turns else list(turns.values())
        parts = [p.strip() for p in q.replace('…', '...').split('...') if p.strip()]
        return any(all(p in (t.get('user', '') + ' '.join(t.get('answers', []))) for p in parts) for t in src)

    ids = set()
    for p in res.get('problems', []):
        pid = p.get('id', '?')
        if pid in ids:
            errs.append(f'{pid}: duplicate id')
        ids.add(pid)
        d = p.get('demand', {})
        if d.get('level') not in LEVELS:
            errs.append(f'{pid}: demand.level must be 低/中/高')
        if any(not isinstance(d.get(f), int) or not 0 <= d[f] <= 2 for f in FEATS):
            errs.append(f'{pid}: demand features must be ints 0–2')
        else:
            tot = sum(d[f] for f in FEATS)
            exp = '低' if tot <= 3 else '中' if tot <= 6 else '高'
            if d['后果'] == 2 and exp == '低':
                exp = '中'
            if d.get('level') != exp:
                errs.append(f'{pid}: level {d.get("level")} does not match feature total {tot} (expected {exp})')
        for flag in ('collab', 'overcontrol', 'confirm_use'):
            f = p.get(flag)
            if not isinstance(f, dict) or not isinstance(f.get('v'), bool):
                errs.append(f'{pid}: {flag} must be {{"v": true|false}}')
            elif f['v'] and not quote_ok(f.get('quote'), f.get('tid')):
                errs.append(f'{pid}: {flag} quote not verbatim')
        st = p.get('stages', {})
        for s in STAGES:
            v = st.get(s, {})
            if v.get('v') not in VALS:
                errs.append(f'{pid}: stage {s} value missing/invalid')
                continue
            if v.get('tid') and v['tid'] not in turns:
                errs.append(f'{pid}: stage {s} tid {v["tid"]} not in batch')
            if not quote_ok(v.get('quote'), v.get('tid')):
                errs.append(f'{pid}: stage {s} quote not verbatim: {str(v.get("quote"))[:40]}')
        sv = {s: st.get(s, {}).get('v') for s in STAGES}
        trunk = p.get('trunk_decisions') or []
        if d.get('level') == '低':
            for s in ('③', '⑤'):
                if sv[s] not in (None, 'NA'):
                    errs.append(f'{pid}: low-demand problem must have {s} = NA')
        elif (sv['③'] == 'NA') != (sv['⑤'] == 'NA'):
            # on 中/高 problems only a 问答/探索类 problem makes ③ and ⑤ NA, and it makes both NA
            errs.append(f'{pid}: 中/高 problem has ③={sv["③"]} but ⑤={sv["⑤"]}; '
                        f'both are NA only for a 问答/探索类 problem, otherwise ⑤ applies (no closure = N)')
        for s in ('②', '④'):
            if not trunk and sv[s] in ('F', 'N'):
                errs.append(f'{pid}: {s}={sv[s]} but trunk_decisions is empty; '
                            f'list the trunk decision, or use NA (U only for a stated hypothesis / Q&A follow-up)')
            if trunk and sv[s] == 'NA':
                errs.append(f'{pid}: trunk_decisions present, so {s} applies and cannot be NA')
        if d.get('level') == '高':
            pt = p.get('per_trunk') or []
            if not pt:
                errs.append(f'{pid}: high-demand problem needs per_trunk')
            elif len(pt) != len(trunk):
                errs.append(f'{pid}: per_trunk has {len(pt)} entries but trunk_decisions has {len(trunk)}')
            elif any(x.get(s) not in ('U', 'F', 'N') for x in pt for s in ('②', '④')):
                errs.append(f'{pid}: every per_trunk entry needs ② and ④ as U/F/N')
    if not a.rerate:
        tm = res.get('turn_map', {})
        missing = [t for t in turns if t not in tm]
        if missing:
            errs.append(f'turn_map misses {len(missing)} tids, e.g. {missing[:3]}')
        bad = [x for v in tm.values() for x in v if x not in ids]
        if bad:
            errs.append(f'turn_map points to unknown problem ids, e.g. {bad[:3]}')
        for k in ('T1', 'T2', 'T3', 'T4', 'T5'):
            if not isinstance(res.get('T', {}).get(k, {}).get('score'), (int, float)):
                errs.append(f'T.{k}.score missing')
    for e in errs[:40]:
        print('ERROR', e)
    print(f'{len(res.get("problems", []))} problems, {len(errs)} errors')
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
