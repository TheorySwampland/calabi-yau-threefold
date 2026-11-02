# Semistability of the geometrically integral core cubic

Date: 2026-11-01. Status: a new geometric and arithmetic deduction, awaiting independent review. This note proves semistability; it does not assert the ten-variable rank bound or complete the localized cubic counting argument.

## Result

Let \(Z\) be an accessible canonical core, let \(V=N^1(Z)_{\mathbf Q}\), and write

\[
F(D)=D^3,\qquad C=\operatorname{Amp}(Z),\qquad K=\operatorname{Nef}(Z).
\]

Retain the established facts in [core-cubic-rank.md](core-cubic-rank.md): \(C\) is an entire connected component of \(\{F>0\}\), \(K=\overline C\) is pointed, and \(\partial K\) contains no nonzero rational point. Assume that \(F\) is geometrically irreducible.

**Theorem.** The cubic form \(F\) is semistable for the \(\operatorname{SL}(V)\)-action on cubic forms.

The proof excludes the previously remaining unstable case with a rational three-dimensional zero subspace. Its affine equation becomes a fibration by a **fixed definite ternary quadratic form**. Only finitely many finite places then need to be prescribed, and the Hasse–Minkowski theorem supplies rational points near the required real boundary component.

## Rational zero subspace

Fix a rational ample class \(H\), and let \(F(\cdot,\cdot,\cdot)\) denote the symmetric polarization, so that \(F(v)=F(v,v,v)\). Put

\[
Q_H(v)=F(H,v,v).
\]

**Lemma 1.** If \(v\in V\setminus\{0\}\) and \(F(v)=0\), then \(Q_H(v)<0\).

**Proof.** Otherwise replace \(v\) by \(-v\), if necessary, to make \(F(H,H,v)\ge0\). Then

\[
F(H+tv)=F(H)+3tF(H,H,v)+3t^2Q_H(v)>0\qquad(t\ge0).
\]

The whole path remains in the connected component \(C\). Taking the limit of \(t^{-1}(H+tv)\) puts the nonzero rational zero \(v\) on \(\partial K\), a contradiction. ∎

**Lemma 2.** A rational linear subspace \(W\subset V\) on which \(F\) vanishes identically has dimension at most three.

**Proof.** Lemma 1 makes \(Q_H|_W\) negative definite. More explicitly, it is negative on every nonzero rational vector; density first makes it negative semidefinite over \(\mathbf R\), and a nonzero kernel would have a rational vector because its matrix is rational.

Suppose \(\dim W\ge4\). The restriction to \(\mathbf QH\oplus W\) factors as

\[
F(tH+w)=t\bigl(F(H)t^2+3F(H,H,w)t+3Q_H(w)\bigr).
\tag{1}
\]

The quadratic factor is a nondegenerate rational form of signature \((1,\dim W)\). Meyer's theorem gives a nonzero rational zero \((t,w)\). Negative definiteness on \(W\) forces \(t\ne0\). Replace the vector by its negative to make \(t>0\). For fixed nonzero \(w\), the quadratic in (1) has one positive and one negative root. Thus \(t\) is its positive root, and

\[
F((t+s)H+w)>0\qquad(s>0).
\]

For large \(s\), the corresponding ray is near \(H\), hence in \(C\). The whole path stays in that component, so \(tH+w\in\partial K\), again a rational contradiction. ∎

