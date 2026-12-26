"""Checks of the numbers, the examples and the Lean names in paper/halfspaces.tex and claims.md.
Not needed for the proof: floating point (numpy), about 10 seconds. Run: python3 check.py"""
import itertools
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

here = Path(__file__).resolve().parent
rng = np.random.default_rng(1)
pi, K2 = math.pi, 2 / math.pi
cube = {n: np.array(list(itertools.product([1, -1], repeat=n))) for n in range(1, 11)}


def law(c):
    """Law of a.x on -T..T for a Counter of positive integers."""
    d = np.ones(1)
    for v, m in c.items():
        for _ in range(m):
            e = np.zeros(len(d) + 2 * v)
            e[2 * v:] += d / 2
            e[:len(d)] += d / 2
            d = e
    return d


def weight(c):
    """(W, sum of fourth powers after normalization, probability of a tie) for a Counter of positive integers; sgn 0 = 0."""
    w = 0
    for v, m in c.items():
        d = law(c - Counter({v: 1}))
        T = len(d) // 2
        s = np.arange(-T, T + 1)
        w += m * (d @ (np.sign(s + v) - np.sign(s - v)) / 2) ** 2
    n2 = sum(m * v * v for v, m in c.items())
    return w, sum(m * v ** 4 for v, m in c.items()) / n2 ** 2, law(c)[sum(v * m for v, m in c.items())]


def near(y, odd):
    """Distance to the even integers (odd = 1) or to the odd integers (odd = 0): the function s of the paper."""
    return np.abs(y - 2 * np.round(y / 2)) if odd else np.abs(y - 2 * np.floor(y / 2) - 1)


def delta(w, odd):
    V = cube[len(w)] @ w
    s2 = (near(V, odd) ** 2).mean()
    if odd:
        return .5 - s2
    h = ((V * V + 1 - near(V, 0) ** 2) / 2).mean()
    return .5 - s2 + max(h - w @ w, 0) ** 2 / (w @ w)


