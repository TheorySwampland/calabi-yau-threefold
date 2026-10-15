# Explicit defect bound in the semistable branch

Scope comparison: [Serre target budget](serre-target-budget.md) already bounds the punctual defect at fixed very ample Chern pairing without semistability, using a global Euler lower bound. The argument here is independent of that Euler theorem and is not a stronger fixed-Chern numerical bound. [The determinant–Ext synthesis](determinant-defect-ext-length.md) combines the accepted estimate with the new local comparison to bound both nonfree corrections unconditionally in the full residual.

## Result

Keep the smooth simply connected residual setting of [Foliation destabilizer and a curve budget](foliation-boundary-hn-budget.md). Write \(F=T_{\mathcal F}\), \(n=c_1(N)\), and fix an integral ample divisor \(H\). The Chern-class orientation throughout is \(c_1(F)=-n\) and \(c_1(E)=+n\) for \(E=F^*\); the positive parameter \(a\) below belongs to \(E\). Suppose that \(F\) is slope-semistable for

\[
\alpha_\varepsilon=(n+\varepsilon H)H
\]

for every sufficiently small positive rational \(\varepsilon\). Put

\[
v_0=H^3,\quad a_0=nH^2,\quad
k_0=c_2(F)H,\quad c_0=c_2(X)H.
\]

The following explicit procedure bounds \(\lambda=c_3(F)\), without using a global Euler-characteristic bound.

First set

\[
t=\left\lfloor\frac{a_0}{4}\right\rfloor+1,\qquad
L=8(H+tN),
\]

and define

\[
v=L^3=512(v_0+3ta_0),\quad
a=nL^2=64a_0,\quad
k=c_2(F)L=8k_0,\quad c=c_2(X)L=8c_0.
\tag{1}
\]

Then \(L\) is very ample and \(F\), hence \(E=F^*\), is slope-\(L\)-semistable. Define integers

\[
\begin{aligned}
q&=2+\left\lceil\frac{k}{v}\right\rceil,\\
D&=\left\lceil\frac a2+k+qv\right\rceil,\\
J&=k+qa+q^2v+\left\lceil\frac{D^2}{v}\right\rceil,\\
u&=\max\{3D+2,\ J+D+3-2q,\ 0\},\\
r&=q+u.
\end{aligned}
\tag{2}
\]

There is a nonzero section of \(F^*(rL)\), and

\[
\boxed{
\lambda\le
4v\binom{r+\frac{a}{2v}+\frac72}{3}
-\frac{2v}{3}r^3-ar^2
-\left(\frac c3-2k\right)r.
}
\tag{3}
\]

The binomial is the polynomial \(x(x-1)(x-2)/6\). Thus (1)–(3) are an explicit bound in the original four numbers \(v_0,a_0,k_0,c_0\). Since \(\lambda\) is even, the right side may be rounded down to the nearest even integer.

This is a complete deduction, pending independent review. The bound is deliberately coarse. Its purpose is to provide an effective argument that retains possible divisorial zeros of sections and uses only slope semistability. No assertion of Gieseker semistability is made.

## A uniform polarization threshold

The completed destabilizer lemma states that, for every \(0<\varepsilon<2/a_0\), any destabilizing saturated line \(A\subset F\) satisfies

\[
c_1(A)nH=0.
\]

Its destabilizing inequality is then exactly

\[
c_1(A)H^2>-\frac{a_0}{2},
\]

which is independent of \(\varepsilon\). Such a line would destabilize for every sufficiently small positive parameter, contrary to the hypothesis. Therefore \(F\) is semistable for the entire interval \(0<\varepsilon<2/a_0\).

Since \(n^2=0\),

\[
(H+tN)^2=2t\left(nH+\frac{H^2}{2t}\right).
\]

Our choice \(t>a_0/4\) places \(1/(2t)\) in that interval. Multiplication of the curve polarization by a positive scalar does not change slope semistability. Thus \(F\) is semistable for \(H+tN\), and also for \(L=8(H+tN)\).

