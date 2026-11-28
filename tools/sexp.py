"""Minimal KiCad s-expression parser."""

import re

SEXP_TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|\(|\)|[^\s()]+')


def sexp_parse(text):
    toks = SEXP_TOKEN.findall(text)

    def build(i):
        out = []
        while i < len(toks):
            t = toks[i]
            if t == "(":
                sub, i = build(i + 1)
                out.append(sub)
            elif t == ")":
                return out, i + 1
            else:
                out.append(t)
                i += 1
        return out, i

    return build(0)[0][0]