# --- majority, Section 1 ----------------------------------------------------------------------------------------------
for n in range(1, 400):
    w, b, tie = weight(Counter({1: n})) if n < 60 else ((n * (math.comb(2 * (n // 2), n // 2) / 4 ** (n // 2)) ** 2), 1 / n, 0)
    p = math.comb(2 * (n // 2), n // 2) / 4 ** (n // 2)
    assert abs(w - n * p * p) < 1e-9
    assert (w > K2) if n % 2 else (w < K2)
    if n % 2:
        assert K2 + 1 / (pi * n) < w < K2 + 1 / (pi * (n - .5))

# --- the constants of the proofs --------------------------------------------------------------------------------------
y = np.linspace(-1, 1, 200001)
assert ((1 - np.cos(pi * y)) / 2 - np.sin(pi * y) ** 2 / 7 - y * y).min() > -1e-12  # (7.1)
y = np.linspace(-9, 9, 200001)
assert (np.abs(y) - 3 / 5 * y ** 2 + 4 / 125 * y ** 4).min() > -1e-12 and 3 / 10 - 12 / 125 >= 1 / 5
assert math.exp(-pi ** 2 / 4) < .0849 and .6 / 14 - .0849 / 2 >= .0004 and math.log(2.5) / 2 < .5
y = np.linspace(0, .5, 100001)
assert (1 - np.exp(-2 * y) - 1.2 * y).min() > -1e-12 and 1.2 / 14 - .15 / 2 > .01
assert pi ** 2 / 144 / 2 < .15 and .5 ** .5 / 27 ** .5 < .15
assert 3 * pi ** 2 / 16 > 1 and (.72 ** .5 - .5 ** .5) ** 2 <= 1 / 50 + 1e-12 and 1 / 8 - 1 / 50 > 1 / 10
y = np.linspace(1e-3, 1, 10001)
assert (np.log(np.cos(y)) + y ** 2 / 2 + y ** 4 / 12).max() < 1e-12 and (np.log(np.cos(y)) + y ** 2 / 2 + y ** 4 / 6).min() > -1e-12

# --- Example 7.2, Proposition 7.1 and Lemma 3.1 on random vectors -----------------------------------------------------
for t in np.linspace(.01, .5, 50):
    assert abs(delta(np.array([t, -t]), 0)) < 1e-12
low = Counter()
for _ in range(20000):
    n = int(rng.integers(1, 11))
    w = rng.uniform(0, .5, n) * rng.choice([.2, .5, 1.])
    m = rng.random(n)
    if rng.random() < .6:
        w = np.where(m < .4, .5 - rng.choice([0, .001, .02, .1]) * rng.random(n), np.where(m < .7, w, .001 * rng.random(n)))
    V, g = cube[n] @ w, w @ w
    h = np.abs(V) / g ** .5
    assert (h ** 3).mean() <= 2 * h.mean() + 1e-12 and (h * (h - 2 ** .5) ** 2).mean() <= 4 * (h.mean() - .5 ** .5) + 1e-12
    c1, c2, z = np.cos(pi * w).prod(), np.cos(2 * pi * w).prod(), np.sin(pi * w) ** 2
    x = np.minimum(z, 1 - z).sum()
    assert delta(w, 1) >= c1 / 2 + (1 - c2) / 14 - 1e-12
    if g >= .5:
        assert delta(w, 0) >= .5 - (near(V, 0) ** 2).mean() - 1e-12 >= (1 - c2) / 14 - c1 / 2 - 2e-12 >= min(.0004, .01 * x) - 3e-12
    elif g > 1e-6:
        H = np.abs(V) + sum(2 * np.maximum(np.abs(V) - j, 0) for j in (2, 4, 6))
        assert abs(delta(w, 0) - (H.mean() ** 2 / g - .5)) < 1e-9 and delta(w, 0) >= h.mean() ** 2 - .5 - 1e-9

# --- Proposition 6.1 (c): N (W / (2/pi) - 1) against (theta - 1)/6 + Delta(w), k = (1, ..., 1), N = n -------------------
Q = 60
for n, head in [(n, np.array(w)) for n in (400, 401) for w in ([.5, -.3], [.2, -.2, .1], [1 / 3, .25, -.25, .1], [-.4])]:
    c = Counter([Q] * (n - len(head)) + [round(Q * (1 + t)) for t in head])
    w, _, tie = weight(c)
    gain = n * (w / K2 - 1)
    assert gain >= delta(head, n % 2) - .02, (n, head, gain, delta(head, n % 2))

# --- numerical search, Section 10 -------------------------------------------------------------------------------------
best = 9
for _ in range(10000):
    n, q = int(rng.integers(20, 46)), int(rng.choice([12, 30]))
    k = np.ones(n, int)
    if rng.random() < .3:
        k[:int(rng.integers(1, 6))] = rng.integers(2, 4)
    w = np.zeros(n)
    j = int(rng.integers(2, n + 1))
    w[:j] = rng.choice([-1, 1], j) * rng.choice([.5, .25, 1 / 3, 1 / q], j if rng.random() < .5 else 1)
    if rng.random() < .5:
        w[-1] += 1 / q
    c = Counter(int(2 * max(v, 1)) for v in np.abs(np.round(q * (k + w)))) + Counter({1: 1})  # the coefficient 1 removes ties
    W, b, tie = weight(c)
    assert tie == 0 and W > K2
    best = min(best, (W - K2) / b)
print('smallest (W - 2/pi) / sum a_i^4 found: %.4f' % best)

# --- the text: the number above, and the Lean names -------------------------------------------------------------------
tex = (here / 'paper' / 'halfspaces.tex').read_text()
assert '$%.4f$' % best in tex
half = here / 'lean' / 'Half'
declared = {q.stem: set(re.findall(r"(?m)^(?:private |noncomputable )*(?:theorem|lemma|def|structure|abbrev) ([\w.']+)", q.read_text())) for q in half.glob('*.lean')}
count = 0
for row in (here / 'claims.md').read_text().splitlines():
    if not row.startswith('| ') or row.startswith('| Statement'):
        continue
    cells = re.split(r'(?<!\\)\|', row)[1:-1]
    names = re.findall(r"`([\w.']+)`", cells[1])
    files = [f.strip() for f in re.split('[,;]', cells[2])]
    assert names, row
    for n in names:
        assert any(n in declared[f] for f in files), (n, files)
        count += 1
for names, files in re.findall(r'(?m)^[^%\n]*& (\\texttt\{.*?) & (\\texttt\{.*?)\\\\', tex):
    for n in re.findall(r'\\texttt\{(.*?)\}', names):
        assert any(n.replace(r'\_', '_') in declared[f] for f in re.findall(r'\\texttt\{(.*?)\}', files)), n
        count += 1
print('Lean names found:', count)
print('all checks passed')
