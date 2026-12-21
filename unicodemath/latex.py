r"""Emit LaTeX from a parsed linear-math `Node` tree, matching Peter Jipsen's reference converter byte-for-byte.

```{python}
from unicodemath import parse

assert to_latex(parse('∀x>0 x^a x^b = x^(a+b)')) == r'\forall x > 0(x^ax^b = x^{a+b})'
assert to_latex(parse('int_0^oo e^(-x) dx', dialect='asciimath')) == r'\int_0^\infty e^{-x}dx'
```
"""
# - order: 2
# - title: LaTeX emission

from .core import Node

__all__ = ['to_latex']


def to_latex(
    t: Node, # Parsed expression tree from `unicodemath.core.parse`
) -> str:      # Rendered LaTeX string
    "Emit a parsed `Node` tree as LaTeX."
    return _emit[t.kind](t)

def _wrap(sub, t, brace=False):
    st = to_latex(sub)
    if sub.bp > t.bp or not sub.arg: return st
    if sub.sym == t.sym and isinstance(t.arg, list) and len(t.arg) == 1: return st
    if brace: return '{' + st + '}'
    return st if st.startswith('[') else '(' + st + ')'

def _isalpha(c): return 'a' <= c <= 'z' or 'A' <= c <= 'Z'

def _atom(t):
    if t.tex: return t.tex + ' ' if t.tex[0] == '\\' else t.tex
    if t.sym[0] == '\\': return t.sym + ' '
    return '\\' + t.sym if len(t.sym) > 1 and _isalpha(t.sym[0]) else t.sym

def _funcapp(t):
    st = _wrap(t.arg, t)
    fl = st[:1] in ('(', '[')
    return t.tex + ('' if fl else '(') + st + ('' if fl else ')')

def _operator(t):
    if t.sym == ',': return t.tex
    if t.kind != 'infix' and t.bp < 50: return f' {t.tex} '
    return t.tex + (' ' if t.tex.startswith('\\') else '')

def _infix(t): return _wrap(t.arg, t) + _operator(t) + _wrap(t.arg2, t, t.sym in ('^', '_'))

def _chain(t):
    if not t.arg: return t.tex
    if t.sym != '\\,': return _operator(t).join(_wrap(x, t) for x in t.arg)
    sep = ' ' if t.kind == 'abschain' else ''
    st = _wrap(t.arg[0], t)
    for i, x in enumerate(t.arg[1:], 1):
        if i == len(t.arg)-1 and x.arg3 is not None: st += ' ' + to_latex(x)
        else: st += sep + _wrap(x, t)
    return st

def _absr(t): return '|' + to_latex(t.arg) + '|'
def _postfix(t): return _wrap(t.arg, t) + t.tex
def _prefix(t): return t.tex + ' ' + _wrap(t.arg, t)
def _minus(t): return t.tex + _wrap(t.arg, t)

def _prefixop(t):
    return (t.tex + ('_' + _wrap(t.arg, t, True) if t.arg is not None else '')
        + ('^' + _wrap(t.arg2, t, True) if t.arg2 is not None else ' ') + _wrap(t.arg3, t))

def _around(t): return t.tex + to_latex(t.arg) + t.entry.texr

def _quant(t):
    nxt = t.arg2.sym in ('∀', '∃')
    return t.tex + ' ' + to_latex(t.arg) + ('' if nxt else '(') + to_latex(t.arg2) + ('' if nxt else ')')

def _setb(t):
    if t.arg2 is not None: return '\\{' + to_latex(t.arg) + ' \\mid ' + to_latex(t.arg2) + '\\}'
    return '\\{' + ', '.join(to_latex(x) for x in t.arg) + '\\}'

def _sqrt(t): return '\\sqrt' + ('[' + to_latex(t.arg2) + ']' if t.arg2 is not None else '') + '{' + to_latex(t.arg) + '}'

def _bracket(t): return '[' + to_latex(t.arg) + ']'

def _frac(t): return '\\frac{' + to_latex(t.arg) + '}{' + to_latex(t.arg2) + '}'
def _root(t): return '\\sqrt[' + to_latex(t.arg) + ']{' + to_latex(t.arg2) + '}'
def _stackrel(t): return '\\stackrel{' + to_latex(t.arg) + '}{' + to_latex(t.arg2) + '}'
def _mrow(t): return '&'.join(to_latex(x) for x in t.arg)
def _matrix(t): return '\\begin{' + t.tex + '}' + '\\\\'.join(to_latex(r) for r in t.arg) + '\\end{' + t.tex + '}'
def _amlist(t): return '[' + ','.join(to_latex(x) for x in t.arg) + ']'

_emit = dict(atom=_atom, funcapp=_funcapp, infix=_infix, infixr=_infix, chain=_chain, abschain=_chain, absr=_absr, postfix=_postfix, prefix=_prefix,
    minus=_minus, prefixop=_prefixop, around=_around, quant=_quant, setb=_setb, sqrt=_sqrt, bracket=_bracket, frac=_frac, root=_root,
    stackrel=_stackrel, mrow=_mrow, matrix=_matrix, amlist=_amlist)

