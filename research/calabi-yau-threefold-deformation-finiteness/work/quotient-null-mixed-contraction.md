# Dynamical contraction of mixed Green products

Date: 2026-10-14. Status: an exact current identity gives exponential convergence for mixed products of any bounded positive current on a Green axis. It gives uniqueness of an invariant mixed product in this family. It does not identify a canonical square.

## Setting

Let \(f\) be an actual positive-entropy automorphism, with Green classes and their unique positive currents normalized as in [Green rigidity](quotient-null-rigidity.md):
\[
f^*\alpha_+=\lambda\alpha_+,\qquad
f^*\alpha_-=\lambda^{-1}\alpha_-,\qquad \lambda>1,
\]
\[
f^*T_+=\lambda T_+,\qquad
f^*T_-=\lambda^{-1}T_-,\qquad T_+^2=T_-^2=0.
\tag{1}
\]
Both Green currents have Hölder local potentials. Their product
\[
R=T_+\wedge T_-
\tag{2}
\]
is positive, closed, and invariant under \(f^*\).

For \(a,b>0\), put \(D=a\alpha_++b\alpha_-\). Let \(P\in D\) be any positive closed current with bounded local potentials, and write
\[
P=aT_++bT_-+dd^c\varphi,
\qquad \varphi\in L^\infty(X,\mathbb R).
\tag{3}
\]
The global potential exists by the \(dd^c\)-lemma, and is bounded because both sides have bounded local potentials. All products below are bounded-potential Bedford–Taylor products. In particular, (3) applies to the canonical current \(\mathsf P_D\).

## Exact contraction

**Proposition.** For every integer \(n\ge0\),
\[
\boxed{
f^{n*}(P\wedge T_-)-aR
=\lambda^{-n}dd^c\bigl((\varphi\circ f^n)T_-\bigr),
}
\tag{4}
\]
\[
\boxed{
f^{-n*}(P\wedge T_+)-bR
=\lambda^{-n}dd^c\bigl((\varphi\circ f^{-n})T_+\bigr).
}
\tag{5}
\]
Consequently both right sides converge to zero exponentially in the dual of the \(C^2\) norm on smooth test \((1,1)\)-forms.

**Proof.** Pulling back (3) and using (1) gives
\[
f^{n*}P
=a\lambda^nT_++b\lambda^{-n}T_-+dd^c(\varphi\circ f^n).
\]
Wedge with \(f^{n*}T_-=\lambda^{-n}T_-\). The term containing \(T_-^2\) vanishes, the first term is \(aR\), and the last is the right side of (4). Bedford–Taylor products commute with biholomorphic pullback, so the left side is the asserted pullback of the mixed product. Applying the same argument to \(f^{-1}\), with \(+\) and \(-\) interchanged, proves (5).

Fix a smooth Kähler metric \(h\). For every smooth test \((1,1)\)-form \(\eta\),
\[
\begin{aligned}
\left|\left\langle f^{n*}(P\wedge T_-)-aR,\eta\right\rangle\right|
&=\lambda^{-n}
\left|\int_X(\varphi\circ f^n)T_-\wedge dd^c\eta\right|\\
&\le C_h\lambda^{-n}\|\varphi\|_\infty
\|\eta\|_{C^2(h)}\int_XT_-\wedge h^2.
\end{aligned}
\tag{6}
\]
The reverse estimate uses \(T_+\) in place of \(T_-\). No derivative of \(\varphi\) or of \(f^n\) occurs in this estimate. \(\square\)

The constants in (6) are uniform for a family with a common bound on the normalized potentials \(\varphi\). No such common bound is asserted for all bounded positive representatives at once.

## Invariant mixed product

**Corollary.** If \(P\wedge T_-\) is invariant under \(f^*\), then
\[
P\wedge T_-=aR.
\tag{7}
\]
If \(P\wedge T_+\) is invariant under \(f^*\), then
\[
P\wedge T_+=bR.
\tag{8}
\]

Indeed invariance makes the left side of (4), or of (5), independent of \(n\); its limit is zero. The second assertion uses that invariance under the invertible operator \(f^*\) is equivalent to invariance under \(f^{-1*}\).

Thus the invariant product is unique within each displayed bounded-potential family. This does not state that every invariant positive curve current in the same cohomology class has the form \(P\wedge T_\pm\).

## Canonical application and limitation

Canonical equivariance gives
\[
f^{n*}(\mathsf P_D\wedge T_-)
=\lambda^{-n}\mathsf P_{f^{n*}D}\wedge T_-
\longrightarrow aR,
\tag{9}
\]
with the rate in (6), and similarly in reverse time for \(T_+\). The [mixed lamination theorem](quotient-null-mixed-lamination.md) separately makes each mixed current in (9) laminar inside its fixed Green hypersurface family.

Equivariance does not make \(\mathsf P_D\wedge T_-\) invariant: it changes \(D\) to \(f^*D\). Therefore (7) cannot be applied to a canonical current solely from equivariance. Nor do (4)–(5) compare \(P^2\) with \(R\), force a Green hypersurface through almost every point of \(P^2\), or identify the normalized canonical squares of different classes. Those promotion steps remain open.
