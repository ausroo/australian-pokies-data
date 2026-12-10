#!/usr/bin/env python3
"""Recompute every figure in README.md "Findings" from the three CSVs, and check the
SHA256SUMS file and datapackage.json against the files. Exit 1 on any mismatch.

Run from the repository root:  python3 check_findings.py
"""
import csv, hashlib, json, statistics, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
fails = []


def rows(name):
    with open(ROOT / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def expect(label, got, want):
    ok = got == want
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {got!r}" + ('' if ok else f" (README says {want!r})"))
    if not ok:
        fails.append(label)


# 1. Welcome-bonus terms
t = rows('australian-pokies-bonus-terms.csv')
expect('bonus-terms sites', len(t), 20)
expect('multiple printed, base unstated', sum(r['turnover_basis'] == 'unstated' for r in t), 12)
expect('bets on a named base', sum(r['turnover_basis'] == 'named-base' for r in t), 1)
three = [r for r in t if r['turnover_multiplier'] == '3']
expect('sites using 3x', len(three), 9)
expect('rules behind 3x', len({r['turnover_basis'] for r in three}), 3)

# 2. Sign-up credit
s = [r for r in rows('australian-pokies-sign-up-credit.csv') if r['captured'] == 'true']
expect('sign-up offers read', len(s), 19)
caps = [float(r['max_cash_out_aud']) for r in s]
expect('lowest cap (A$)', min(caps), 10.0)
expect('highest cap (A$)', max(caps), 30.0)
expect('median cap (A$)', statistics.median(caps), 21.0)
expect('cash-out put back as deposit', sum(r['cash_out_becomes_deposit'] == 'true' for r in s), 8)

# 3. Payments and studios
p = [r for r in rows('australian-pokies-payments-studios.csv') if r['read_status'] == 'read']
expect('sites readable', len(p), 18)
expect('PayPal listed', sum(r['paypal_listed'] == 'true' for r in p), 0)
expect('Aristocrat listed', sum(r['aristocrat_listed'] == 'true' for r in p), 0)
expect('JILI listed', sum(r['jili_listed'] == 'true' for r in p), 18)
expect('Mega888 listed', sum(r['mega888_listed'] == 'true' for r in p), 18)

# Checksums
for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split(None, 1)
    expect(f'sha256 {name}', hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, True)

# datapackage.json fields = CSV headers, in order
pkg = json.loads((ROOT / 'datapackage.json').read_text())
for res in pkg['resources']:
    with open(ROOT / res['path'], newline='', encoding='utf-8') as f:
        header = next(csv.reader(f))
    expect(f"schema fields {res['path']}", [fl['name'] for fl in res['schema']['fields']], header)

print('\nALL OK' if not fails else f'\n{len(fails)} FAILED')
sys.exit(1 if fails else 0)
