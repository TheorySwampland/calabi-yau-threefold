# Hartogs reduction for quartic TALE Kähler threefolds

Status: new deductions, awaiting review. The compact-core extension step is settled below. The existence of holomorphic functions defining the torus fibration near infinity remains unproved. This note does not assume that the asymptotic metric quotient is already a holomorphic quotient.

The [complex-end calculation](primitive-tale-complex-end.md) identifies the limiting complex vertical plane under its hypotheses. The [holomorphic quotient-filling note](primitive-tale-holomorphic-quotient-filling.md) supplies the monodromy consequence of a proper holomorphic extension to any normal complex surface. The reduction here constructs a proper map once suitable end functions are supplied, and permits a more general Stein surface as target.

## Global extension requires no primitive hypothesis

Let \((M,g,J)\) be a connected complete Ricci-flat Kähler manifold with one end, infinite volume, and a full quartic TALE end. For this argument the relevant end estimates are the existence of a proper smooth radial coordinate outside a compact set satisfying

\[
|\nabla r|^2=1+o(1),
\qquad
\Delta r=\frac{3}{r}+o(r^{-1}).
\tag{1}
\]

These follow from the metric and derivative asymptotics to a two-torus bundle over an ALE four-dimensional base. The radial coordinate is invariant under the finite group at infinity, so no extension of an end cover over the core is used.

**Proposition.** Under these hypotheses,

\[
H_c^1(M,\mathcal O_M)=0.
\tag{2}
\]

Consequently, every holomorphic function on a connected neighborhood of infinity extends uniquely to a holomorphic function on \(M\). Neither \(j=0\), absence of compact divisors, nor a global holomorphic volume form is required for this conclusion.

