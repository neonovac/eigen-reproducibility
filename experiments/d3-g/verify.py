"""Recalculate archived aggregate statistics only; no EIGEN imports or writes."""
import argparse
import json
import math
import re
from pathlib import Path

import numpy as np

N = 24
ARMS = ('PROPRE', 'CONSTANT', 'AUTRE')
WORLDS = ('G', 'D')
CONTRASTS = {'C': 'CONSTANT', 'A': 'AUTRE'}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON object key')
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError('non-finite JSON constant: ' + token)


def finite_float(token):
    value = float(token)
    require(math.isfinite(value), 'non-finite JSON number')
    return value


def keys(value, expected, label):
    require(type(value) is dict and set(value) == set(expected), label)


def bounded_number(value, lo, hi, label):
    require(type(value) in (int, float) and lo <= value <= hi, label)


def interval(value, lo, hi, label):
    require(type(value) is list and len(value) == 2, label)
    for x in value:
        bounded_number(x, lo, hi, label)
    require(value[0] <= value[1], label + ': order')


def exact_number(expected, actual, label):
    require(type(actual) is type(expected) and actual == expected, label)


def compare(actual, expected, label):
    if isinstance(actual, dict):
        require(type(expected) is dict and actual.keys() == expected.keys(), label + ': keys')
        for k, v in actual.items():
            compare(v, expected[k], label + '.' + k)
    elif isinstance(actual, list):
        require(type(expected) is list and len(actual) == len(expected), label + ': length')
        for i, v in enumerate(actual):
            compare(v, expected[i], f'{label}[{i}]')
    elif type(actual) is float:
        require(type(expected) in (int, float) and actual - 1 <= expected <= actual + 1 and abs(actual - expected) < 1e-12, label)
    else:
        require(type(actual) is type(expected) and actual == expected, label)


def upper(k, n):
    return sum(math.comb(n, j) for j in range(k, n + 1)) / 2**n


def lower(k, n):
    return upper(n - k, n)


def summarize(d):
    pos = sum(x > 0 for x in d)
    neg = sum(x < 0 for x in d)
    return dict(n_pos=pos, n_neg=neg, n_egal=len(d)-pos-neg, moyenne=sum(d)/len(d))


def details(d):
    s = summarize(d)
    n = len(d)
    ne = s['n_pos'] + s['n_neg']
    k = next((i for i in range(ne+1) if upper(i, ne) <= .05), None)
    ns = sum(x >= 2 for x in d)
    ke = max((i for i in range(n+1) if lower(i, n) <= .025), default=None)
    return dict(s, n=n, n_eff=ne, k_min=k, p_dir=upper(s['n_pos'], ne),
                direction=k is not None and s['n_pos'] >= k, n_sesoi=ns,
                k_excl_max=ke, p_excl=lower(ns, n), sesoi_exclue=ke is not None and ns <= ke)


def cp(k, n):
    def solve(indices, increasing):
        lo, hi = 0., 1.
        for _ in range(60):
            p = (lo+hi)/2
            tail = sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in indices)
            if (tail < .025) == increasing:
                lo = p
            else:
                hi = p
        return (lo+hi)/2
    return [0. if k == 0 else solve(range(k,n+1),True),
            1. if k == n else solve(range(k+1),False)]


def magnitude(d, det):
    # Historical resampling: restart legacy RNG for each contrast; preserve order.
    rng = np.random.RandomState(446)
    v = np.asarray(d, dtype=np.int64)
    means = v[rng.randint(0, N, (10000,N))].mean(axis=1)
    return dict(n=N, n_sesoi=det['n_sesoi'], moyenne=det['moyenne'],
                ic_clopper_pearson_95=cp(det['n_sesoi'], N),
                ic_bootstrap_moyenne_95=np.percentile(means,[2.5,97.5]).tolist())


