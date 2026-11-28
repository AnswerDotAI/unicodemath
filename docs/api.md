---
title: API
description: Parse UnicodeMath and AsciiMath into a shared expression tree and emit LaTeX
module: unicodemath
---

`unicodemath` parses UnicodeMath (Word's linear equation format, UTN 28) and AsciiMath into a single `Node` tree, then emits LaTeX or feeds custom backends.

## Parsing

Call `parse` with `dialect='unicodemath'` (default) or `dialect='asciimath'`. Syntax errors raise `ParseError`.

```python
to_latex(parse('∀x>0 x^a x^b = x^(a+b)'))
# '\\forall x > 0(x^ax^b = x^{a+b})'

to_latex(parse('int_0^oo e^(-x) dx', dialect='asciimath'))
# '\\int_0^\\infty e^{-x}dx'
```

{{< doc parse >}}

Each `Node` stores `sym` (the source symbol), `kind` (`'atom'`, `'infix'`, `'chain'`, `'prefixop'`, `'around'`, `'matrix'`, and so on), `tex`, `bp`, and child nodes in `arg`, `arg2`, and `arg3`. Register additional input dialects by adding a tokenizer to `unicodemath.core.TOKENIZERS`.

{{< doc Node >}}

{{< doc ParseError >}}

## Emitting and inspecting

`to_latex` walks a parsed `Node` tree and emits LaTeX. `prefixform` formats a tree as compact `op(arg, ...)` text for inspecting precedence and grouping.

```python
prefixform(parse('|x+y| ≤ |x|+|y|'))
# '≤(|(+(x,y)),+(|(x),|(y)))'
```

{{< doc to_latex >}}

{{< doc prefixform >}}