**Primary theorem.** Napier–Ramachandran, *The Bochner–Hartogs dichotomy for bounded geometry hyperbolic Kähler manifolds*, Ann. Inst. Fourier **66** (2016), 239–270, [Theorem 3.3, p. 249](https://www.numdam.org/item/10.5802/aif.3011.pdf), proves (2) for a connected noncompact hyperbolic complete Kähler manifold with exactly one end and no nonzero \(L^2\) holomorphic one-forms. Here “hyperbolic” means existence of a positive Green function, equivalently nonparabolicity; it does not mean Kobayashi hyperbolicity. Theorem 3.3 has no bounded-geometry hypothesis, although the paper's main Theorem 0.1 does.

**Verification of the hypotheses.** Fix \(0<q<2\). Equation (1) gives, with \(\Delta=\operatorname{div}\nabla\),

\[
\Delta r^{-q}
=q(q-2)r^{-q-2}+o(r^{-q-2})<0
\]

for large \(r\). Thus \(-r^{-q}\) is subharmonic near infinity. Extend it by the constant \(-R^{-q}\) on the compact side of a sufficiently large level \(r=R\). The outward derivative jumps from zero to a positive value, so the resulting continuous function is subharmonic in the distributional sense. It is negative and nonconstant. This is the potential-theoretic criterion for nonparabolicity recalled in Section 3 of the cited paper.

For an \(L^2\) holomorphic one-form \(\theta\), the Bochner identity and Ricci-flatness, followed by integration against squared distance cutoffs, give

\[
\int_M\chi_R^2|\nabla\theta|^2
\leq C\int_M|\nabla\chi_R|^2|\theta|^2
\leq \frac{C}{R^2}\|\theta\|_{L^2(M)}^2.
\]

Letting \(R\to\infty\), the form is parallel. Its constant norm and the infinite volume of \(M\) force \(\theta=0\). The one-end assumption is part of the setting. Napier–Ramachandran now proves (2).

For the extension consequence, let \(u\) be holomorphic on an end \(U\). Multiply by a cutoff equal to one sufficiently far out to obtain a smooth global function \(\widetilde u\). Then \(\bar\partial\widetilde u\) is compactly supported and \(\bar\partial\)-closed. By (2), there is a compactly supported smooth \(v\) with

\[
\bar\partial v=\bar\partial\widetilde u.
\]

The function \(\widetilde u-v\) is holomorphic on \(M\) and agrees with \(u\) sufficiently far out, hence on all of the connected end by the identity theorem. Uniqueness follows from the same theorem. This is also the extension mechanism explained on p. 240 of the cited paper.

## A finite family on the end yields a proper map to a Stein surface

The following is a conditional reduction with a purely local analytic input.

**Proposition.** Suppose the preceding hypotheses hold and a neighborhood of infinity \(U\) admits a holomorphic map

\[
F_\infty=(f_1,\ldots,f_N):U\longrightarrow\mathbb C^N
\]

such that:

* \(|F_\infty(x)|\to\infty\) whenever \(x\) leaves every compact subset of \(M\);
* \(\operatorname{rank}_{\mathbb C}dF_\infty=2\) throughout \(U\).

Then \(M\) admits a proper holomorphic map with connected fibers to a normal Stein surface. If the connected fibers of \(F_\infty\), sufficiently far out, are the given two-tori of the end, the resulting map extends that elliptic fibration there.

The first condition concerns escape towards infinity in \(M\); it is not the stronger and inappropriate requirement that the map from the open end \(U\) be proper across its artificial inner boundary.

**Proof.** Extend each \(f_i\) by the first proposition, obtaining \(F:M\to\mathbb C^N\). Its growth at infinity implies properness. All three-fold wedges of the holomorphic differentials \(df_i\) vanish on \(U\), hence everywhere. Rank two is achieved on \(U\), so the proper mapping theorem shows that \(A=F(M)\) is a closed complex analytic surface in \(\mathbb C^N\), and therefore Stein.

Take the analytic Stein factorization

\[
M\xrightarrow{f}B\xrightarrow{h}A.
\]

The map \(f\) is proper with connected fibers, \(h\) is finite, and \(B\) is normal because \(M\) is normal. A finite complex space over a Stein space is Stein. Thus \(B\) is a normal Stein surface. Outside a sufficiently large compact subset of \(A\), every fiber lies entirely in \(U\). If those end fibers are connected, Stein factorization preserves them. Their compact Riemann-surface structure and topology \(T^2\) make them elliptic curves.

If \(M\) also has no compact complex divisors, no fiber of \(f\) can have a two-dimensional component. Dimension of fibers gives a lower bound of one, so every fiber is one-dimensional. This last observation uses the no-divisor hypothesis; the construction of the map does not. \(\square\)

This reduction allows \(B\) to be a Stein deformation or smoothing of an asymptotic quotient surface. It does not insist on the exact cone \(\mathbb C^2/G\).

## The local analytic gap

The remaining input is to construct finitely many **actual holomorphic functions** on the given complex end, with joint proper growth and complex rank two. A smooth TALE projection and a \(J\)-invariant limiting vertical plane do not themselves supply these functions. The global extension argument cannot be applied to approximate holomorphic coordinates whose \(\bar\partial\)-error merely decays.

The [first-order end deformation calculation](primitive-tale-end-linearization.md) removes the decaying mixed obstruction at the linearized product end. It permits a deformation of the transverse base and does not establish the nonlinear weighted gauge theorem needed for the actual end.

The following checked primary results do not fill that local gap:

| Source | Relevant hypothesis or scope | Missing match |
| --- | --- | --- |
| Gang Liu, [*Compactification of certain Kähler manifolds with nonnegative Ricci curvature*, Corollary 1.1 in arXiv:1706.06067v1](https://arxiv.org/pdf/1706.06067) | Complete Ricci-flat Kähler manifold, maximal volume growth, quadratic curvature decay | In complex dimension three maximal growth is \(r^6\); the present end has growth \(r^4\). |
| Hein–Răsdeaconu–Şuvaina, [*On the classification of ALE Kähler manifolds*, Theorem A](https://arxiv.org/pdf/1610.05239) | ALE Kähler manifold asymptotic to \(\mathbb C^n/G\); resolution of a deformation of the quotient singularity | The full threefold end is collapsed and has a compact elliptic factor. Applying the theorem to a base first requires a genuine complex base. |
| Yuanqi Wang, [*Ricci-flat manifolds of generalized ALG asymptotics*, Definition 1.1, Theorem 1.2, and Lemma 4.1](https://arxiv.org/pdf/2212.11267) | Construction from quotients of \(\mathbb C\times Y\), with compact Calabi–Yau \(Y\); the local mixed-form argument assumes \(b_1(Y)=0\) | The noncompact complex base is one-dimensional; here it is two-dimensional and the compact factor is elliptic, with \(b_1=2\). |

Thus the searched primary theorems supply a rigorous global Hartogs reduction, but no theorem found in this batch turns the stated smooth torus end directly into a holomorphic elliptic fibration. The local existence step remains a genuine open step in this argument, rather than an unresolved extension across the compact core.