The uniform very-ampleness theorem is [Gallego–Purnaprajna, Part 2, Corollary 1.10, PDF p. 38](https://arxiv.org/pdf/alg-geom/9703036#page=38), already used in [Serre target budget](serre-target-budget.md). The identities in (1) use \(n^2=nc_2(F)=nc_2(X)=0\).

## Surface restriction slope

In this and the following sections, work with the very ample \(L\) and the numbers \(v,a,k,c\) of (1). A general smooth \(S\in|L|\) avoids the finite nonfree locus of \(E\). Write \(h=L|_S\); then

\[
K_S=h,\qquad h^2=v.
\]

We first prove

\[
\mu_{\max,h}(E|_S)\le\frac a2+k,\qquad
\mu_{\max,h}(E^*|_S)\le-\frac a2+k.
\tag{4}
\]

Slopes here are unnormalized intersection degrees.

For the first inequality, let \(A\subset E|_S\) be a saturated line subsheaf of degree \(b=c_1(A)h\), and let \(Q=(E|_S)/A\). Form the elementary transform

\[
G=\ker(E\longrightarrow i_*Q).
\]

It is torsion-free of rank two, contains \(E(-L)\), and is contained in \(E\). Consequently

\[
\mu_{\max,L}(G)\le\frac a2,\qquad
\mu_L(G)=\frac a2-\frac v2.
\]

If \(G\) is semistable, Bogomolov gives \(\Delta(G)L\ge0\). Otherwise its maximal destabilizing line has slope at most \(a/2\). The rank-two discriminant identity and ample Hodge index give

\[
\Delta(G)L
\ge-\frac4v\bigl(\mu_{\max,L}(G)-\mu_L(G)\bigr)^2
\ge-v.
\]

Here the rank-one torsion-free quotient contributes a nonnegative effective second-Chern term. The needed characteristic-zero Bogomolov inequality is [Langer, Theorem 3.13](https://arxiv.org/pdf/2107.03125v2#page=8).

A direct Chern-character calculation of the elementary transform gives

\[
\Delta(G)L=4k-v-4\left(b-\frac a2\right).
\]

Combining the last two displays proves \(b\le a/2+k\). Applying the same argument to the semistable dual \(E^*\), whose discriminant pairing is also \(4k\), proves the second inequality in (4).

## A surface section with its divisor retained

By Serre duality and (4),

\[
H^2(S,E|_S(qh))
\simeq H^0(S,E^*|_S((1-q)h))^*=0,
\]

because \(-a/2+k+(1-q)v<0\). Surface Riemann–Roch gives

\[
\chi(S,E|_S(qh))
=\left(q^2-q+\frac13\right)v
+\left(q-\frac12\right)a+\frac c6-k>0.
\tag{5}
\]

The strict positivity follows directly from \(q\ge2+k/v\) and \(a,c,k\ge0\). Hence \(E|_S(qh)\) has a nonzero section.

Saturate this section, retaining its effective zero divisor \(B\):

\[
0\longrightarrow\mathcal O_S(B)
\longrightarrow E|_S(qh)
\longrightarrow I_Z(N|_S+2qh-B)\longrightarrow0.
\tag{6}
\]

The residual scheme \(Z\) is zero-dimensional. Set \(d=Bh\) and \(j=\operatorname{length}Z\). Equation (4) gives

\[
0\le d\le D.
\]

The Chern identity in (6), nefness of \(N\), and Hodge index give

\[
\begin{aligned}
j
&=k+qa+q^2v-B(N|_S+2qh-B)\\
&\le k+qa+q^2v+\frac{d^2}{v}
\le J.
\end{aligned}
\tag{7}
\]

Thus all the divisor and residual-point contributions needed below have explicit bounds. Minimality of the section twist is not used.

## Two elementary surface bounds

For every effective divisor \(B\) of degree \(d=Bh\) on this smooth surface,

\[
dh-B\text{ is nef},\qquad B+3dh\text{ is nef}.
\tag{8}
\]

For the first assertion, write \(B=\sum m_iB_i\). Distinct integral curves \(B_i,C\) on the embedded surface satisfy

\[
B_iC\le(hB_i)(hC)
\]

by projective Bézout. One way to see the multiplicity statement is to project generally to the plane, choosing the projection unramified on the surface at their finitely many intersection points and with distinct image curves. Their local intersections are preserved and are bounded by the plane intersection total. For \(C=B_i\), Hodge index gives \(C^2\le(hC)^2/v\le(hC)^2\). Summing proves \(BC\le d(hC)\) for every integral curve \(C\).

For the second assertion, only components of \(B\) require attention. Adjunction and \(K_S=h\) give \(C^2=2p_a(C)-2-hC\ge-hC-2\). All intersections with other components are nonnegative. If \(C=B_i\), it follows that

\[
(B+3dh)C\ge-m_i(hC+2)+3d(hC)\ge0,
\]

using \(d\ge m_i hC\) and the positive integer \(hC\ge1\). This proves (8), including nonreduced effective \(B\).

## Explicit surface vanishing

Twist (6) by \(sh\), with \(s\ge u\). Since \(s\ge3D+2\), equation (8) makes \(B+(s-1)h\) ample. Kodaira vanishing therefore gives

\[
H^1(S,\mathcal O_S(B+sh))=0.
\]

Put \(P=N|_S+(2q+s)h-B\). The inequality \(s\ge J+D+3-2q\) implies that \(P-(j+2)h\) is ample. If \(j>0\), let \(Q=P-(j-1)h\). Then \(Q-3h\) is ample. Kodaira vanishing makes \(Q\) zero-regular with respect to \(h\), hence globally generated. Choose a section of \(Q\) nonvanishing at the support of \(Z\).

A zero-dimensional scheme of length \(j\) in projective space is separated by forms of degree \(j-1\). Multiplication by the chosen section of \(Q\) therefore makes

\[
H^0(S,P)\longrightarrow H^0(Z,P|_Z)
\]

surjective. Also \(H^1(S,P)=0\) by Kodaira, so \(H^1(S,I_ZP)=0\). If \(j=0\), the same conclusion is simply Kodaira vanishing. The exact sequence (6) now proves

\[
H^1(S,E|_S(mh))=0\qquad(m\ge r).
\tag{9}
\]

The slope argument proving the degree-two vanishing in (5) also works for every \(m\ge q\). Thus both surface groups \(H^1,H^2\) vanish for \(m\ge r\).

## Global cohomology and the defect

The restriction sequence

\[
0\longrightarrow E((m-1)L)\longrightarrow E(mL)
\longrightarrow E|_S(mh)\longrightarrow0
\]

and (9) identify consecutive \(H^2\) groups for \(m\ge r\). Serre vanishing at large twists gives

\[
H^2(X,E(rL))=0.
\tag{10}
\]

Threefold Riemann–Roch, with the residual numerical null conditions, reads

\[
\chi(X,E(rL))
=\frac v3r^3+\frac a2r^2+\left(\frac c6-k\right)r+\frac\lambda2.
\tag{11}
\]

The polynomial preceding \(\lambda/2\) is positive for \(r\ge q\). Since \(\lambda\ge0\), (10)–(11) imply \(H^0(X,E(rL))\ne0\). This produces the requested explicit section twist; it does not assert that a global section has no divisorial zero.

Finally, (10) implies \(\chi(X,E(rL))\le h^0(X,E(rL))\). Langer's section estimate, recorded in [Sun, Theorem 2.5](https://arxiv.org/html/2504.16829v1#S2), gives

\[
h^0(X,E(rL))
\le2v\binom{r+\frac{a}{2v}+3+f(2)}3,
\qquad f(2)=\frac12.
\]

Substitution in (11) proves (3). This final step does not use a pure-curve zero scheme of the global section.

The strategy follows the surface-vanishing and Riemann–Roch approach of [Vermeire, Corollaries 7–9 and Theorem 10](https://people.se.cmich.edu/verme1pj/c3oncypublished.pdf). Here the effective surface argument explicitly retains \(B\), and the last estimate uses sections directly rather than requiring a Serre curve from the produced global section.
