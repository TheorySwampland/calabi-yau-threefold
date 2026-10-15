# An interior continuation preserving the three-branch germ

Date: 2026-10-16. Status: an exact flat family over \(\mathbf Q[r,s,t,\rho,\sigma]\), extending the accepted [four-parameter family](flag-coupled-union-r0-family.md). Its new parameter does not open the three-branch germ where \(\rho+\sigma r\ne0\). The calculation also determines a mixed correction within the specified one-head ansatz; it does not classify arbitrary other-head companions.

## Exact continuation

Put \(L=A-x+y/2\). Keep all equations of the accepted four-parameter family except the tail at \(yB\), which becomes

\[
\boxed{\quad yB=\rho Lz_0+\sigma\bigl((A+y/2)z_1-rAz_0\bigr).\quad}
\tag{1}
\]

The existing equation \(xz_1=rAz_0\) identifies the second summand with \(\sigma Lz_1\). At the central parameter origin its first-order class is the accepted negative-\(E\) direction \(R_1\).

The [new calculation](flag-coupled-union-r1-extension-calculation.py) starts with the more general tail

\[
yB=\rho Lz_0+\sigma\bigl((A+y/2)z_1-k rAz_0\bigr),
\tag{2}
\]

leaving every other head unchanged. A recursive dependency calculation selects exactly sixteen critical pairs that can encounter a new \(\sigma\)-term: thirteen directly and three indirectly. The other 6805 pairs retain their accepted reductions. Every possible selected reduction branch contains at most one \(\sigma\)-insertion, so this calculation is untruncated.

For (2), the output consists of eighteen nonzero parameter-monomial terms, paired into nine coefficients proportional to \((1-k)r\sigma\). One explicit remainder, from the critical pair \((uy,yB)\), is

\[
(1-k)r\sigma\,uxz_0.
\tag{3}
\]

The monomial \(uxz_0\) is a standard monomial. Thus a free continuation in this particular ansatz forces \(k=1\). At \(k=1\), all sixteen selected remainders vanish exactly. There is no remaining parameter relation.

The accepted positive reduction order extends by giving \(\sigma\) weight 61. The original parameters \(r,s,t\) have weight 1 and \(\rho\) has weight 62; each new term has the same total weight as its head. Noncentral insertions lower variable weight, and central insertions decrease the accepted central order. Hence reduction terminates. The leading monomials remain monic and unchanged, so the accepted standard monomials form a basis over \(\mathbf Q[r,s,t,\rho,\sigma]\). This proves flatness and preservation of the graded Hilbert function.

The conclusion about \(k\) is limited to (2). Extra corrections at other heads could change its compatibility problem; their uniqueness or exclusion is not asserted.

## The actual local germ

On \(z_0=1\), use \(w=z_1/r\) and \(A=xw\). The new relation is

\[
yB=F(w)\left(x(w-1)+\frac y2\right),
\qquad F(w)=\rho+\sigma r w.
\tag{4}
\]

The equations used in the previous \(B\)-unit elimination are unchanged: they give \(u=a=c=0\), \(E=C^2/B\), and \(yC=0\). Where \(F(w)\) is invertible, the remaining equations are equivalent to

\[
y\left(B-\frac{F(w)}2\right)-F(w)x(w-1)=0,
\qquad yC=0.
\tag{5}
\]

For example, the additional relation \(x(w-1)C=0\) follows from (5), and its \(E\)-analogue follows after substituting \(E=C^2/B\). Thus no attachment equation is discarded in this presentation.

Put

\[
W=w-1,\qquad D=B-\frac{F(w)}2,\qquad X=F(w)x.
\tag{6}
\]

This is an invertible local coordinate change wherever \(F(w)\ne0\). At the section

\[
x=y=C=0,\qquad w=1,\qquad B=\frac{\rho+\sigma r}{2},
\tag{7}
\]

the condition \(\rho+\sigma r\ne0\) also ensures \(B\ne0\). The completed local ring becomes

\[
\frac{k[[X,W,y,D,C]]}{(yD-XW,\ yC)}.
\tag{8}
\]

Its three minimal primes are

\[
(C,yD-XW),\qquad (y,X),\qquad (y,W).
\tag{9}
\]

They meet at the displayed section, and the first component has an ordinary double point. Therefore this exact interior continuation preserves the same singular local type on the stated parameter open. On \(\rho+\sigma r=0\), section (7) leaves the \(B\)-unit chart; the coordinate argument makes no claim about its replacement there.

## Scope and reproduction

This gives a new global continuation and explains why its tempting \(x\)-linear contribution does not smooth the node: compatibility supplies the term \(-\sigma rAz_0\), which turns the correction into \(\sigma Lz_1\). A genuinely different opening must change the attachment equation \(yC=0\) or produce a quadric deformation that survives local coordinate changes. Such an opening is not supplied by (1).

The new computation passed. Its original output is retained as <code>temp/section-ring/coupled-union-r1-extension.json</code>. The portable helper imports only definitions from the frozen family modules; it does not execute their old certificates. Promotion received a syntax check without repeating the numerical calculation.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-r1-extension-calculation.py
~~~
