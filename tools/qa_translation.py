#!/usr/bin/env python3
import re, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "src/main.tex").read_text(encoding="utf-8").splitlines()
FILES = [
    ("parts/ch01.tex", 113, 329), ("parts/ch02.tex", 330, 710),
    ("parts/ch03.tex", 711, 1096), ("parts/ch04a.tex", 1097, 1577),
    ("parts/ch04b.tex", 1578, 1814), ("parts/ch05.tex", 1815, 2131),
    ("parts/ch06a.tex", 2132, 2445), ("parts/ch06b.tex", 2446, 2690),
    ("parts/ch07.tex", 2691, 3166), ("parts/ch08.tex", 3167, 3447),
    ("parts/ch09.tex", 3448, 3683),
]

def strip_comments(s):
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in s.splitlines())

def math_fragments(s):
    s = strip_comments(s)
    out = []
    out += re.findall(r"(?<!\\)\\\((.*?)(?<!\\)\\\)", s, re.S)
    out += re.findall(r"(?<!\\)\\\[(.*?)(?<!\\)\\\]", s, re.S)
    for env in ["equation", "align", "align*", "gather", "gather*", "multline", "multline*"]:
        pat = r"\\begin\{" + re.escape(env) + r"\}(.*?)\\end\{" + re.escape(env) + r"\}"
        out += re.findall(pat, s, re.S)
    out += re.findall(r"(?<!\\)\$([^$]*?)(?<!\\)\$", s, re.S)
    return out

def math_signature(s):
    combined = "\n".join(math_fragments(s))
    prev = None
    while prev != combined:
        prev = combined
        combined = re.sub(r"\\text(?:up)?\{[^{}]*\}", "", combined)
    # remove pure spacing commands and punctuation
    combined = re.sub(r"\\(?:quad|qquad|,|;|:|!| )", "", combined)
    combined = re.sub(r"[,.;:，。；：、]", "", combined)
    return re.sub(r"\s+", "", combined)

def math_tokens(s):
    combined = "\n".join(math_fragments(s))
    prev = None
    while prev != combined:
        prev = combined
        combined = re.sub(r"\\text(?:up)?\{[^{}]*\}", "", combined)
    combined = re.sub(r"\\(?:quad|qquad|,|;|:|!| )", "", combined)
    toks = re.findall(r"\\[A-Za-z]+|\\[^A-Za-z]|[0-9]+|[A-Za-z]|[^\sA-Za-z0-9{}]", combined)
    drop = set(",.;:，。；：、")
    return [t for t in toks if t not in drop]

def labels(s):
    return re.findall(r"\\label\{([^{}]*)\}", s)

def refs(s):
    return re.findall(r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\{([^{}]*)\}", s)

def cites(s):
    out = []
    for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^{}]*)\}", s):
        for k in m.group(1).split(","):
            out.append(k.strip())
    return out

def envs(s):
    return re.findall(r"\\begin\{([^{}]*)\}", s), re.findall(r"\\end\{([^{}]*)\}", s)

def brace_balance(s):
    s = strip_comments(s)
    depth = 0
    for ch in s:
        if ch == "{": depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0: return False
    return depth == 0

def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i, a[max(0,i-60):i+100], b[max(0,i-60):i+100]
    if len(a) != len(b):
        i = min(len(a), len(b))
        return i, a[max(0,i-60):i+100], b[max(0,i-60):i+100]
    return None

def check_file(target, a, b):
    src = "\n".join(SRC[a-1:b])
    tgt = (ROOT / target).read_text(encoding="utf-8")
    problems = []
    if labels(src) != labels(tgt):
        problems.append(f"labels differ: src={len(labels(src))} tgt={len(labels(tgt))}; missing={set(labels(src))-set(labels(tgt))}, extra={set(labels(tgt))-set(labels(src))}")
    for name, fn in [("refs", refs), ("cites", cites)]:
        cs, ct = collections.Counter(fn(src)), collections.Counter(fn(tgt))
        if cs != ct:
            problems.append(f"{name} differ: missing={dict(cs-ct)}, extra={dict(ct-cs)}")
    bs, es = envs(src); bt, et = envs(tgt)
    if collections.Counter(bs) != collections.Counter(bt):
        problems.append(f"begin envs differ: {dict(collections.Counter(bs)-collections.Counter(bt))} / {dict(collections.Counter(bt)-collections.Counter(bs))}")
    if collections.Counter(es) != collections.Counter(et):
        problems.append(f"end envs differ: {dict(collections.Counter(es)-collections.Counter(et))} / {dict(collections.Counter(et)-collections.Counter(es))}")
    if bs != bt or es != et:
        problems.append("environment sequence differs")
    ct = collections.Counter(math_tokens(tgt)); cs = collections.Counter(math_tokens(src))
    if cs != ct:
        problems.append(f"NOTE math token multiset differs (prose variables / splitting): missing={dict(cs-ct)}, extra={dict(ct-cs)}")
    bs = [b for b in re.split(r"\n\s*\n", src.strip()) if b.strip()]
    bt = [b for b in re.split(r"\n\s*\n", tgt.strip()) if b.strip()]
    if len(bs) != len(bt):
        problems.append(f"paragraph block count differs: {len(bs)} -> {len(bt)}")
    # also check normalized connected signature; only report but may be reordering
    sig_s, sig_t = math_signature(src), math_signature(tgt)
    if sig_s != sig_t:
        d = first_diff(sig_s, sig_t)
        if d:
            i, aa, bb = d
            problems.append(f"NOTE math order/splitting differs at {i}: SRC={aa!r} TGT={bb!r}")
    if not brace_balance(tgt):
        problems.append("unbalanced braces")
    return problems

bad = 0
for target, a, b in FILES:
    p = ROOT / target
    if not p.exists():
        print(f"[MISSING] {target}")
        continue
    probs = check_file(target, a, b)
    hard = [x for x in probs if not x.startswith("NOTE")]
    print(f"[{'OK' if not hard else 'CHECK'}] {target}")
    for x in probs:
        print("   ", x)
    bad += len(hard)
print("TOTAL HARD PROBLEMS:", bad)
