# Genus-one fibration across a small transition

Research date: 2026-10-14. The full new result in this note is pending independent review. This studies a possible invariant of later transitions, without reclassifying the initial Schoen block. A descended genus-one fibration survives smoothing by a theorem of Kollár. Arbitrary small transitions need not preserve any genus-one fibration: the explicit example below passes from a genus-one CICY with Hodge pair $(2,68)$ to a quintic with pair $(1,101)$. The numerical calculation is direct; no priority claim is made.

## Preservation criterion

Let

\[
X\xrightarrow{f}Z\rightsquigarrow Y
\tag{1}
\]

be a projective small transition from a smooth strict Calabi–Yau threefold, and let $p:X\to B$ be a genus-one fibration over a normal projective surface. A section is not required. Write $C_1,\ldots,C_N$ for the irreducible exceptional curves of $f$, allowing a face of arbitrary relative Picard rank.

**Proposition.** If $p(C_i)$ is a point for every $i$, then $p$ factors as

\[
X\xrightarrow{f}Z\xrightarrow{q}B,
\]

and every sufficiently small smoothing of $Z$ has a genus-one fibration deforming $q$. The pullback of an ample line bundle on $B$, after taking a positive power, extends to a relatively semiample line bundle over the smoothing. In particular, its restriction to each nearby smooth fiber is nef and semiample.

The factorization follows because $p$ is constant on the connected fibers of $f$, and $Z$ is normal. Its general fiber is the same smooth genus-one curve as that of $p$. The target $Z$ is terminal Gorenstein with $K_Z\cong\mathcal O_Z$, and rationality of its singularities gives

\[
H^2(Z,\mathcal O_Z)=H^2(X,\mathcal O_X)=0.
\]