def verify(r):
    keys(r, 'receveurs Y detail ampleur par_monde temoin_chemin delta_C delta_A ampleur_d_interet_echantillon_ecrivable ampleur_d_interet_population_ecrivable sesoi J_MAUVAIS EPS recoupement_lire_vie duree_passe_s route passe format commit_unites commit_source'.split(), 'top-level whitelist')
    for field in ('detail','ampleur'):
        keys(r[field], CONTRASTS, field + ': contrast labels')
    keys(r['temoin_chemin'], ARMS, 'path arm labels')
    require(type(r['format']) is str and r['format'] == 'production', 'format: production')
    for field in ('commit_unites', 'commit_source'):
        require(type(r[field]) is str and re.fullmatch(r'[0-9a-f]{7}', r[field]) is not None, field + ': abbreviated hash')
    duration = r['duree_passe_s']
    require(type(duration) in (int, float) and duration >= 0 and (type(duration) is int or math.isfinite(duration)), 'duration: finite nonnegative number')
    require(type(r['route']) is str and r['route'] in ('CONFIRME', 'NEGATIF_INFORMATIF', 'PRECISION_INSUFFISANTE'), 'statistical route (SUSPENDU is not a statistical route)')
    compare(144, r['recoupement_lire_vie'], 'historical cross-check count (attestation only)')
    compare([f'T{i:02d}' for i in range(1,N+1)], r['receveurs'], 'receiver positions')
    exact_number(2.0, r['sesoi'], 'SESOI')
    exact_number(5.959522499999979, r['J_MAUVAIS'], 'J_MAUVAIS (archived projection)')
    exact_number(1e-9, r['EPS'], 'EPS')
    compare('benefice', r['passe'], 'pass')
    keys(r['Y'], ARMS, 'arm labels')
    for b in ARMS:
        keys(r['Y'][b], WORLDS, 'world labels')
        for w in WORLDS:
            y = r['Y'][b][w]
            require(type(y) is list and len(y)==N and all(type(x) is int and 0<=x<=7 for x in y), 'Y domain/length')
        total = sum(sum(r['Y'][b][w]) for w in WORLDS)
        compare(dict(unites=48,episodes=1008,test=336,nourris_test=total,zone_test=total), r['temoin_chemin'][b], 'path counts '+b)
    det, mag = {}, {}
    worlds = {w:{} for w in WORLDS}
    for c,b in CONTRASTS.items():
        dw = {w:[a-z for a,z in zip(r['Y']['PROPRE'][w],r['Y'][b][w])] for w in WORLDS}
        d = [a+z for a,z in zip(dw['G'],dw['D'])]
        compare(d,r['delta_'+c],'delta_'+c)
        det[c] = details(d)
        mag[c] = magnitude(d,det[c])
        for w in WORLDS:
            worlds[w][c] = summarize(dw[w])
    compare(det,r['detail'],'detail')
    compare(mag,r['ampleur'],'magnitude')
    compare(worlds,r['par_monde'],'world summaries')
    for c in CONTRASTS:
        for field in ('p_dir', 'p_excl'):
            bounded_number(r['detail'][c][field], 0, 1, field)
        bounded_number(r['detail'][c]['moyenne'], -14, 14, 'contrast mean')
        bounded_number(r['ampleur'][c]['moyenne'], -14, 14, 'magnitude mean')
        interval(r['ampleur'][c]['ic_clopper_pearson_95'], 0, 1, 'CP interval')
        interval(r['ampleur'][c]['ic_bootstrap_moyenne_95'], -14, 14, 'bootstrap interval')
        for w in WORLDS:
            bounded_number(r['par_monde'][w][c]['moyenne'], -7, 7, 'world mean')
    confirmed = all(v['direction'] for v in det.values())
    route = 'CONFIRME' if confirmed else ('NEGATIF_INFORMATIF' if any(v['sesoi_exclue'] for v in det.values()) else 'PRECISION_INSUFFISANTE')
    compare(route,r['route'],'route')
    compare(confirmed and all(v['n_sesoi']>N/2 for v in det.values()),r['ampleur_d_interet_echantillon_ecrivable'],'sample magnitude')
    compare(confirmed and all(v['ic_clopper_pearson_95'][0]>.5 for v in mag.values()),r['ampleur_d_interet_population_ecrivable'],'population magnitude')
    return route


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', nargs='?', type=Path, default=Path(__file__).with_name('reference.json'))
    args = parser.parse_args()
    try:
        with args.reference.open(encoding='utf-8') as f:
            route = verify(json.load(f, object_pairs_hook=unique_object,
                                     parse_constant=reject_constant, parse_float=finite_float))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f'Aggregate check failed: {exc}\n')
    print(f'Aggregate references agree: {route} (conditional statistical route only). '
          'Exit zero means aggregate agreement, not historical validity or replication. '
          'Fatal conditions, SUSPENDU eligibility and B2 not independently checked.')


if __name__ == '__main__':
    main()
