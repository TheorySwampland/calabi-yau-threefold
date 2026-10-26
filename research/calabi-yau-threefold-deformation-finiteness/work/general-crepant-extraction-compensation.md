# Chern compensation through a crepant partial extraction

Date: 2026-10-27. Status: a derived extension of movable orbifold Chern positivity through a quotient partial model with a nonnegative exceptional surface coefficient; an exact obstruction to applying ordinary positivity inductively; and a finite relative-model lemma with strict positivity of the cube of every nonzero real effective anti-nef exceptional divisor over isolated points. These deductions await independent mathematical review. A suitable partial model and coefficient certificate have not been constructed for every canonical starting target.

## A partial-extraction criterion

Let \(Y\) be a projective \(\mathbb Q\)-factorial canonical threefold with \(K_Y\sim0\), admitting a smooth strict projective Calabi–Yau crepant resolution. Suppose that there is a projective crepant birational morphism

\[
h:W\longrightarrow Y
\tag{CE1}
\]

with the following properties:

* \(W\) has only quotient singularities.
* The morphism is an isomorphism outside finitely many points \(y_1,\ldots,y_s\), and the reduced fiber over \(y_j\) is an integral divisor \(E_j\).
* On the canonical smooth stack \(\mathcal W\to W\), the reduced inverse image \(\mathcal E_j\) of each \(E_j\) is a smooth divisor.

Different \(\mathcal E_j\) are disjoint. The source \(W\) may be singular along them, and their inverse images on a smooth crepant resolution may have several intersecting prime divisors. Define

\[
\theta_j=
\int_{\mathcal E_j}
\left(c_2(T_{\mathcal E_j})-\frac13c_1(T_{\mathcal E_j})^2\right).
\tag{CE2}
\]

**Theorem.** If \(\theta_j\ge0\) for every \(j\), then