The exact preservation theorem is [Kollár, *Deformations of elliptic Calabi–Yau manifolds*, Theorem 31, pp. 11–12](https://arxiv.org/pdf/1206.5721). His Definition 5 permits log terminal singularities and uses “elliptic” without requiring a section. The theorem's proof extends the pulled-back ample line bundle and proves relative base-point-freeness of a multiple. Thus it supplies the stated divisor-level conclusion, not only existence of some unrelated fibration. The “small” in that deformation theorem means a sufficiently small parameter neighborhood.

Consequently, in this setting there is no counterexample in which an actual genus-one fibration descends to $Z$ and is then lost merely because its divisor becomes non-nef or non-semiample in the smoothing. The issue is whether a suitable fibration descends through $f$.

## Numerical form

Let $F=\overline{\operatorname{NE}}(X/Z)$ be the exceptional face. A sufficient condition is a nef rational divisor $D$ on $X$ satisfying

\[
D^3=0,\qquad D^2\not\equiv0,\qquad D\cdot c_2(X)>0,
\qquad D\in F^\perp.
\tag{2}
\]

After clearing denominators, the first three conditions make a multiple of $D$ the pullback of an ample divisor under a genus-one fibration, by [Kollár, Corollary 11](https://arxiv.org/pdf/1206.5721). The final condition says that this fibration contracts all the $C_i$, so the proposition applies. If $D$ is already known to be semiample with numerical dimension two, the $c_2$ inequality is unnecessary.

Equivalently, suppose a nef Cartier divisor $L$ is already given on $Z$. The numerical conditions $L^3=0$, $L^2\not\equiv0$, and $L\cdot\operatorname{td}_2(Z)>0$ imply semiampleness and a genus-one fibration by [Kollár, Theorem 10](https://arxiv.org/pdf/1206.5721). Rational singularities give

\[
L\cdot\operatorname{td}_2(Z)=\frac{f^*L\cdot c_2(X)}{12}.
\tag{3}
\]

This follows either from his §24 or from Riemann–Roch and $Rf_*\mathcal O_X=\mathcal O_Z$. Theorem 31 then applies to the resulting actual fibration. Merely imposing nefness and numerical dimension two, with zero $c_2$ pairing and without known semiampleness, would invoke a further abundance assertion; that case is not settled here.

For the descended divisor the numerical data also agree across the transition. If $L_t$ denotes its smoothing extension, flatness and rationality give

\[
\chi(Y,\mathcal O_Y(mL_t))
=\chi(Z,\mathcal O_Z(mL))
=\chi(X,\mathcal O_X(mf^*L)).
\]

Comparing cubic and linear coefficients yields $L_t^3=(f^*L)^3$ and $L_t\cdot c_2(Y)=f^*L\cdot c_2(X)$. These numerical equalities alone are weaker than the relative semiampleness supplied above.

## Horizontal curve absorbed by the base

Strict verticality for the originally chosen map $p$ is stronger than necessary. Suppose there is a birational projective contraction $\beta:B\to B'$ such that each curve $p(C_i)$ is either a point or is contracted by $\beta$. Then $\beta p$ is still a genus-one fibration and is constant on every exceptional curve of $f$. It therefore survives (1).

A useful test is to seek a nef big semiample divisor $A$ on $B$ with

\[
A\cdot p_*C_i=0\quad\text{for every }i.
\tag{4}
\]

Its contraction is birational after Stein factorization, and $D=p^*A$ supplies a descended fibration divisor. When $B$ is a smooth del Pezzo surface, (4) holds precisely when the distinct nonconstant image curves among the $p(C_i)$ are contained in a set of mutually disjoint $(-1)$-curves. Indeed, a big nef divisor on a del Pezzo surface contracts exactly such a set, and their blowdown pulls back ample divisors satisfying (4).

For a smooth surface base more generally, a necessary condition is that the curve configuration contracted in (4) have negative-definite intersection matrix. A dimension estimate on the kernel of the equations (4) is insufficient: the kernel must meet the nef big cone. On a base of Picard rank one, any horizontal exceptional curve rules out (4).

This gives a test for later descendants with an available surface fibration. It does not assert that every later small face passes the test. After preliminary flops, the test must be applied to an actual nef fibration divisor on the model making the contraction. Flops of curves on which $D$ has degree zero preserve the morphism to the base; arbitrary flops need not leave the same divisor nef.

## Counterexample from a split quintic

Take a general complete intersection

\[
X=
\left[
\begin{array}{c|ccc}
\mathbf P^2&1&1&1\\
\mathbf P^4&1&1&3
\end{array}
\right]
\subset\mathbf P^2\times\mathbf P^4.
\tag{5}
\]

Let $U,V$ be the restrictions of the two hyperplane classes. Bertini and adjunction make $X$ a smooth strict Calabi–Yau threefold. The three defining divisors are ample, so iterated Lefschetz gives $\operatorname{Pic}(X)=\mathbf ZU\oplus\mathbf ZV$.

Projection $p:X\to\mathbf P^2$ has general fiber the complete intersection of two hyperplanes and a cubic in $\mathbf P^4$, hence a smooth plane cubic. This is a genus-one fibration. Its general fiber $G$ satisfies $U\cdot G=0$ and $V\cdot G=3$. In fact it has no rational section: the closure of a section would be a divisor of fiber degree one, whereas every divisor has fiber degree divisible by three.

Write the three equations as

\[
M(v)u=0,
\]

where $M$ is a $3\times3$ matrix whose first two rows have degree one in $v$ and whose last row has degree three. Projection to $\mathbf P^4$ maps $X$ onto the determinantal quintic

\[
Z=\{\det M=0\}\subset\mathbf P^4.
\tag{6}
\]

This is the $\mathbf P^2$-splitting of a quintic into degrees $1+1+3$ in the standard determinantal construction of [Anderson–Gao–Gray–Lee, *Fibrations in CICY Threefolds*, §2.1.1, equations (16)–(17)](https://arxiv.org/pdf/1708.07907). The relevant geometry can be checked directly as follows.

For general $M$, the rank-one locus is transverse and zero-dimensional, and the rank-zero locus is empty. With

\[
E=\mathcal O_{\mathbf P^4}(1)^{\oplus2}\oplus\mathcal O_{\mathbf P^4}(3),
\qquad c(E)=1+5V+7V^2+3V^3,
\]

the Porteous class of the rank-at-most-one locus of $\mathcal O^{\oplus3}\to E$ is

\[
c_2(E)^2-c_1(E)c_3(E)=(49-15)V^4=34V^4.
\tag{7}
\]

Transversality is available because the matrix entries vary independently in globally generated line bundles. Near a rank-one point, invertible row and column operations reduce the determinant equation to the determinant of a transverse $2\times2$ matrix. Thus the 34 points are ordinary double points. The kernel is one-dimensional at rank two and two-dimensional at rank one, so (5) resolves each node by a $\mathbf P^1$. The resulting map $f:X\to Z$ is projective and small, with 34 disjoint exceptional curves.

Each exceptional curve $C$ is a line in the $\mathbf P^2$ factor over a fixed point of $\mathbf P^4$, so

\[
U\cdot C=1,\qquad V\cdot C=0.
\tag{8}
\]

These degrees also prove that all exceptional curves span one numerical ray. A general linear perturbation of the quintic equation (6) smooths it to a smooth quintic $Q$. We therefore have a primitive projective small transition.

There is no alternative genus-one fibration divisor on this source that descends. Testing a nef divisor $aU+bV$ against $C$ and $G$ forces $a,b\geq0$, and both generators are nef, so

\[
\operatorname{Nef}(X)=\mathbf R_{\geq0}U+\mathbf R_{\geq0}V.
\]

The complete-intersection class is $(U+V)^2(U+3V)$. It gives

\[
U^3=0,\quad U^2V=3,\quad UV^2=7,\quad V^3=5,
\]

and therefore

\[
(aU+bV)^3=9a^2b+21ab^2+5b^3.
\tag{9}
\]

The only nonzero nef ray of cube zero is $\mathbf R_{>0}U$, and $U^2\not\equiv0$. Equation (8) prevents this unique genus-one ray from descending. Conversely, the descended nef ray is $\mathbf R_{>0}V$, whose cube is positive.

For completeness, adjunction gives

\[
c_2(X)=5UV+3V^2,\qquad e(X)=-132,
\]

so $h^{1,1}(X)=2$ and $h^{2,1}(X)=68$. Together with the usual quintic values, the transition is

\[
\boxed{(2,68)\longrightarrow(1,101),\qquad N=34,\quad r=1.}
\tag{10}
\]

A smooth quintic has Picard rank one, with every nonzero nef divisor ample and of positive cube. It has no genus-one fibration. Thus even a primitive, explicitly smoothable small contraction can destroy the source's only genus-one fibration; the exceptional curves need not be vertical or nonsmoothable. Allowing preliminary flops does not rescue a universal preservation statement, since this counterexample already requires none.

The obstruction is specific and checkable: for arbitrary later descendants one must prove the existence of a semiample numerical-dimension-two class in $\operatorname{Nef}(X)\cap F^\perp$, or another argument guaranteeing a genus-one fibration on the target. Genus-one fiberedness of the source by itself is insufficient.

## Birational nonexistence on the quintic

The smooth quintic $Q$ admits no rational genus-one fibration either. Here a rational genus-one fibration means a dominant rational map to a projective surface whose resolved general fiber is a connected smooth genus-one curve. Such a map on any projective variety birational to $Q$ would induce one on $Q$, so this also excludes rational genus-one fibrations on all projective birational Calabi–Yau models.

Indeed, resolve a putative map to obtain a projective genus-one fibration $\widetilde Q\to B$ with $\kappa(\widetilde Q)=\kappa(Q)=0$. [Grassi–Wen, *Higher Dimensional Elliptic Fibrations and Zariski Decompositions*, Theorem 26(1), p. 9](https://arxiv.org/pdf/1904.02779) produces a birationally equivalent genus-one fibration $Q'\to B'$ with $Q'$ a projective terminal minimal model. Their Definition 5 includes $\mathbf Q$-factoriality in “minimal model,” and their §2 definition of elliptic fibration requires no section. The theorem assumes existence and termination of klt flips in dimension $\dim\widetilde Q-1=2$, which is unconditional here. Birational modification of the base is allowed.

Both $Q$ and $Q'$ are projective $\mathbf Q$-factorial terminal varieties with nef canonical divisor. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), applied with zero boundary, factors their birational map into flops. But $\rho(Q)=1$ leaves no nontrivial projective small contraction from which a flop could start: every nonzero nef divisor is ample. Thus $Q'\cong Q$, contradicting the absence of a genus-one morphism on $Q$. No unresolved higher-dimensional minimal-model hypothesis enters this threefold argument.

Accordingly, (10) destroys even birational genus-one fiberedness. No reachability of its source (5), or of this transition, from the Schoen class under the allowed closure operations is known here. It is an obstruction to a universal preservation claim, not an established escape from that particular closure.
