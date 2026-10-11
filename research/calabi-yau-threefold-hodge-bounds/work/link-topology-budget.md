# Topology budget for boundary blowup chains

Date: 2026-10-12. Status: a boundedness deduction for the explicit boundary blowup construction class below. The later [divisor budget](link-divisor-budget.md) extends the conclusion to arbitrary smooth K3 links; the complementary [conic bound](link-conic-bound.md) gives another route. The narrower proof and examples here are retained.

## Statement

Consider a projective semistable degeneration with smooth total space and strict Calabi–Yau threefold general fiber \(X_t\). Assume its central fiber is a chain

\[
X_0=V_0\cup V_1\cup\cdots\cup V_k\cup V_{k+1},
\]

with \(k\ge0\), smooth projective components, smooth K3 double surfaces, and no triple intersection. Impose the following further conditions.

* The left end \(V_0\) is obtained from a Bini–Favale pair \((Y_n,D_n)\) by a finite sequence of blowups along smooth curves in the successive strict transforms of its boundary.
* Each internal component \(V_i\), \(1\le i\le k\), is obtained from a split \(\mathbb P^1\)-bundle over a K3 surface by such boundary curve blowups, allowing centers in either of its two disjoint sections.
* The right end \(Z=V_{k+1}\) is an arbitrary smooth projective cap with its single boundary equal to a smooth anticanonical K3 divisor.

Then the possible Hodge pairs of \(X_t\) form a finite set. The conclusion allows arbitrarily many unmodified bundle bridges. It assumes a projective semistable smoothing exists; it does not produce one.

The two ingredients are a degree budget for every blowup center and cancellation of the topology contributed by unmodified bundle bridges. The [general chain obstruction](multicomponent-gluing.md) supplies \(n\le17\); the remaining argument controls topology at these finitely many values of \(n\).

## Effective correction and degree

Identify all double K3 surfaces through the section identifications and the gluing isomorphisms. Write \(S\) for their common abstract surface. Every connected component of a smooth blowup center is counted separately. Let these transported curves be

\[
C_1,\ldots,C_N\subset S,
\qquad
g_j=g(C_j),
\qquad
G=\sum_{j=1}^{N}g_j.
\]

Their embeddings can coincide after transport; the sum below retains multiplicity. Blowing up a curve in a boundary subtracts its class from that boundary normal. The two section normals on an unmodified split bundle are inverse. Normal matching along the chain therefore gives the final cap normal

\[
M=N_{S/Z}=A+E,
\qquad
A=L_n,
\qquad
E=\sum_{j=1}^{N}C_j.
\]

Here \(L_n\) has been transported by K3 isomorphisms, so it remains ample and globally generated. This cumulative equality uses the prescribed boundary blowup construction. Section transport for an arbitrary birational link supplies only an effective correction, without yet identifying it with a cumulative list of centers.

The [cap boundedness theorem](cap-boundedness.md) puts all these original smooth varieties \(Z\) in one bounded family. Choose very ample divisors \(H_Z\) from a finite collection of projective families covering the caps. After smooth stratification, the Chern intersections

\[
(-K_Z)^2H_Z
\]

range over a finite set. Consequently there is a fixed integer \(B\) such that, with \(H=H_Z|_S\),

\[
H\cdot M=H_Z\cdot S^2\le B.
\]

The smooth divisor \(S\in|-K_Z|\) can vary: the displayed intersection depends on its numerical class, so no separate boundedness assertion for marked pairs is needed.

Since \(H\) and \(A\) are ample and \(E\) is effective,

\[
\sum_j H\cdot C_j=H\cdot E
=H\cdot M-H\cdot A\le B.
\]

Every \(d_j=H\cdot C_j\) is a positive integer, giving \(N\le B\). Adjunction and the Hodge index theorem on the K3 surface give

\[
g_j=1+\frac{C_j^2}{2}
\le1+\frac{d_j^2}{2H^2}.
\]

The positive even integer \(H^2\) is at least two. Therefore

\[
\boxed{
N\le B,
\qquad
G\le N+\frac{\sum_jd_j^2}{4}
\le B+\frac{B^2}{4}.
}
\]

This bounds the total number and total genus of all curve centers, including those on the left end, independently of the number of bundle bridges.

## Second cohomology

All cohomology groups in this section have rational coefficients. Let

\[
\delta:\bigoplus_{i=0}^{k+1}H^2(V_i)
\longrightarrow\bigoplus_{i=0}^{k}H^2(S_i)
\]

be the difference of restrictions across each double surface. Since \(H^1(S_i)=0\) and there are no triple intersections, the normalization sequence identifies

\[
H^2(X_0)=\ker\delta.
\]

