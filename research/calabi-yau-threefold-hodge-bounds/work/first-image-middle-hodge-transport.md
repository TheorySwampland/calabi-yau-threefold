# Middle Hodge transport to the actual first image

Status: new deduction from the Hodge-compatible decomposition theorem and the retained whole-base resolution, pending separate mathematical review. The actual first image retains the third-cohomology Hodge structure of a generic-period Calabi–Yau source. The only possible additional middle-Hodge contribution is an isogeny factor of the elliptic base curves. A general comparison also retains the point-supported term of every two-dimensional fibre. This is a comparison theorem and a precise residual target, not an absolute Hodge bound.

## Result in the curvilinear branch

Impose the whole-base hypothesis of [the curvilinear first-image theorem](first-image-curvilinear-defect-bound.md#whole-base-hypothesis-and-bound). Thus the actual birational first system on the smooth strict projective Calabi–Yau threefold \(X\) is resolved by

\[
\pi:W\longrightarrow X,\qquad
f:W\longrightarrow Y,\qquad M=f^*A,
\tag{1}
\]

where \(Y\) is the normalized first image and \(A\) is its ample Cartier hyperplane bundle. The prescribed resolution has \(s\) disjoint good elliptic base curves \(C_i\), one subsequent rational-curve blowup over each \(C_i\), \(k\) ordinary simple base points, and residual complete ideals \((x,y,z^{n_q})\) at distinct points \(q\) on the adjacent surfaces. Put

\[
t=\#\{q\},\qquad N=\sum_q n_q,\qquad
\beta=H^3-M^3=7s+k+N.
\tag{2}
\]

Each residual ideal is resolved by its \(n_q\) successive ordinary point blowups. No residual curve, infinitely near restricted pair, nonreduced elliptic core, or trivial-character branch is included.

Assume also the [generic-period condition](generic-period-orthogonality-and-semismall-genus.md#result)

\[
H^3(X,\mathbf Q)\cap
\bigl(H^{2,1}(X)\oplus H^{1,2}(X)\bigr)=0.
\tag{3}
\]

This condition can be arranged before selecting the actual divisor and making it nef by smooth flops. The theorem does not assert that a previously chosen selector or whole-base configuration persists under that deformation. Whether the newly selected system lies in this whole-base branch is a separate geometric condition. For a fixed special source satisfying the base hypothesis but not (3), the dimension identities below remain valid, but the bound \(G_0\le s\) and the injection of \(H^3(X)\) are not asserted. All counts refer to the actual map (1), not to putatively deformation-invariant exceptional data.

Let \(e_0\) be the number of \(f\)-exceptional prime divisors which are strict transforms of prime divisors on \(X\). For each such prime \(E\), let \(B_E\) be its smooth connected component-cover curve: over a dense open part of its image curve, it labels the geometric irreducible components of the fibre belonging to \(E\), and is then completed smoothly. Define

\[
G_0=\sum_E g(B_E).
\tag{4}
\]

Then

\[
\boxed{
\begin{aligned}
ih^{1,1}(Y)&=\rho(X)+s+k+t-e_0,\\
ih^{2,1}(Y)&=h^{2,1}(X)+s-G_0,\qquad 0\le G_0\le s.
\end{aligned}
}
\tag{5}
\]

More precisely, there is an abelian variety \(B\), of dimension \(s-G_0\), such that

\[
\boxed{
IH^3(Y,\mathbf Q)
\simeq H^3(X,\mathbf Q)\oplus H^1(B,\mathbf Q)(-1),
\qquad
\left(\prod_E J(B_E)\right)\times B
\ \sim_{\mathrm{isog}}\ \prod_{i=1}^s C_i.
}
\tag{6}
\]

The isomorphism is one of rational pure Hodge structures; no canonical choice of the splitting or preservation of specified principal polarizations is asserted. In particular,

\[
0\le ih^{2,1}(Y)-h^{2,1}(X)\le s\le\frac{\beta}{7}.
\tag{7}
\]

The depth \(N\) has no separate term in either identity (5). Each earlier exceptional ruling over a residual point removes exactly the degree-two contribution added by the corresponding point blowup. This cancellation does not assert that the other data \(e_0,G_0\), or the global first image remain unchanged when a complete base ideal is varied.

## A general birational comparison

The mechanism applies more generally. Let \(X\) satisfy (3), let \(\pi:W\to X\) be a sequence of blowups along smooth connected points or curves, and let \(f:W\to Y\) be projective birational onto a normal projective threefold. Two-dimensional point fibres are allowed. Write

\[
b=\text{the number of blowups},\qquad
a=\sum_j g(Z_j),
\tag{8}
\]

where \(Z_j\) runs over the curve centres, at the stages where they are blown up. Let \(e\) count all \(f\)-exceptional primes. For those with curve image, let \(B_E\) be the component-cover curves and put \(G=\sum_Eg(B_E)\). Let \(\mathcal P\) be the finite set of points with two-dimensional fibre, put \(D_p=(f^{-1}(p))_{\mathrm{red}}\), and set \(\tau=\frac12\sum_{p\in\mathcal P}b_3(D_p)\). These third Betti numbers are even by the point-support calculation below. Then

\[
\boxed{
ih^{1,1}(Y)=\rho(X)+b-e,\qquad
ih^{2,1}(Y)=h^{2,1}(X)+a-G-\tau,\qquad
0\le G+\tau\le a.
}
\tag{9}
\]

The weight-one Hodge structures obtained from the curve and point contributions together form a direct factor of \(\bigoplus_jH^1(Z_j)\). In particular, the product \(\prod_EJ(B_E)\) is an isogeny factor of \(\prod_jJ(Z_j)\), and \(IH^3(Y)\) contains \(H^3(X)\) as a direct summand.

To prove this, first use the blowup formula. For a curve centre \(Z\), with exceptional divisor \(j:P(N_{Z})\hookrightarrow\operatorname{Bl}_Z W_0\) and projection \(p:P(N_Z)\to Z\), the new degree-three summand is the image of \(j_*p^*H^1(Z)\), with Tate twist \((-1)\). A point centre contributes nothing in degree three. Excision and the projective-bundle formula give, after all blowups,

\[
\begin{aligned}
H^2(W,\mathbf Q)
&\simeq H^2(X,\mathbf Q)\oplus\mathbf Q(-1)^b,\\
H^3(W,\mathbf Q)
&\simeq \pi^*H^3(X,\mathbf Q)\oplus
\mathcal A,\qquad
\mathcal A=\bigoplus_j H^1(Z_j,\mathbf Q)(-1).
\end{aligned}
\tag{10}
\]

The projection onto the first summand in degree three is \(\pi_*\). All these maps respect rational Hodge structures.

Away from \(\mathcal P\), the map is semismall. Its relevant proper supports there are curves; a point with a one-dimensional fibre is not relevant, since \(2<3\). The curve contribution is the [semismall permutation-cover summand of de Cataldo–Migliorini, Theorem 3.4.1 and §3.2](https://arxiv.org/pdf/math/0006187#page=18). At a point \(p\in\mathcal P\), the additional perverse degrees are \(-1,0,1\). The degree-zero point term contributes

\[
\mathcal P_p=H_3(D_p,\mathbf Q)(-3)
\]

to \(H^3(W)\); the adjacent perverse degrees contribute the surface-component classes in \(H^2(W)\) and their relative-Lefschetz partners in \(H^4(W)\). This is the explicit threefold-resolution calculation in [de Cataldo–Migliorini, §2.4, pp. 704–705, including part (c)](https://www.numdam.org/item/10.1016/j.ansens.2005.07.001.pdf#page=12). Their purity theorem makes \(\mathcal P_p\) a pure weight-three Hodge structure. Since \(D_p\) has complex dimension at most two, its only possible pure degree-three types, after this duality twist, are \((2,1)\) and \((1,2)\). The term uses the actual entire reduced fibre, not the first cohomology of the separate normalized surface components.

Consequently the [Hodge-compatible support decomposition, Theorems 2.2.1 and 2.2.3(a)](https://www.numdam.org/item/10.1016/j.ansens.2005.07.001.pdf#page=10), gives

\[
\begin{aligned}
H^2(W,\mathbf Q)
&\simeq IH^2(Y,\mathbf Q)\oplus\mathbf Q(-1)^e,\\
H^3(W,\mathbf Q)
&\simeq IH^3(Y,\mathbf Q)
\oplus\bigoplus_{E:\,\dim f(E)=1}H^1(B_E,\mathbf Q)(-1)
\oplus\bigoplus_{p\in\mathcal P}\mathcal P_p.
\end{aligned}
\tag{11}
\]

The local system on a curve stratum is the permutation representation on the geometric irreducible fibre components, each of Hodge type \((1,1)\). Its intermediate extension is the finite pushforward from the smooth completed component cover. Connected components correspond to the exceptional primes with curve image. Over each \(p\in\mathcal P\), the rank of the degree-two point term is the number of irreducible surface components of \(D_p\). These account for all the remaining exceptional primes, giving the exponent \(e\) in (11). No rationality assumption on a curve fibre is needed, and its first cohomology is not a separate curve-support summand.

Set

\[
\mathcal E=
\bigoplus_{E:\,\dim f(E)=1}H^1(B_E,\mathbf Q)(-1)
\oplus\bigoplus_{p\in\mathcal P}\mathcal P_p
\subset H^3(W,\mathbf Q)
\tag{12}
\]

using a Hodge-compatible splitting in (11). Every Hodge type of \(\mathcal E\) is \((2,1)\) or \((1,2)\). The image of \(\pi_*\mathcal E\) is a rational sub-Hodge structure of \(H^3(X)\) of those types, so (3) forces

\[
\pi_*\mathcal E=0,\qquad \mathcal E\subset\mathcal A.
\tag{13}
\]

Consequently

\[
IH^3(Y,\mathbf Q)
\simeq H^3(W,\mathbf Q)/\mathcal E
\simeq H^3(X,\mathbf Q)\oplus(\mathcal A/\mathcal E).
\tag{14}
\]

The category of polarizable rational pure Hodge structures is semisimple. Thus \(\mathcal A/\mathcal E\) is a direct factor of \(\mathcal A\), of dimension \(2(a-G-\tau)\). After undoing the Tate twist, the correspondence between polarizable weight-one rational Hodge structures and abelian varieties up to isogeny gives the asserted factorization. In particular \(G+\tau\le a\). Taking Hodge dimensions in (10)–(11) proves (9).

Normality and projectivity of \(Y\) suffice for this argument. Cohen–Macaulayness, rational singularities, a Cartier canonical divisor, and a bound for \(R^1f_*\mathcal O_W\) are not hypotheses.

Taking \(\pi=\operatorname{id}_X\) gives \(a=0\). Thus every projective birational contraction of a source satisfying (3) has \(IH^3(Y)\simeq H^3(X)\), rational component-cover curves, and \(b_3(D_p)=0\) for every two-dimensional fibre. This concerns actual fibre cohomology. It does not replace that condition by vanishing irregularity of each surface normalization.

In particular, a normal elliptic del Pezzo cone cannot be the entire exceptional fibre of a primitive type-II contraction on such a source: its actual third Betti number is two, as recorded in [the elliptic-divisor calculation](primitive-transition.md#elliptic-divisor), using Rossi's Theorem 5.7. The point-supported term, rather than an unsupported injection from the resolution irregularity, supplies this exclusion. It is a generic-period statement, not an exclusion on every Calabi–Yau threefold.

## Counting the actual first-image contribution

In (1), only the first blowup at each \(C_i\) contributes to (10) in degree three. The second centre is rational, and all remaining centres are points. Hence

\[
b=2s+k+N,\qquad a=s,\qquad
\mathcal A=\bigoplus_{i=1}^sH^1(C_i,\mathbf Q)(-1).
\tag{15}
\]

In the present whole-base branch, two-dimensional fibres are excluded separately, rather than silently discarded from (11). Every prescribed \(\pi\)-exceptional divisor has positive-dimensional \(f\)-image, by the restrictions of \(M\) computed in [the whole-base theorem](first-image-curvilinear-defect-bound.md#every-curvilinear-layer-remains-in-the-resolution). If a strict transform of an original prime \(Q\subset X\) had point image, the hyperplanes through that point would give at least \(r-1\) independent sections in \(H^0(X,H-Q)\). This contradicts the actual atomicity bound \(h^0(X,H-Q)\le1\), since \(r\ge122\). A two-dimensional fibre would contain one of these prime divisors, so none occurs and \(\tau=0\).

The same whole-base theorem identifies precisely which prescribed blowup divisors are \(f\)-exceptional:

* The \(s\) strict transforms \(D_i\) of the first elliptic exceptional divisors map to the normalized lines \(\ell_i\simeq\mathbf P^1\).
* Over a residual point \(q\), the first \(n_q-1\) point-exceptional divisors are ruled surfaces mapping to a line.
* The adjacent surfaces \(G_i\), the final point-exceptional divisor over each \(q\), and the \(k\) initial point-exceptional planes have two-dimensional images.

The component cover of every divisor in the first two items is rational. For \(D_i\), the generic fibre is elliptic, but the cover used in (11) labels its single irreducible component and is the base line \(\ell_i\), not the elliptic curve \(C_i\). For an earlier point-exceptional ruling, the transformed first bundle is its ruling class; its image and connected component cover are again \(\mathbf P^1\).

Therefore

\[
e=e_0+s+N-t,\qquad G=G_0.
\tag{16}
\]

Substituting (15)–(16) into (9) proves (5), while (14) proves (6). This retains every curvilinear layer instead of replacing the complete ideal by its reduced support.

## Relation to the finite coherent defect

The [finite-defect theorem](first-image-curvilinear-defect-bound.md#whole-base-hypothesis-and-bound) bounds the entire finite-support subsheaf

\[
\mathcal T_0\subset R^1f_*\mathcal O_W,\qquad
u=\ell(\mathcal T_0)
\le\frac{81\beta^2+41\beta}{2}.
\tag{17}
\]

Equation (17) is compatible with (5)–(6), but does not eliminate their \(H^3(X)\) summand. There is no separate point-supported term in (11) into which all of the source's complex moduli could be placed. Special-point topology can instead be part of \(IH^3(Y)\) itself.

For example, whenever the established high-Chern bound \(\beta\le5\) applies in this whole-base branch, (2) forces \(s=0\). Then there are no residual points on adjacent elliptic surfaces, \(t=N=0\), and

\[
\boxed{
IH^3(Y,\mathbf Q)\simeq H^3(X,\mathbf Q),\qquad
G_0=0,\qquad
ih^{1,1}(Y)=\rho(X)+k-e_0.
}
\tag{18}
\]

Thus every component cover of an original exceptional prime is rational, while the entire third-cohomology Hodge structure survives in the first image. The image's smaller hyperplane degree and bounded finite coherent defect have not supplied a reduction of this middle-Hodge contribution.

More generally, if \(\rho(X)\le R\) and \(\beta\le B_0\), then

\[
ih^{1,1}(Y)\le R+B_0,\qquad
h^{2,1}(X)\le ih^{2,1}(Y)
\le h^{2,1}(X)+\frac{B_0}{7}.
\tag{19}
\]

Here \(s+k+t\le\beta\), since \(N\ge t\). On this bounded-rank, bounded-base-budget collection, bounding the original Hodge sum is therefore equivalent to bounding \(ih^{2,1}(Y)\). The finite-length bound (17) leaves exactly that target uncontrolled.

The retained [small-transition theorem](cdv-small-transition-loss.md) separately bounds cumulative positive Hodge-sum loss by the initial Picard number minus two, and the [backward theorem](deformation-saturated-backward-bound.md) bounds actual ancestors of bounded endpoints. Neither establishes universal endpoint reachability. The present comparison likewise makes no smoothing or universal degeneration claim: it isolates the middle intersection cohomology which a further first-image or transition argument must control.
