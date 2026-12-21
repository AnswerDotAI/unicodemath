"""AsciiMath dialect: a longest-match tokenizer aliasing AsciiMath names onto the shared symbol table.

Symbol facts follow the published syntax list at asciimath.org. Registering here adds 'asciimath' to `TOKENIZERS`, so `parse(src, dialect='asciimath')` works once this module loads."""

import re
from .core import TOKENIZERS, _lexer

__all__ = []

_AM = {'*':'⋅', '**':'*', '//':'/', '/':'⁄', 'xx':'×', '-:':'÷', '@':'∘', 'o+':'⊕', 'o.':'⊙', 'ox':'⊗', 'sum':'∑', 'prod':'∏', '^^':'∧', '^^^':'⋀',
    'vv':'∨', 'vvv':'⋁', 'nn':'∩', 'nnn':'⋂', 'uu':'∪', 'uuu':'⋃', '+-':'±', 'setminus':'∖', '!=':'≠', '<=':'≤', '>=':'≥', '-<':'≺', '>-':'≻',
    'in':'∈', '!in':'∉', 'sub':'⊂', 'sup':'⊃', 'sube':'⊆', 'supe':'⊇', '-=':'≡', '~=':'≅', '~~':'≈', 'prop':'∝', 'not':'¬', '=>':'⟹', 'iff':'⟺',
    'AA':'∀', 'EE':'∃', '_|_':'⊥', 'TT':'⊤', '|--':'⊢', '|==':'⊨', 'oo':'∞', 'int':'∫', 'oint':'∮', 'del':'∂', 'grad':'∇', 'O/':'∅', 'aleph':'ℵ',
    '/_':'∠', 'cdots':'⋯', 'vdots':'⋮', 'ddots':'⋱', '...':'…', 'NN':'ℕ', 'ZZ':'ℤ', 'QQ':'ℚ', 'RR':'ℝ', 'CC':'ℂ', '->':'→', 'to':'→', '|->':'↦',
    'uarr':'↑', 'darr':'↓', 'larr':'←', 'harr':'↔', 'rarr':'→', 'rArr':'⇒', 'lArr':'⇐', 'hArr':'⇔', '(:':'⟨', ':)':'⟩', '|__':'⌊', '__|':'⌋',
    '|~':'⌈', '~|':'⌉', 'alpha':'α', 'beta':'β', 'gamma':'γ', 'Gamma':'Γ', 'delta':'δ', 'Delta':'Δ', 'epsilon':'ϵ', 'varepsilon':'ɛ', 'zeta':'ζ',
    'eta':'η', 'theta':'θ', 'vartheta':'ϑ', 'Theta':'Θ', 'iota':'ι', 'kappa':'κ', 'lambda':'λ', 'Lambda':'Λ', 'mu':'μ', 'nu':'ν', 'xi':'ξ',
    'Xi':'Ξ', 'pi':'π', 'Pi':'Π', 'rho':'ρ', 'sigma':'σ', 'Sigma':'Σ', 'tau':'τ', 'upsilon':'υ', 'phi':'ϕ', 'varphi':'φ', 'Phi':'Φ', 'chi':'χ',
    'psi':'ψ', 'Psi':'Ψ', 'omega':'ω', 'Omega':'Ω', 'sqrt':'√'}
_AM |= {k:k for k in 'and or frac root stackrel lim sin cos tan cot sec csc ln log det gcd lcm mod div'.split()}
_ascii = _lexer('|'.join(map(re.escape, sorted(_AM, key=len, reverse=True))))

def _am_tokenize(s): return [(m.lastgroup, _AM.get(m[0], m[0])) for m in _ascii(s)]

TOKENIZERS['asciimath'] = _am_tokenize
