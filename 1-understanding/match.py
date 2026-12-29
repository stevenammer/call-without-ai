import re, json, zlib, sys, numpy as np
K = ["accepts","puts_it_off","needs_to_ask_partner","too_expensive","asks_price","dates_problem","doesnt_trust_it","asks_about_terms","brushes_off","stop_calling_me","wants_a_person","off_topic"]
D = 1 << 18
def norm(t): return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9$%' ?]", " ", t.lower().replace("’", "'").replace("?", " ? "))).strip()
def feats(t, char=True, last=True):
    n = norm(t); w = n.split(); f = {f"w {x}" for x in w} | {f"b {a} {b}" for a, b in zip(w, w[1:])} | {f"t {a} {b} {c}" for a, b, c in zip(w, w[1:], w[2:])} | {f"s {a} * {c}" for a, c in zip(w, w[2:])}
    if char:
        for x in w:
            y = f"_{x}_"; f |= {f"c {y[i:i+k]}" for k in (3, 4, 5) for i in range(len(y) - k + 1)}
    if last: f |= {f"L {x}" for x in w[-8:]} | {f"LB {a} {b}" for a, b in zip(w[-9:], w[-8:])}
    return sorted(f)
def rows(p): return [json.loads(l) for l in open(p) if l.strip()]
class Matcher:
    """Many-way logistic regression on hashed pieces of words. Plain arithmetic: look up, add, pick the biggest."""
    def __init__(s, l2=1e-5, char=True, last=True, epochs=30, seed=0): s.a = dict(char=char, last=last); s.l2, s.ep, s.seed = l2, epochs, seed
    def ix(s, t): f = feats(t, **s.a); i = np.unique(np.array([zlib.crc32(x.encode()) % D for x in f], dtype=np.int64)); return i, 1 / np.sqrt(max(1, len(i)))
    def fit(s, T, Y):
        rng = np.random.default_rng(s.seed); X = [s.ix(t) for t in T]; y = np.array([K.index(v) for v in Y]); s.W = np.zeros((D, len(K)), np.float32); G = np.full((D, len(K)), 1e-6, np.float32); s.b = np.zeros(len(K)); 
        for e in range(s.ep):
            for j in rng.permutation(len(X)):
                i, v = X[j]; z = s.W[i].sum(0) * v + s.b; p = np.exp(z - z.max()); p /= p.sum(); g = p; g[y[j]] -= 1; gi = np.outer(np.full(len(i), v), g).astype(np.float32) + s.l2 * len(X) * 0.01 * s.W[i]
                G[i] += gi * gi; s.W[i] -= 0.35 * gi / np.sqrt(G[i]); s.b -= 0.02 * g
        return s
    def prob(s, t): i, v = s.ix(t); z = s.W[i].sum(0) * v + s.b; p = np.exp(z - z.max()); return p / p.sum()
    def say(s, t): p = s.prob(t); return K[int(p.argmax())], float(p.max())
def right(r, m): return m == r["meaning"] or m == r.get("also")
