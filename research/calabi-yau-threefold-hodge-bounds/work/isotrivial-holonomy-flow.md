# Analytic flow in the isotrivial holonomy branch

## Result

Consider the regular genus-one family in a leaf obtained from the rational strong separatrix in [Genus-one pencil on a rational Kupka separatrix](kupka-genus-one-pencil.md). Suppose its elliptic monodromy is finite of order \(m>1\). Its linear fiber holonomy is trivial. If full fiber holonomy survives, its common formal infinitesimal generator has zero residue. When \(m=3,4,6\), that generator converges, and one analytic transverse coordinate puts the entire fiber holonomy in the explicit family

\[
\rho(v)(w)=
\frac{w}{\bigl(1-k\tau(v)w^k\bigr)^{1/k}},
\qquad
\tau:\mathbf Z^2\longrightarrow\mathbf C,
\quad k\ge1.
\tag{1}
\]

The branches in (1) equal one at \(w=0\). In every case \(m=2,3,4,6\), the full surface holonomy has an abelian subgroup of index \(m\). Thus finite monodromy of order greater than two forces analytic flow structure, even though it does not force trivial fiber holonomy. The order-two case still forces zero formal residue; convergence does not follow from this argument.

The deduction is complete under the hypotheses below and remains pending independent review. It uses the standard sectorial description of a parabolic germ only to pass from two nonreal commuting times to convergence. The companion [weak algebraization argument](isotrivial-weak-algebraization.md) combines this flow reduction with the strong Kupka meridian: for \(m=3,4,6\), the weak separatrix converges and either algebraizes or forces a rational surface pullback. Neither argument establishes boundary extension of the affine structure or the Hodge bound.

## Setting

Let \(f:S\to U\) be a smooth proper genus-one family in a regular leaf of a codimension-one holomorphic foliation, with the immersion and leafwise tangency hypotheses of [Fiber holonomy of a nonisotrivial genus-one pencil](nonisotrivial-fiber-holonomy.md). Fix a fiber and identify its fundamental group with \(\Lambda=\mathbf Z^2\). Write

\[
\rho:\Lambda\longrightarrow\operatorname{Diff}(\mathbf C,0)
\]

for fiber holonomy. For a base loop \(\gamma\), let \(M_\gamma\) be its elliptic monodromy and \(h_\gamma\) the holonomy of a chosen lift. Then

\[
\rho(M_\gamma v)=h_\gamma\rho(v)h_\gamma^{-1}.
\tag{2}
\]

No section of the genus-one family is needed. Assume that its monodromy image \(G\) is finite and nontrivial, and that the underlying foliation normal line restricts to \(\mathcal O_F\) on a fiber \(F\).

In an isotrivial family, \(G\) is the group of linear parts of automorphisms of a fixed elliptic curve. It is cyclic: the linear parts are complex scalars preserving its lattice. Their eigenvalues have integral real trace between \(-2\) and \(2\), so

\[
m:=|G|\in\{2,3,4,6\}.
\tag{3}
\]

