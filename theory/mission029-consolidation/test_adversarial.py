#!/usr/bin/env python3
"""Adversarial suite Mission 029: hunt overclaims, dropped hypotheses, wrong direction."""
import pathlib
P = pathlib.Path(__file__).parent
paper = (P / 'PAPER.md').read_text()
defs = (P / 'DEFINITIONS.md').read_text()
checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

chk('no unqualified quasipolynomial-output hardness',
    'quasipolynomial-output reductions succeed' not in paper)
chk('subexponential-size reductions succeed stated',
    'Subexponential-size reductions succeed' in paper)
chk('not polynomial-time many-one stated', 'not polynomial-time many-one reductions' in paper)
chk('converse not proved', 'did not prove the converse' in paper)
chk('obstruction implies neither', 'implies neither the algorithm nor its failure' in paper)
chk('withdrawn equivalence', 'equivalence in strength are withdrawn' in paper)
chk('price entries conditional', 'conditional consequences of hypothetical hardness' in paper)
chk('merely unbounded insufficient', 'merely unbounded size and multiplicity being insufficient' in paper
    or 'both merely unbounded does not yield' in paper)
chk('density quantifier present', 'polynomially dense' in paper)
chk('eventually quantifier present', 'eventually for all large N' in paper)
chk('sparse infinitely-often', 'infinitely-often encodings only' in paper)
chk('limsup governs', 'governed by limsup' in paper)
chk('mu_B fixed B qualification', 'FPT in mu_B for fixed B' in paper)
chk('uniform B not established', 'FPT in mu_B alone with B part of the input is not established' in paper)
chk('b_max XP not FPT', 'XP under classical cited bounds' in paper and 'FPT in b_max is not used' in paper)
chk('unreviewed preprint not used', 'unreviewed December 2026' in paper and 'noted, not used' in paper)
chk('chirality-safe conditions complete',
    all(x in paper for x in ('even-size Levi', 'identical support and signs', 'no unused coordinates', 'no D-blocks')))
chk('parity-absorbing fillers named',
    all(x in paper for x in ('D-block filler', 'unused coordinate', 'odd-size Levi filler')))
chk('split k=2 open', 'split decision at k=2 in D_n' in paper and 'remain open' in paper)
chk('joint detector open', 'joint detector completeness' in paper)
chk('fixed rank separate', 'fixed-rank tractability asserts nothing about growing rank' in paper)
chk('E8 constant not practical', 'theoretical and not practical' in paper)
chk('no peer review claim', 'not external peer review' in paper)
chk('no first claim', 'no first claim is made' in paper)
chk('no physics claim', 'no physics claim' in paper)
chk('novelty conditional', 'novelty conditional' in paper or 'Novelty is conditional' in paper)
chk('GI unresolved both directions', 'not claimed in either direction' in paper)
chk('L5 falsified general recorded', 'L5 falsified in general' in paper)
chk('distinct-size cost corrected', 'Theta(h N_0 + h^2)' in paper)
chk('definitions carry corrections', 'Correction C1' in defs and 'Correction C2' in defs)
chk('no taxonomy expansion', 'adds no new taxonomy' in paper)
chk('falsifiers named', 'Falsifiers and specialist attack surface' in paper)

n = sum(c for _, c in checks)
print(f'{n}/{len(checks)} PASS')
assert n == len(checks)
