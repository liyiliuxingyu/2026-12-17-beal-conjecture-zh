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

def fragments(s):
    s = strip_comments(s)
    out = []
    out += re.findall(r"\\\((.*?)\\\)", s, re.S)
    out += re.findall(r"\\\[(.*?)\\\]", s, re.S)
    for env in ["equation", "align", "align*", "gather", "gather*", "multline", "multline*"]:
        pat = r"\\begin\{" + re.escape(env) + r"\}(.*?)\\end\{" + re.escape(env) + r"\}"
        out += re.findall(pat, s, re.S)
    out += re.findall(r"(?<!\\)\$([^$]*?)(?<!\\)\$", s, re.S)
    return "<<".join(out).split("<<")

def tokens(s):
    import re as rr
    s = s
    # remove \text{...} / \textup{...} natural-language arguments (repeat for nested braces)
    prev = None
    while prev != s:
        prev = s
        s = rr.sub(r"\\text(?:up)?\{[^{}]*\}", "", s)
    s = rr.sub(r"\\(?:quad|qquad|,|;|:|!| )", "", s)
    s = rr.sub(r"\s+", "", s)
    s = rr.sub(r"[,.;:，。；：、]", "", s)
    return rr.findall(r"\\[A-Za-z]+|\\[^A-Za-z]|[0-9]+|[A-Za-z]|[^A-Za-z0-9\s{}]", s)

for f, a, b in FILES:
    p = ROOT / f
    if not p.exists():
        print("MISSING", f)
        continue
    src_text = "\n".join(SRC[a-1:b])
    tgt_text = p.read_text(encoding="utf-8")
    sf = fragments(src_text)
    tf = fragments(tgt_text)
    cs, ct = collections.Counter(tokens("\n".join(sf))), collections.Counter(tokens("\n".join(tf)))
    if cs == ct:
        print("OK", f)
    else:
        print("DIFF", f, "tokens", sum(cs.values()), "->", sum(ct.values()))
        print("  missing:", dict(cs - ct))
        print("  extra:  ", dict(ct - cs))