Here Meyer is the usual consequence of the Hasse–Minkowski theorem and local isotropy in at least five variables. These are ordinary arithmetic inputs; for the local–global theorem see [Voight, *Quaternion Algebras*, Theorem 14.3.3](https://jvoight.github.io/quat-book.pdf).

## Weight reduction

Assume for contradiction that \(F\) is unstable. The rational Hilbert–Mumford theorem supplies a rational coordinate basis and rational weights such that every occurring cubic monomial has nonnegative weight and the sum of all variable weights is negative. Indeed, start with a rational destabilizing one-parameter subgroup of \(\operatorname{SL}(V)\), and subtract a common sufficiently small positive number from all weights. The rationality input is [Kempf, *Instability in invariant theory*, published Corollary 4.3](https://annals.math.princeton.edu/1978/108-2/p04); the accessible transcription of his original proof gives the needed statement as [Theorem 7(c)](https://arxiv.org/pdf/1807.02890v1#page=9). A rational \(\mathbf G_m\)-representation splits into rational weight spaces.

The negative-weight coordinate subspace is a zero subspace of \(F\). By Lemma 2 its dimension \(k\) is at most three. It is nonzero because the total weight is negative.

Write its negative weights as \(-a_1,\ldots,-a_k\), with \(0<a_1\le\cdots\le a_k\). The corresponding coordinate vector \(v_k\) is a rational zero. Since \(F(H,v_k,v_k)<0\), some monomial \(T v_k^2\) occurs. Its weight condition forces the weight \(b\) of \(T\) to satisfy \(b\ge2a_k\). If \(k\le2\), the sum of all weights is at least \(2a_k-\sum_i a_i\ge0\), a contradiction. Hence \(k=3\).

Let \(w_1,w_2,w_3\) be the negative-weight coordinates, and let \(z\) denote all remaining coordinates except \(T\). Their weights are nonnegative. If \(S\) is their sum, then

\[
S<a_1+a_2+a_3-b\le a_1+a_2-a_3\le a_1.
\tag{2}
\]

No monomial with two \(w\)-variables and one \(z\)-variable can occur: its weight is at most \(S-2a_1<0\). Therefore

\[
F(T,w,z)=Tq(w)+\sum_{i=1}^3w_iR_i(T,z)+G(T,z),
\tag{3}
\]

where \(q\) is quadratic, the \(R_i\) are quadratic, and \(G\) is cubic. On the zero subspace \(T=z=0\), the form \(Q_H\) is \(H_Tq/3\). Lemma 1 therefore makes \(q\) nondegenerate and definite. In discussing the zero locus, multiply (3) by \(-1\) if needed to make \(q\) positive definite.

## Fixed ternary fibration

Write \(q(w)=w^{\mathsf T}Aw\) with \(A\) a positive-definite rational matrix. On \(T=1\), completing the square by a rational change of variables gives

\[
q(u)=f(z),\qquad
u=w+\tfrac12A^{-1}R(1,z),\qquad
f(z)=\tfrac14R(1,z)^{\mathsf T}A^{-1}R(1,z)-G(1,z).
\tag{4}
\]

The polynomial \(f\) is not identically zero. If it were, the degree-four part would make the quadratic-in-\(z\) part of \(R(1,z)\) vanish, by positive definiteness of \(A^{-1}\). Consequently \(R(T,z)=T B(T,z)\) for a linear vector \(B\), and homogenization would give \(G(T,z)=T B(T,z)^{\mathsf T}A^{-1}B(T,z)/4\). Formula (3) would then have the factor \(T\), contradicting geometric irreducibility.

**Lemma 3.** Rational points of the hypersurface (3) are real-dense at every real point of its chart (4) with \(f(z)>0\).

**Proof.** Choose a finite set \(S\) of primes such that \(q\) is isotropic over \(\mathbf Q_p\) for every \(p\notin S\). Such an \(S\) exists: outside two and the finitely many coefficient and discriminant primes, reduction gives a nonsingular ternary quadratic form over \(\mathbf F_p\), which has a nonzero isotropic vector; Hensel lifting gives isotropy over \(\mathbf Q_p\). An isotropic nondegenerate ternary form contains a hyperbolic plane, so it represents every element of \(\mathbf Q_p\).

For every \(p\in S\), there is a \(\mathbf Q_p\)-point of (4) with \(f(z_p)\ne0\). To see this without imposing any global approximation assumption, choose a nonzero rational point \([0:w_0:0]\) on the projective plane \(T=z=0\). It is smooth on (3), because

\[
\partial_TF(0,w_0,0)=q(w_0)\ne0.
\tag{5}
\]

Its smooth \(\mathbf Q_p\)-neighborhood is Zariski dense in the geometrically integral hypersurface. It therefore meets the nonempty Zariski-open subset \(T\ne0,\ f\ne0\). This provides the required local affine point \((u_p,z_p)\).

Representation of a nonzero value by \(q\) persists in a sufficiently small \(p\)-adic neighborhood: at \(u_p\), some partial derivative of \(q\) is nonzero, so the implicit function theorem applies. Thus every base point sufficiently close to \(z_p\) gives a soluble fiber over \(\mathbf Q_p\).

Now fix the desired real point \((u_\infty,z_\infty)\), with \(f(z_\infty)>0\). Weak approximation on affine space chooses \(z\in\mathbf Q^{\dim z}\) simultaneously close to all \(z_p\), \(p\in S\), and to \(z_\infty\). In particular \(f(z)>0\). The rational quadratic form

\[
q(u)-f(z)s^2
\tag{6}
\]

is isotropic over every completion of \(\mathbf Q\): by construction at \(S\) and at the real place, and by universality of the fixed \(q\) at every other finite place. Hasse–Minkowski supplies a nonzero rational zero. Positive definiteness of \(q\) over \(\mathbf R\) forces \(s\ne0\), giving a rational point on the affine fiber \(q(u)=f(z)\).

This smooth quadric surface, now possessing a rational point, has rational points dense in its real locus. This follows directly by stereographic projection from that rational point; the resulting rational chart is dense, including near its omitted locus. Meanwhile

\[
u'_\infty=u_\infty\sqrt{f(z)/f(z_\infty)}
\]

is a real point on the chosen fiber and is close to \(u_\infty\). Choose a rational point of that fiber close to \(u'_\infty\), then reverse the rational translation in (4). This approximates the prescribed point of (3), proving the lemma. ∎

Only rational, rather than integral, representation is used. The finite set \(S\) depends on the fixed ternary form, not on the values \(f(z)\); no conjecture about prime values of a polynomial or fibration principle is being assumed.

## Completion of the proof

The boundary of the full-dimensional pointed convex cone \(K\) has real dimension \(\dim V-1\). Since \(F\) is geometrically irreducible in characteristic zero, its singular locus has dimension at most \(\dim V-2\). Hence the projectivized boundary contains a nonsingular real open patch of \(F=0\). A smooth real open patch of a geometrically integral hypersurface is Zariski dense, so this patch meets \(T\ne0\) and \(f\ne0\). In the coordinates (4), the latter condition means \(f>0\).

At a nonsingular boundary point, a sufficiently small local sheet of \(F=0\) lies entirely in the projectivized boundary: the positive local side is connected and belongs to the full component \(C\). Lemma 3 places a rational point on this same local sheet. Its rational representative, with the appropriate sign, is a nonzero point of \(\partial K\), contrary to the core condition. The assumed destabilization is therefore impossible. ∎

## Scope

This proof establishes GIT semistability of the geometrically integral core cubic. It uses the actual core cone to select the correct real component and does not replace that condition by existence of an arbitrary rational zero. Geometrically reducible cubics remain in the separately treated factor and field-norm sectors. No new bound for \(\rho(X)\), no rank-nine conclusion for cores, and no ample-volume bound is asserted here.