\[
\boxed{
\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{CE3}
\]

This is the orbifold functional defined by the quotient structure in codimension two. There is no assumption that \(Y\) itself has quotient singularities at the points \(y_j\), and no equation annihilating its singular curves is imposed.

There is a quantitative form. Let \(r:X_H\to W\) be the global Hilbert resolution of the canonical stack and set \(f=h\circ r\). For rational \(D\) with a movable effective multiple, write

\[
f^*D=P_0+N_0,
\qquad
N_0=\sum_j n_j\widetilde E_j+\sum_\lambda b_\lambda F_\lambda,
\tag{CE4}
\]

where \(F_\lambda\) are \(r\)-exceptional, and \(\widetilde E_j\) are strict transforms. For the full-support nef endpoint \(X_H\dashrightarrow X_q\to T\), with nef descended class \(\beta\), the proof gives

\[
\boxed{
\widehat c_2(Y)D
\ge \widehat c_2(T)\beta+\sum_j n_j\theta_j
\ge\sum_j n_j\theta_j.
}
\tag{CE5}
\]

The endpoint contracts all original \(f\)-exceptional divisorial valuations, as in [the full-support construction](general-canonical-escape-cost.md#keeping-the-full-original-exceptional-divisor). This retains the original \(D\); the extraction is not used to replace it by an unrelated downstairs class.

## The centered logarithmic tower

Put \(\mathcal E=\sum_j\mathcal E_j\) and \(\mathcal A=\Omega_{\mathcal W}^1(\log\mathcal E)\). This is a rank-three vector bundle, with determinant \(\mathcal O_{\mathcal W}(\mathcal E)\). For positive \(m\) divisible by three, define the actual vector bundle

\[
\mathcal V_m=
\operatorname{Sym}^m\mathcal A
\otimes\mathcal O_{\mathcal W}(-m\mathcal E/3).
\tag{CE6}
\]

Let \(r_m=\binom{m+2}{2}\) and \(a_m=\binom{m+3}{4}\). Centering the three Chern roots by their average gives

\[
\operatorname{rk}\mathcal V_m=r_m,
\qquad c_1(\mathcal V_m)=0,
\qquad
-\operatorname{ch}_2(\mathcal V_m)=a_m\Theta,
\tag{CE7}
\]

where disjointness of the boundary components gives

\[
\Theta=c_2(T_{\mathcal W})+\frac23\sum_j\mathcal E_j^2.
\tag{CE8}
\]

Indeed the logarithmic residue sequence gives \(\operatorname{ch}_2(\mathcal A)=-c_2(T_{\mathcal W})-\tfrac12\sum_j\mathcal E_j^2\). Centering subtracts \(c_1(\mathcal A)^2/6\) from its second character. The symmetric-power identity for a centered rank-three bundle then gives (CE7).

Apply the universal-cluster transform for \(r:X_H\to W\) to \(\mathcal V_m\), obtaining a vector bundle \(B_m\) of rank \(r_m\). The [exceptional support proof](general-canonical-escape-cost.md#an-exceptional-support-growth-estimate) applies unchanged: the weighted rank of (CE6) is \(O(m^2)\), and its weighted first Chern character is \(O(m^3)\). The determinant twist has degree linear in \(m\), so it preserves these bounds. Consequently

\[
\operatorname{ch}_2(B_m)F_\lambda=O(m^3).
\tag{CE9}
\]

The [odd Euler-pairing calculation](general-canonical-escape-cost.md#the-leading-orbifold-chern-coefficient), now using (CE7), gives for every rational Cartier divisor \(H\) on \(W\)

\[
-\operatorname{ch}_2(B_m)r^*H
=a_m\Theta H+O(m^2).
\tag{CE10}
\]

All constants concern the fixed geometry. The proof uses the universal transform after forming (CE6); no tensor compatibility of that transform is asserted.

Adjunction gives \(N_{\mathcal E_j/\mathcal W}\simeq K_{\mathcal E_j}\). The tangent sequence therefore gives

\[
c_2(T_{\mathcal W})\mathcal E_j
=\int_{\mathcal E_j}\left(c_2(T_{\mathcal E_j})-c_1(T_{\mathcal E_j})^2\right),
\qquad
\mathcal E_j^3=\int_{\mathcal E_j}c_1(T_{\mathcal E_j})^2.
\]

Thus \(\Theta E_j=\theta_j\). Write \(r^*E_j=\widetilde E_j+\sum_\lambda e_{j\lambda}F_\lambda\). Combining (CE9) and (CE10) gives

\[
-\operatorname{ch}_2(B_m)\widetilde E_j
=a_m\theta_j+O(m^3),
\qquad
-\operatorname{ch}_2(B_m)N_0
=a_m\sum_jn_j\theta_j+O(m^3).
\tag{CE11}
\]

The integral in (CE2), rather than the smooth coefficient \(12-4E_j^3/3\), is what survives partial extraction.

## Keeping the original bulk and endpoint

Since \(h(E_j)\) is a point, \((h^*D)E_j^2=0\). Also \(h\) is an isomorphism away from finitely many points, so

\[
\widehat c_2(W)h^*D=\widehat c_2(Y)D.
\tag{CE12}
\]

For ample \(D\), this follows by taking a general divisor section avoiding those points; linearity gives it for every rational divisor. Therefore (CE10) gives

\[
-\operatorname{ch}_2(B_m)f^*D
=a_m\widehat c_2(Y)D+O(m^2).
\tag{CE13}
\]

Outside the full \(f\)-exceptional divisor, the bundle \(B_m\) is \(\operatorname{Sym}^m\Omega_{X_H}^1\): both the logarithmic modification and the determinant twist have disappeared. The full-support endpoint consequently has reflexive pushforward \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\). The second-Chern-character flop cost and the Du Val surface charge are nonnegative by [the transport and endpoint proof](general-canonical-escape-cost.md#applying-the-charge-at-the-canonical-endpoint).

Using that proof with (CE11) and (CE13), and dividing by \(a_m\sim m^4/24\), gives (CE5). The orbifold Chern pairing at the nef canonical endpoint is nonnegative. Passing from rational movable effective generators by linearity and continuity gives (CE3).

If every \(\theta_j>0\), the same estimate gives a useful real equality reduction:

\[
\boxed{
D\in\overline{\operatorname{Mov}}(Y),\quad
\widehat c_2(Y)D=0
\quad\Longrightarrow\quad
h^*D\in\overline{\operatorname{Mov}}(W),\quad
\widehat c_2(W)h^*D=0.
}
\tag{CE14}
\]

To see this, take ambient rational effective movable approximants \(D_\nu\to D\). Equation (CE5) forces every \(n_{\nu,j}\to0\). Pushing the movable positive part on \(X_H\) to \(W\) gives the movable class \(h^*D_\nu-\sum_jn_{\nu,j}E_j\), which converges to \(h^*D\). Equation (CE12) gives the zero pairing. This does not assert nefness on \(W\), and uses no continuity of the divisorial negative part.

## A finite-cover certificate

Suppose that each smooth stack surface \(\mathcal E_j\) admits a finite étale surjective morphism of degree \(d_j\) from a smooth del Pezzo surface \(S_j\). A quotient-stack presentation \(\mathcal E_j=[S_j/G_j]\) is one instance. The cover is a cover of stacks; the corresponding map of coarse surfaces may ramify.

With \(k_j=K_{S_j}^2\), Chern-class pullback and integration give

\[
\boxed{
\theta_j=\frac{12-\frac43k_j}{d_j}\ge0.
}
\tag{CE15}
\]

Here \(c_2(S_j)=12-k_j\) and \(1\le k_j\le9\). The inequality is strict unless \(S_j\simeq\mathbb P^2\). Thus (CE3) applies to this entire partial-extraction class, including an original point fiber with several intersecting primes produced by resolving quotient singularities on \(W\). If all covers are nonplane, (CE14) also applies.

This extends the [single smooth-source point-fiber certificate](general-single-fiber-chern-selection.md). It does not assume that the original resolution fiber is irreducible, or that its components are disjoint from the divisors resolving quotient singularities on \(W\).

## The exact obstruction to positivity induction

For a general crepant partial model \(h:W\to Y\), use a common smooth crepant resolution to define the intrinsic functionals \(c_W,c_Y\). Let

\[
Z_W=\sum_{\Gamma\subset\operatorname{Sing}W}\delta_\Gamma\Gamma,
\qquad
Z_Y=\sum_{C\subset\operatorname{Sing}Y}\delta_C C,
\qquad
\delta_C=r_C+1-|G_C|^{-1}.
\]

The [singular-curve comparison](general-canonical-null-selection.md#the-singular-curve-correction) gives the exact identity

\[
\boxed{
\widehat c_2(Y)D
=\widehat c_2(W)h^*D+D\,(h_*Z_W-Z_Y).
}
\tag{CE16}
\]

The pushforward includes the degree of each curve mapping onto a curve downstairs. Curves contracted to points contribute zero. If \(h\) is supported over isolated points, the correction in parentheses vanishes.

Even in that point-supported case, \(h^*D\) need not be movable. If \(h^*D=P+\sum_i a_iE_i\), with \(P\in\overline{\operatorname{Mov}}(W)\), then the induction formula is

\[
\boxed{
\widehat c_2(Y)D
=\widehat c_2(W)P+\sum_i a_i\widehat c_2(W)E_i.
}
\tag{CE17}
\]

Nonnegativity on the movable cone of \(W\) only controls the first term. It supplies no inequality paying a negative second term. Moreover, a new singular curve \(\Gamma\) over one of the original points satisfies

\[
P\Gamma=-\sum_i a_iE_i\Gamma.
\tag{CE18}
\]

For one exceptional prime with \(-E\) relatively ample and \(a>0\), this number is positive. Thus replacing the original pullback by its movable part also loses the new curve-annihilator equations. An intrinsic positivity theorem on that annihilator cannot be substituted into (CE17).

A crepant valuation can be extracted alone with its negative relatively ample, by [Liu, *Optimal bounds for local volumes of threefold singularities*, Proposition 2.17](https://arxiv.org/html/2512.05429v2#S2.SS3). That existence statement does not make the resulting ambient variety smooth, does not make its canonical stack smooth at a nonquotient point, and does not prove (CE2) nonnegative. Those are additional requirements in the criterion above.

## A genuine failure of the universal one-prime coefficient

The coefficient obstruction already occurs on an actual crepant partial extraction with quotient source. In \(\mathbb Z^3\), let

\[
v_1=(1,0,1),\quad v_2=(0,1,1),\quad
v_3=(-1,-5,1),\quad v=(0,0,1).
\tag{CE19}
\]

The cone generated by \(v_1,v_2,v_3\) defines the isolated quotient singularity \(Y_0=\mathbb A^3/\tfrac17(1,5,1)\), since \(7v=v_1+5v_2+v_3\). Star subdivision at \(v\) gives a projective crepant partial extraction \(W_0\to Y_0\) with one exceptional divisor. Its canonical-stack inverse image is \(\mathcal E=\mathbb P(1,1,5)\).

The three affine charts have lattice indices \(1,1,5\); the singular chart is \(\tfrac15(1,1,3)\). In particular the partial source is not smooth. The weighted Euler sequence, with \(H=c_1(\mathcal O_{\mathcal E}(1))\), gives

\[
\int_{\mathcal E}H^2=\frac15,
\qquad c_1(T_{\mathcal E})=7H,
\qquad c_2(T_{\mathcal E})=11H^2.
\]

Consequently

\[
\boxed{
E^3=\frac{49}{5}>9,
\qquad
\widehat c_2(W_0)E=-\frac{38}{5},
\qquad
\theta_E=-\frac{16}{15}<0.
}
\tag{CE20}
\]

This partial model has a smooth projective crepant refinement: after the first subdivision, subdivide at \((0,-1,1)\), then at \((0,-2,1)\). The seven final three-dimensional cones are unimodular, and each subdivision is projective and uses a height-one ray. Thus the failure of the degree-nine and coefficient bounds is realized by a partial model of an actual smooth crepant resolution, rather than by an arbitrary abstract surface.

The calculation is relative and local. Its displayed Chern degrees are restrictions to the proper exceptional stack surface; no global Chern pairing on the nonproper threefold is being assigned. It is not a counterexample to movable Chern positivity: the starting point is a quotient singularity, already handled by the cotangent tower. It shows why the smooth-source single-prime coefficient cannot be imposed at every stage of an extraction induction.

## A finite collection of relative preparation models

There is a useful uniformity statement independent of the coefficient criterion. Let \(f:X\to Y\) be a fixed projective crepant birational morphism, with \(X\) smooth projective. Then \(X\) is of Fano type over \(Y\).

Choose an \(f\)-ample Cartier divisor \(A\). The coherent sheaf \(f_*\mathcal O_X(-A)\) has rank one. For sufficiently ample Cartier \(H\) on \(Y\), it has a nonzero section after twisting by \(H\), giving an effective Cartier divisor

\[
B\sim f^*H-A.
\tag{CE21}
\]

Choose rational \(\varepsilon>0\) small enough that \((X,\varepsilon B)\) is klt. Crepancy gives

\[
-(K_X+\varepsilon B)\equiv_Y\varepsilon A,
\tag{CE22}
\]

which is \(f\)-ample. This constructs the effective log Fano boundary; it does not infer finite generation merely from relative bigness.

On every affine open subset of \(Y\), [BCHM, *Existence of minimal models for varieties of log general type*, Corollary 1.3.1 in arXiv v2, and the accompanying finite chamber statement](https://arxiv.org/pdf/math/0610203v2#page=9), give a Mori dream space over that open subset. Thus there are finitely many marked small modifications and rational polyhedral nef chambers there. A finite affine cover gives finitely many possibilities globally: a marked model over \(Y\) is determined by its local models, and the overlap identifications agreeing with the fixed function field are unique.

In particular, all projective smooth crepant resolutions obtained from \(X\) by flops over this fixed \(Y\) form a finite collection of marked relative models. Every movable rational class whose preparation consists of flops over \(Y\) can be made relatively nef on one of this fixed finite collection. The conclusion concerns models over the fixed contraction base; it does not claim finiteness of all absolute minimal models of \(X\).

## Strict cube on the real anti-nef exceptional cone

Now assume that all exceptional divisors of \(f\) map to isolated points. On any one of the fixed preparation models, set

\[
\mathcal C_f=
\left\{F=\sum_i a_iE_i:\ a_i\ge0,\ -F\text{ is }f\text{-nef}\right\}.
\tag{CE23}
\]

Then

\[
\boxed{F\in\mathcal C_f\setminus\{0\}\quad\Longrightarrow\quad F^3>0.}
\tag{CE24}
\]

First let \(F\) be rational and nonzero. The relative basepoint-free theorem makes \(-mF\) generated over \(Y\) for a sufficiently divisible \(m\): it is relatively nef, the morphism is birational, and \(K_X\) is relatively trivial. Put \(I=f_*\mathcal O_X(-mF)\subset\mathcal O_Y\). At every point in \(f(\operatorname{Supp}F)\), this is a proper primary ideal with radical the maximal ideal, since its cosupport is isolated. Relative generation gives \(I\mathcal O_X=\mathcal O_X(-mF)\).

Factor \(f\) through the normalized blow-up \(Z\) of \(I\), and write \(g:X\to Z\). There is an effective Cartier exceptional divisor \(A_Z\ne0\) on \(Z\), with \(-A_Z\) relatively ample and \(g^*A_Z=mF\). Write \(A_Z=\sum_\mu c_\mu S_\mu\), where the \(S_\mu\) are proper surfaces over those isolated points. Ampleness on each surface gives

\[
m^3F^3=A_Z^3
=\sum_\mu c_\mu\bigl((-A_Z)|_{S_\mu}\bigr)^2>0.
\tag{CE25}
\]

This also shows that \(F\) has positive coefficient on every exceptional prime lying over a point in \(f(\operatorname{Supp}F)\): every such divisorial valuation has positive value on a primary ideal of that point.

By relative Mori dream finiteness, the cone (CE23) is rational polyhedral. Choose rational nonzero generators \(G_1,\ldots,G_t\). For any three effective divisors \(F_1,F_2,F_3\) in this cone,

\[
F_1F_2F_3\ge0.
\tag{CE26}
\]

Indeed expand \(F_1\) into its exceptional prime components. On each proper surface component, both \(-F_2\) and \(-F_3\) are nef, so their intersection is nonnegative. The statement also holds for a singular component by pulling back to a resolution of that surface.

For a nonzero real \(F=\sum_\ell t_\ell G_\ell\), with \(t_\ell\ge0\), equations (CE25) and (CE26) give

\[
F^3\ge\sum_\ell t_\ell^3G_\ell^3>0.
\tag{CE27}
\]

This proves (CE24) for every real class in the cone, not only for negative parts arising from actual decompositions. Compactness of the slice \(\sum_i a_i=1\) then gives a fixed constant \(c_f>0\) such that

\[
F^3\ge c_f\left(\sum_i a_i\right)^3
\qquad(F\in\mathcal C_f).
\tag{CE28}
\]

Taking the minimum over the finite preparation models makes this constant uniform for the fixed original contraction. No such assertion is made for a sequence of unrelated contraction bases.

## The deformation boundary

A deformation can transfer positivity for an individual original divisor when the necessary data actually extend. In a flat projective family of Gorenstein Calabi–Yau threefolds with isolated singularities and smooth crepant resolutions on the fibers being compared, a line bundle \(\mathcal L\) has constant intrinsic Chern pairing, because

\[
c_{Y_t}(\mathcal L_t)=12\chi(Y_t,\mathcal L_t)-2\mathcal L_t^3
\tag{CE29}
\]

and both quantities on the right are constant. Here the intrinsic and orbifold functionals agree. If the sections of a movable multiple \(k\mathcal L_0\) lift to the family, their relative base locus has fiber dimension at most one near the central fiber, so \(\mathcal L_t\) remains movable. Quotient general fibers would then prove nonnegativity on the original class by (CE29).

Neither the required quotient deformation nor the lifting of sections follows from upper semicontinuity alone. There is already a local obstruction to a universal quotient-deformation claim: the anticanonical cone over \(\mathbb F_1\) has miniversal base \(\operatorname{Spec}\mathbb C[t]/(t^2)\), so every deformation over a reduced base preserves its nonquotient germ. The cone has divisor class group of positive rank, unlike an isolated finite quotient singularity. [Gross, *Deforming Calabi–Yau Threefolds*, Example 2.19](https://arxiv.org/pdf/alg-geom/9506022v2#page=22), also realizes this germ on a projective Calabi–Yau threefold. This local observation does not assert an additional global \(\mathbb Q\)-factoriality property for that example.

The unresolved general extraction step is therefore specific: construct a quotient partial model whose actual exceptional stack coefficient satisfies (CE2), or replace that coefficient by a further compensation mechanism. Ordinary movable positivity on intermediate models, a count of extracted primes, and deformation semicontinuity do not by themselves supply that step.