[Nam-Hoon Lee, *Calabi–Yau construction by smoothing normal crossing varieties*, Theorem 3.3, printed page 6](https://arxiv.org/pdf/math/0604596), gives

\[
b_2(X_t)=b_2(X_0)-(k+2)+1.
\]

The theorem requires \(h^{2,0}(X_t)=0\) on the smooth general fiber, not on each component. Its standing exact Clemens–Schmid hypothesis holds in the projective semistable setting here. Thus the internal components, which have \(h^{2,0}=1\), are permitted.

For each internal component, its map to the K3 base gives a copy of \(H^2(S)\) in \(H^2(V_i)\). This copy restricts identically to both boundaries after identifying them with \(S\). The difference map on the direct sum of these \(k\) copies is the incidence map of the internal vertices of a path. It is injective: its first edge determines the first coefficient, the next edge the second, and so on. Its rank is \(22k\).

Quotienting the \((k+1)\) edge copies of \(H^2(S)\) by this image leaves one copy of \(H^2(S)\). Define \(r\) to be the rank of the induced remaining restriction map into this quotient. Then

\[
0\le r\le22,
\qquad
\operatorname{rank}\delta=22k+r.
\]

A split bundle over a K3 has \(b_2=23\), and blowing up a connected smooth curve adds one to \(b_2\). Including the centers on \(Y_n\), one obtains

\[
\sum_i b_2(V_i)=b_2(Y_n)+b_2(Z)+23k+N.
\]

Substitution yields the exact formula

\[
\boxed{
b_2(X_t)=b_2(Y_n)+b_2(Z)+N-r-1.
}
\]

In particular,

\[
h^{1,1}(X_t)\le b_2(Y_n)+b_2(Z)+B-1.
\]

The number \(k\) has disappeared. An unmodified bridge adds 23 to the sum of component second Betti numbers, 22 to the restriction rank, and one to the number of component relations.

## Euler characteristic and third cohomology

For a semistable smoothing without triple intersections, the Euler characteristic is

\[
e(X_t)=\sum_i e(V_i)-2\sum_i e(S_i).
\]

One can see the factor two by removing a tubular neighborhood of each boundary from each adjacent component. The gluing region is a circle bundle over the double surface and has Euler characteristic zero; each of the two removed neighborhoods has the Euler characteristic of that surface.

A K3 has Euler characteristic 24, its \(\mathbb P^1\)-bundle has Euler characteristic 48, and blowing up a smooth connected curve adds \(e(C_j)=2-2g_j\). Thus

\[
\boxed{
e(X_t)=e(Y_n)+e(Z)-48+2N-2G.
}
\]

Again every unmodified bridge cancels. Since a strict Calabi–Yau threefold has \(b_1=0\),

\[
b_3(X_t)=2+2b_2(X_t)-e(X_t).
\]

Combining the two boxed formulas gives, without additional end-component assumptions,

\[
b_3(X_t)
=2b_2(Y_n)+2b_2(Z)-e(Y_n)-e(Z)+48+2G-2r.
\]

For ends with \(b_1=0\), this simplifies to

\[
b_3(X_t)=b_3(Y_n)+b_3(Z)+44+2G-2r.
\]

The general expression already suffices: the finitely many Bini–Favale construction families with \(1\le n\le17\) have bounded Betti numbers, the caps have bounded Betti numbers, and \(N,G,r\) are bounded. Hence both \(h^{1,1}(X_t)=b_2(X_t)\) and \(h^{2,1}(X_t)=(b_3(X_t)-2)/2\) are bounded.

## Normal bundles do not determine topology

There is no exact Euler formula depending only on the two boundary normal line bundles, even in the boundary blowup class. Start with a split bundle whose section normals are \(H_0,-H_0\). Choose smooth curves \(C_1,C_2\) on its K3 base, and a smooth curve \(C\in|C_1+C_2|\). Such choices exist, for example, using sufficiently ample classes and general members.

Blow up \(C\) once in the first section. Alternatively, blow up \(C_1\) and then \(C_2\) in the successive first sections. Those sections stay isomorphic to the original K3, even when the two curves intersect. Both outputs have boundary normal line bundles

\[
H_0-C_1-C_2,\qquad -H_0.
\]

Their second Betti numbers are respectively 24 and 25. Their Euler characteristics are

\[
48-(C_1+C_2)^2,
\qquad
48-C_1^2-C_2^2,
\]

whose difference is \(2C_1\cdot C_2\). Thus normals do not determine topology. The degree budget above supplies a bound on the possible decompositions instead.

## Remaining gap

The result closes the construction route consisting of ordinary smooth boundary curve blowups and arbitrary insertion of split bundle bridges. It does not show that every smooth two-boundary log Calabi–Yau link is obtained this way, even after modifications preserving topology.

The later [divisor-budget argument](link-divisor-budget.md) supplies the missing accounting without that classification: the two open line bundles force an effective normal defect, whose coefficients bound the extra divisorial valuations and the genera of interior fixed curves. It extends the Hodge bound to arbitrary smooth projective internal K3 links in the stated semistable chain class. The [conic argument](link-conic-bound.md) is complementary. Neither extension reduces every strict projective Calabi–Yau threefold to this class of degenerations.