The nontriviality assumption applies to a rational compact genus-one pencil. After contracting vertical exceptional curves, its Euler characteristic is \(12\), so at least one fiber has positive Euler characteristic. For an isotrivial complex fibration, a smooth multiple fiber has trivial linear monodromy and Euler characteristic zero; a singular fiber has nontrivial finite local monodromy. The canonical and Euler calculations for rational genus-one surfaces are recorded in [Dolgachev–Martin, §2.2](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/rationalelliptic.pdf#page=8); the finite-monodromy Kodaira fiber list is recorded in [Seo, Lemma 5](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.721.pdf). The analysis below also applies directly whenever (2)–(3) are given, independently of that compactification argument.

## Formal generator

Put \(\chi(v)=\rho(v)'(0)\). Differentiating (2) gives \(\chi(Mv)=\chi(v)\). A generator \(M\) of \(G\) has no eigenvalue one, so \(M-I\) has finite-index image in \(\Lambda\). Thus \(\chi\) factors through the finite group \(\Lambda/(M-I)\Lambda\).

The Bott connection on \(\mathcal O_F\) therefore has finite monodromy. Pull it back to the connected finite étale cover killing that monodromy. A nowhere vanishing horizontal section, expressed in the pulled-back global holomorphic frame, is a holomorphic function on a compact connected curve and is constant. The connection form is zero. Descending proves

\[
\rho(v)'(0)=1\qquad(v\in\Lambda).
\tag{4}
\]

Assume \(\rho\) is nontrivial. Choose \(v_0\) with \(g:=\rho(v_0)\ne\mathrm{id}\), and let

\[
V=\log g
\]

be its formal infinitesimal generator, normalized by \(g=\exp V\). Every \(\rho(v)\) commutes with \(g\). The logarithms consequently commute; in one variable two nonzero commuting formal vector fields are constant multiples of each other, since \([a\partial_s,b\partial_s]=0\) gives \((b/a)'=0\). Hence there is a nonzero additive character

\[
\tau:\Lambda\longrightarrow\mathbf C,
\qquad
\rho(v)=\exp\bigl(\tau(v)V\bigr),
\qquad \tau(v_0)=1.
\tag{5}
\]

Write \(V=a s^{k+1}\partial_s+\cdots\), with \(a\ne0\) and \(k\ge1\). If \(c_\gamma=h_\gamma'(0)\), comparison of the leading coefficient in (2) gives

\[
\tau(M_\gamma v)=c_\gamma^{-k}\tau(v).
\tag{6}
\]

Thus \(\tau\), extended to \(\Lambda\otimes\mathbf C\), is an eigenfunctional of elliptic monodromy. For a generator \(M\), its eigenvalue \(\zeta\) is primitive of order \(m\). Taking formal logarithms in (2) gives the exact identity

\[
h_*V=\zeta V
\tag{7}
\]

for the chosen lifted holonomy \(h\) of that generator.

As an additional immediate restriction, (6) implies \(c_\gamma^{mk}=1\) for every base loop. Since the fiber multipliers are one, the derivative character of the full surface holonomy has finite image of exponent dividing \(mk\).

## Residue vanishing

The formal meromorphic one-form dual to \(V\) is

\[
\alpha=\frac{ds}{V(s)}.
\]

Equation (7) gives \(h^*\alpha=\zeta\alpha\). Formal change of coordinate preserves the residue of a meromorphic one-form, so

\[
\operatorname{Res}_0\alpha
=\zeta\operatorname{Res}_0\alpha.
\]

Since \(m>1\), \(\zeta\ne1\), and therefore

\[
\boxed{\operatorname{Res}_0\frac{ds}{V(s)}=0.}
\tag{8}
\]

Every nonidentity fiber germ has logarithm \(\tau(v)V\), so the same vanishing holds for its dual logarithmic vector field. This statement concerns the residue of the formal infinitesimal generator; it is not a claim that the fixed-point index of the diffeomorphism itself is zero.

There is also a useful necessary condition at an ordinary strong Kupka fiber. Its strong meridian has parabolic holonomy \(h_s\). The local smooth genus-one fibration extends across that fiber, so this meridian acts trivially on \(\Lambda\) and \(h_s\) commutes with \(\rho(\Lambda)\). Both \(h_s\) and \(g\) are tangent to the identity. Consequently

\[
\log h_s=t_sV\qquad(t_s\ne0),
\tag{9}
\]

and the dual of \(\log h_s\) must have zero residue too. In particular, a strong meridian whose logarithmic generator has nonzero residue rules out surviving fiber holonomy in every nontrivial finite-monodromy case. No general theorem making that Kupka residue nonzero is asserted here.

## Full holonomy

Let \(H\) denote the holonomy image of \(\pi_1(S)\). Every element normalizes \(\rho(\Lambda)\), and hence preserves the formal line \(\mathbf C V\). This gives a character

\[
\xi:H\longrightarrow\mathbf C^*,
\qquad h_*V=\xi(h)V.
\]

Equation (6) shows that \(\xi\) factors through the action of \(G\) on the eigenfunctional \(\tau\). Its image is exactly \(\mu_m\), because that eigencharacter is faithful on the cyclic group \(G\).

The kernel of \(\xi\) is abelian. To see this without an analytic normal-form assertion, use (8) to integrate \(ds/V(s)\) formally and choose a formal coordinate \(w\) putting \(V\) in the form \(w^{k+1}\partial_w\). The primitive \(Q=-1/(kw^k)\) then satisfies

\[
Q\circ h=Q+b_h\qquad(h\in\ker\xi).
\]

Each such formal germ is a time map of \(w^{k+1}\partial_w\) composed with a rotation \(w\mapsto cw\), \(c^k=1\). These rotations commute with every time map. Thus the formal centralizer is \(\mathbf C\times\mu_k\), an abelian group, and its analytic subgroup \(\ker\xi\) is abelian too. Consequently

\[
\boxed{[H:\ker\xi]=m\le6.}
\]

For an ordinary strong Kupka fiber, (9) places its nontrivial parabolic meridian in this abelian subgroup. In the order-two case, a lift of the monodromy generator acts by \(V\mapsto-V\), so it conjugates each fiber time map to its inverse. This reversibility and (8) do not alone establish convergence of \(V\).

## Nonreal time and convergence

**Lemma.** Let \(g=\exp V\) be a nonidentity convergent germ tangent to the identity. If \(\exp(tV)\) is also convergent for some \(t\notin\mathbf R\), then the formal vector field \(V\) converges.

In attracting and repelling Fatou coordinates, \(g\) becomes \(T_1:W\mapsto W+1\), and the commuting tangent-to-identity germ becomes translation \(T_t\). Adjacent transition maps have one-sided Fourier expansions

\[
\Psi_j(W)=W+b_j+\sum_{n\ne0}a_{j,n}e^{2\pi i nW},
\tag{10}
\]

Compatibility requires \(\Psi_jT_t=T_t\Psi_j\), hence

\[
a_{j,n}\bigl(e^{2\pi i nt}-1\bigr)=0.
\tag{11}
\]

For \(n\ne0\) and nonreal \(t\), the exponential is not one. All nonconstant Fourier coefficients vanish. The transitions are translations, so the sectorial pullbacks of \(\partial_W\) glue on a punctured neighborhood. Their common asymptotic expansion is \(V\), vanishing to order \(k+1\); the origin is removable. The resulting holomorphic vector field has time-one map \(g\).

The Fatou-coordinate construction and this Fourier centralizer argument appear in [Godin–Rousseau, Lemma 7.4.1 and the proof of Theorem 7.4.3, pp. 37–39](https://arxiv.org/pdf/2001.06428#page=37). Only their holomorphic argument is used; no antiholomorphic symmetry hypothesis is imposed.

If \(m=3,4,6\), the eigenvalue \(\zeta\) in (7) is nonreal. The convergent germ

\[
hgh^{-1}=\exp(\zeta V)
\]

supplies the lemma's second time. Hence \(V\) converges. Notice that it is unnecessary to infer convergence from a dense group of times: the two nonreal-related times already kill every Fourier coefficient in (10).

Combining convergence with (8) gives an analytic primitive \(Q\) of \(ds/V(s)\), meromorphic at the origin with a pole of order \(k\). Its leading term is \(-1/(ka s^k)\). Choosing the analytic local coordinate \(w\) satisfying

\[
Q=-\frac{1}{kw^k}
\tag{12}
\]

puts \(V\) in the form \(w^{k+1}\partial_w\). Its time maps are exactly (1).

For \(m=2\), the eigenvalue is \(-1\). The second convergent germ is then \(g^{-1}\), which every convergent germ already possesses. The nonreal-time lemma adds no information. Equation (8) continues to hold, but formal residue vanishing alone does not establish analytic embeddability.

## Transverse affine coordinate

In the convergent cases, the punctured transverse coordinate \(Q=-1/(kw^k)\) is affine under the whole surface holonomy. Indeed, any lifted base holonomy \(h_\gamma\) satisfies \((h_\gamma)_*V=\zeta_\gamma V\), where \(\zeta_\gamma\in\mu_m\). Therefore

\[
Q\circ h_\gamma=\zeta_\gamma Q+b_\gamma.
\tag{13}
\]

Fiber holonomy is translation by \(\tau(v)\). Formula (13) is an explicit meromorphic transverse model for the holonomy representation at the chosen regular fiber. It is stronger than formal virtual commutativity.

It remains a local representation statement. Extending this coordinate, or its differential, through the conductor and the singular fiber boundary of the compact rational surface requires additional geometry. The proof does not supply such extension, a global meromorphic first integral, or transverse compact elliptic curves. The separate [weak algebraization argument](isotrivial-weak-algebraization.md) obtains an invariant algebraic weak surface, or a rational-pullback alternative, in the convergent cases; that projective consequence still does not exclude the isotrivial residual branch.
