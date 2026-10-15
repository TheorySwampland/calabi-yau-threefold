# An exact fourth parameter and a further component merger

Date: 2026-10-16. Status: an exact flat family over \(\mathbf Q[r,s,t,\rho]\), obtained by adding one tail to the certified [three-parameter family](flag-coupled-union-formal-departure.md). It merges two components on the zero-endpoint chart. The resulting generic fiber still has at least thirteen components and remains singular.

## Exact extension

Put \(L=A-x+y/2\). Keep every equation of the accepted polynomial family, and replace its zero tail at \(yB\) by

\[
\boxed{\ yB=\rho Lz_0.\ }
\tag{1}
\]

There are no other corrections. The infinitesimal direction \(r_0\) has character \((2,-1,1,0,-2)\); its standalone integration was already known. The new assertion is simultaneous integration with the full departure family, with no parameter relations.

The three new mixed pairs \(r_0\times\kappa_A\), \(r_0\times\eta\), and \(r_0\times\zeta_W\) first give zero raw mixed remainders. Their companions are zero, and none imposes a quadratic product equation. This calculation by itself does not establish the full extension.

For that extension, the [new family certificate](flag-coupled-union-r0-family-calculation.py) recursively follows all possible tail-reduction branches in the accepted full equations. It selects exactly sixteen overlapping critical pairs that can encounter the changed \(yB\) rule: thirteen directly and three indirectly. The other 6805 pairs never encounter it and have exactly the accepted reductions. Thus their previous verification is an input, not a repeated calculation.

The same dependency recursion proves that every selected reduction branch can insert \(\rho\) at most once. The first-order-in-\(\rho\) calculation is therefore already untruncated. All sixteen new remainders are zero. The accepted positive order extends by assigning \(\rho\) weight 62; the three new monomials have variable weight exactly 62 less than \(yB\). This proves termination and preserves the monic leading terms. Consequently the old standard monomials remain a basis over \(\mathbf Q[r,s,t,\rho]\), proving flatness and the unchanged graded Hilbert function.

## Eight components on the zero-endpoint chart

Over \(k=\mathbf Q(r,s,t,\rho)\), use the exact coordinates of the [zero-chart calculation](flag-coupled-union-zero-chart.md): \(z_0=1\), \(w=z_1/r\), \(h=rs\), and \(L=x(w-1)+y/2\). The triangular elimination formulas remain unchanged. Its core ideal \(I_{h,\rho}\) is obtained from the displayed ideal \(I_h\) there by replacing only \(yB\) with

\[
yB-\rho\bigl(x(w-1)+y/2\bigr).
\tag{2}
\]

Using the prime labels from that note, the new exact decomposition is

\[
I_{h,\rho}=P_1\cap P_2\cap P_3\cap P_4\cap P_5\cap P_7\cap P_8\cap P_{\mathrm{new}},
\tag{3}
\]

where

\[
P_{\mathrm{new}}=(u,a,c,C,E,\ y(B-\rho/2)-\rho x(w-1)).
\tag{4}
\]

The [new Macaulay2 calculation](flag-coupled-union-r0-chart-calculation.m2) verifies (3) and dimension three for each quotient. The seven retained ideals are the previously displayed primes; (4) is prime because its remaining equation is a nondegenerate irreducible quadratic form after translating \(w,B\). Thus the chart is reduced with exactly eight components.

The new component replaces the former components \(P_6,P_9\). At \(\rho=0\), its equation becomes \(yB=0\), the union of those two affine three-spaces. The hypersurface \(y(B-\rho/2)=\rho x(w-1)\) is flat over \(\mathbf Q(r,s,t)[\rho]\), for example by its monic leading term \(yB\). Thus this is an actual additional merger, not merely the disappearance of an equation on a chosen open set.

On the former crossing open \(x(w-1)L\ne0\), equation (2) has \(yB=\rho L\ne0\). This opens the transverse double locus identified previously. It does not smooth the whole new component: that component has an ordinary double point at

\[
x=y=0,\qquad w=1,\qquad B=\rho/2.
\tag{5}
\]

## Persistent singularities and global scope

The complete local chart at the new node has additional branches. On \(B\ne0\), direct elimination gives

\[
u=a=c=0,\qquad E=C^2/B,\qquad
 y(B-\rho/2)-\rho x(w-1)=yC=0.
\tag{6}
\]

Set \(D=B-\rho/2\), \(W=w-1\). Inverting \(D+\rho/2\), the remaining ideal has the exact decomposition

\[
(yD-\rho xW,\ yC)
=(C,yD-\rho xW)\cap(y,x)\cap(y,W).
\tag{7}
\]

All three components meet at \(x=W=y=D=C=0\). The first component has an ordinary double point there; the whole germ has three branches. Both (6) and (7), and the four-variable node Jacobian, were checked in the new chart calculation.

Other crossings also remain. On \(a(w-1)\ne0\), one still has \(B=C=E=0\), \(L=0\), and the ring is the previously computed \(ux=0\) chart. The extra tail (1) vanishes there. The original quadric node and two cone components retained in (3) also survive. Hence this extension is a specific component merger, not a smoothing of the entire threefold.

On the b-chart, \(z_0=0\), so the new tail (1) vanishes. The earlier exact trivialization and its five global branches remain unchanged. Since \(bz_0=0\) still holds, the eight components in (3) and those five b-open components have distinct global closures. Therefore the generic projective fiber has **at least thirteen irreducible components** and is singular. The earlier smooth quartic \(S(1,1,2)\) quotient is unchanged, because its defining ideal already kills \(B\) and \(z_0\).

## Reproduction and scope

The portable calculations are:

* [Three new mixed pairs](flag-coupled-union-r0-mixed-calculation.py).
* [Exact extension using only sixteen affected critical pairs](flag-coupled-union-r0-family-calculation.py).
* [New eight-prime chart and three-branch local germ](flag-coupled-union-r0-chart-calculation.m2).

The family and zero-chart Python helpers construct the accepted old tails by importing the frozen closed-form family module and calling its definitions. They do not require an untracked temporary lift file and do not execute its previous all-pair certificate.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-r0-family-calculation.py
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-r0-chart-calculation.m2
~~~

The new computations passed. Their records are <code>temp/section-ring/coupled-union-r0-mixed.json</code>, <code>coupled-union-r0-family.json</code>, and <code>coupled-union-r0-chart-result.txt</code>. Input-plumbing changes were syntax-checked without repeating the passed numerical work. No additional higher-order search is part of this result.

## Thirty-fourth-batch continuation

The [R1 extension](flag-coupled-union-r1-extension.md) is formally trivial at the triple germ. Its [complete local T1 presentation](flag-coupled-union-triple-germ.md) instead displays actual affine smoothings, including one with zero constant terms; testing constant coefficients therefore cannot decide smoothing. A new [free five-parameter chi family](flag-coupled-union-chi-family.md), starting with \(xz_1\mapsto Ez_0\), integrates a nonzero T1 class at the four-parameter fiber and merges two of its branches. Its exact relative critical-pair certificate checks 850 newly affected pairs. The whole fiber still has at least seven components, and another crossing persists. The [sparse ambient opening tests](flag-coupled-union-generic-opening.md) are inconclusive; they neither give a global smoothing nor prove that the local smoothing directions are obstructed.
