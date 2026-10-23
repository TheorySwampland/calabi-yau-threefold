# Low-genus fixed curve and quotient selection

Date: 2026-10-23. Status: a simultaneous projective smoothing theorem including elliptic fixed components, an intrinsic polarization on the resulting endpoint, and a restriction on alternative divisorial contractions in the rational branch. These are new deductions; independent review remains pending. Neither endpoint selection nor unrestricted deformation finiteness is proved.

The [intrinsic-endpoint continuation](general-intrinsic-quotient-endpoint.md) excludes primitive divisorial contractions in rank at least three, forces a small contraction when the residual quadratic form is rationally isotropic, and records integral quotient-ancestry restrictions. It does not bound the supporting polarization or remove the single-node smoothing exception.

## Setup

Use the residual symplectic double-map setup of [the persistent involution note](general-persistent-involution-selection.md#setup-and-result). Thus \(X\) is a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), \(H\) is numerically primitive and ample, and the complete rational map of \(H\) has degree two. Its regular symplectic deck involution \(\sigma\) fixes disjoint smooth curves \(C_i\). Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad h=h^{2,1}(X),
\]

\[
g_i=g(C_i),\qquad n=\#\{C_i\},\qquad
e=\#\{i:g_i=1\},\qquad
\gamma=\sum_i(g_i-1).
\tag{1}
\]

Let \(f:X\to Y=X/\langle\sigma\rangle\), and let \(q:Z\to Y\) be the crepant resolution of its transverse \(A_1\) curve singularity. Its exceptional divisors are disjoint smooth ruled surfaces

\[
j_i:E_i\hookrightarrow Z,\qquad p_i:E_i\to C_i.
\]

Put \(h_Y=\dim H^{2,1}(X)^\sigma\). The usual quotient and resolution calculation gives

\[
\rho(Z)=1+n,\qquad h^{2,1}(Z)=h_Y+\sum_i g_i.
\tag{2}
\]

For a persistent involution, \(h_Y=h\) and \(\gamma=h-1\). Persistence is only needed where these last identities are used; the smoothing construction below does not require it.

Choose a primitive ample Cartier class \(A_0\) on \(Y\), and set \(L=q^*A_0\), \(a=A_0^3\), \(c_A=c_2(Z)L\), and \(\delta_i=\deg(A_0|_{C_i})>0\). The [crepant-resolution intersection calculation](general-quasietale-complete-map.md#algebra-on-the-crepant-resolution) gives

\[
L^3=a,\quad L^2E_i=0,\quad LE_i^2=-2\delta_i,\quad
E_i^3=8(1-g_i),\quad c_2(Z)E_i=4(g_i-1),
\tag{3}
\]

and every product containing distinct \(E_i,E_j\) vanishes. A ruling fiber \(f_i\subset E_i\) satisfies \(E_jf_i=-2\delta_{ij}\).

If \(|H|\) is free, \(H=f^*A_0\), and

\[
a=d/2,\qquad c_A=d+c,\qquad \delta_i=HC_i.
\tag{4}
\]

For the nonfree case, the [previous descent calculation](general-persistent-involution-selection.md#transfer-of-the-nonfree-polarization) gives an ample Cartier class \(A_2\) with \(f^*A_2=2H\). Writing \(A_2\equiv mA_0\), one has \(m\in\{1,2\}\). If \(T=\sum_i HC_i\), then

\[
a=\frac{4d}{m^3},\qquad
c_A=\frac{c+3T}{m}\ge d+c>0,\qquad
\delta_i=\frac{2HC_i}{m}.
\tag{5}
\]

In particular \(d\le2a\) in either case.

## Simultaneous positive-genus smoothing

**Theorem.** If every fixed curve has genus at least one, \(Y\) has a projective smoothing to a smooth strict Calabi–Yau threefold \(M\) with

\[
\boxed{\rho(M)=1+e,\qquad
h^{2,1}(M)=h_Y+3\gamma+e.}
\tag{6}
\]

The class \(A_0\) extends to a numerically primitive ample class \(A\) on \(M\), with \(A^3=a\) and \(c_2(M)A=c_A\). For a persistent involution,

\[
\boxed{(h^{1,1}(M),h^{2,1}(M))=(1+e,4h-3+e).}
\tag{7}
\]

This includes mixed elliptic and higher-genus fixed loci. In particular, the nonvanishing \(H^1(K_{C_i}^{\otimes2})\) on an elliptic component does not prevent an actual smoothing.

**Proof.** Contraction with a volume form identifies the map controlling deformation of the ruled divisors with

\[
H^1(T_Z)\longrightarrow
\bigoplus_i H^1(K_{E_i})
\simeq\bigoplus_i H^0(K_{C_i}).
\tag{8}
\]

In Hodge notation it is restriction \(H^{2,1}(Z)\to\bigoplus_iH^{2,1}(E_i)\). This simultaneous map is surjective. Indeed, the Gysin maps satisfy

\[
p_{i*}j_i^*j_{j*}p_j^*=-2\delta_{ij}
\quad\text{on }H^1(C_j,\mathbb C).
\tag{9}
\]

For \(i=j\), this follows from the self-intersection formula and the degree \(-2\) of \(N_{E_i/Z}=K_{E_i}\) on a fiber; for \(i\ne j\), it follows from disjointness. On the \(H^{1,0}\) part, (9) supplies a right inverse to (8), up to the scalar \(-2\).

Choose a direction in \(H^1(T_Z)\) whose image is a nonzero canonical form on every elliptic \(C_i\), and a canonical form with simple zeros on every \(C_i\) of genus at least two. Bogomolov–Tian–Todorov integrates it to a deformation \(Z_t\).

The local ruled-surface deformation calculation has the following concrete effect. A ruling fiber has normal bundle \(\mathcal O\oplus\mathcal O(-2)\), and its leading obstruction section is the canonical form chosen in (8). An elliptic component leaves no contracted curve. A genus-\(g_i\ge2\) component leaves exactly

\[
N_i=2g_i-2
\tag{10}
\]

disjoint reduced \((-1,-1)\)-curves, each in the former fiber class \(f_i\). Their contraction produces ordinary double points. The local input, including reduced nodes for simple zeros, is recorded in [Grzelakowski, *Type III contractions and quintic threefolds*, Theorem 2.6 and Proposition 2.7, pp. 18–19](https://arxiv.org/pdf/2010.13866#page=18); the elliptic disappearance also appears in [Gross, *Primitive Calabi–Yau threefolds*, Theorem 1.3, pp. 6–7](https://arxiv.org/pdf/alg-geom/9512002#page=6). Equation (9) is what makes these choices simultaneous for all components here.

The full contraction deforms with \(Z_t\). To see this projectively, extend \(L\), which is possible because \(H^2(Z,\mathcal O_Z)=0\). A sufficiently large multiple of \(L\) is free, and

\[
H^j(Z,mL)=0\qquad (j>0,\ m>0)
\]

by nef and big vanishing. Its sections extend and generation is open. The resulting relative section ring therefore defines a flat family of contractions \(q_t:Z_t\to Y_t\). Near each \(E_i\), this is the local contraction just described; away from the original exceptional locus it remains an isomorphism. Consequently \(Y_t\) has precisely the nodes in (10) for general small \(t\ne0\).

Every node can be smoothed simultaneously. Within a group \(i\), the \(N_i\ge2\) exceptional curves all have class \(f_i\). Assign coefficients

\[
1,\ldots,1,-(N_i-1)
\]

to that group. Their sum is zero and none vanishes. Combining these relations gives a relation among all exceptional curves with every coefficient nonzero. Friedman's criterion, together with unobstructedness for nodal Calabi–Yau threefolds, gives an actual smoothing of \(Y_t\); see [Rollenske–Thomas, *Smoothing nodal Calabi–Yau \(n\)-folds*, Theorems 1.2–1.3, p. 2](https://arxiv.org/pdf/0810.0141#page=2). An ample line bundle extends because \(H^2(\mathcal O_{Y_t})=0\), so this smoothing is projective. Taking a curve through the original point and the smooth locus of the resulting deformation component also smooths \(Y\). If all \(g_i=1\), the first contraction deformation is already smooth and the nodal step is empty.

For the Hodge count, the number of nodes is \(N=2\gamma\). The fiber classes for the higher-genus groups are independent, by \(E_jf_i=-2\delta_{ij}\), so their span has rank \(r=n-e\). Conifold surgery gives

\[
\rho(M)=\rho(Z)-r,\qquad
h^{2,1}(M)=h^{2,1}(Z)+N-r.
\]

Substituting (2) and \(\sum_i g_i=\gamma+n\) proves (6). The invariance of the polarization and its primitivity are established next. \(\square\)

## Integral polarization through the transition

The use of a primitive class on the endpoint matters for an unpolarized finiteness problem. It is not enough to bound a selected multiple of an ample class.

First, \(q^*A_0=L\) is primitive modulo torsion on \(Z\). Indeed, a putative division \(L=kD\) modulo torsion has \(Df_i=0\) for every exceptional fiber. Every nontrivial fiber of \(q\) is a reduced \(\mathbf P^1\), and \(D\) restricts trivially to it. Cohomology and base change, followed by the evaluation map \(q^*q_*D\to D\), descend \(D\) to a Cartier line bundle on \(Y\). This would divide \(A_0\) modulo torsion, contrary to its choice. Pullback on Picard groups is injective because \(q_*\mathcal O_Z=\mathcal O_Y\). In the free case there is also the direct check that pullback to the blowup of \(X\) sends \(L\) to the primitive class \(H\).

Smooth deformation preserves this primitivity on \(Z_t\). For the conifold step, removing tubular neighborhoods of the exceptional curves and comparing the common boundary \(S^2\times S^3\) gives a natural injection

\[
H^2(M,\mathbb Z)\hookrightarrow H^2(Z_t,\mathbb Z).
\tag{11}
\]

Its image consists of the classes of degree zero on every contracted curve. This follows directly from Mayer–Vietoris: the resolution replaces each boundary by a neighborhood retracting onto \(S^2\), while the smoothing replaces it by a neighborhood retracting onto \(S^3\). The class extended from the ample Cartier polarization on \(Y_t\) maps to \(L\). A numerical division of its endpoint class would divide \(L\), so the endpoint class \(A\) is primitive modulo torsion. No torsion-freeness of the full cohomology is assumed.

For every line bundle descending across the nodes, rational singularities identify its Euler characteristic on \(Z_t\) with the one on \(Y_t\). Flatness then preserves that Euler characteristic under smoothing. Applying this to all tensor powers and comparing Calabi–Yau Riemann–Roch preserves both the cubic intersection and the second-Chern pairing. It proves \(A^3=a\) and \(c_2(M)A=c_A\), as used in (6).

## Endpoint cubic and intrinsic ray

Label the elliptic components by \(1,\ldots,e\). Their integral divisor classes survive on \(Z_t\), although the effective divisors themselves disappear. Each has degree zero on every contracted higher-genus fiber. Thus it descends Cartier across the nodes and extends across the smoothing; denote the resulting class on \(M\) by \(D_i\).

The classes \(A,D_1,\ldots,D_e\) form a rational basis of \(H^2(M,\mathbb Q)\). They need not form an integral basis. Equations (3) and the preceding Riemann–Roch argument give

\[
A^2D_i=0,\qquad AD_i^2=-2\delta_i,\qquad
D_i^3=c_2(M)D_i=0,
\tag{12}
\]

with all mixed products involving distinct \(D_i,D_j\) zero. Therefore

\[
\boxed{
\left(xA+\sum_i y_iD_i\right)^3
=a x^3-6x\sum_i\delta_i y_i^2,\qquad
c_2(M)\left(xA+\sum_i y_iD_i\right)=c_Ax.
}
\tag{13}
\]

Here \(a,c_A,\delta_i\) are all positive. As linear functionals on \(H^2(M,\mathbb R)\),

\[
c_2(M)=\frac{c_A}{a}A^2.
\tag{14}
\]

**Corollary.** The ray \(\mathbf R_{>0}A\) is determined by the unpolarized integral cubic form and second Chern class: it is the unique positive-cube ray whose square is proportional to \(c_2(M)\).

**Proof.** Write \(Q=xA+\sum_i y_iD_i\). If \(Q^2\) is proportional to \(c_2(M)\), pairing with \(D_i\) gives

\[
-4x\delta_i y_i=0\qquad\text{for every }i.
\]

The condition \(Q^3>0\) forces \(x\ne0\), hence every \(y_i=0\); positivity then forces \(x>0\). Conversely (14) supplies the ray. \(\square\)

Consequently, finitely many **unpolarized** deformation types among these endpoints would give finitely many values of \(A^3\): deformation transports the integral cubic and \(c_2\), and the intrinsic ray has a unique primitive integral generator modulo torsion. Equations (4)–(5) would then bound the source volume by \(d\le2A^3\). This conclusion does not require selecting a polarization independently on every endpoint.

The cubic also records a useful obstruction to a proposed fibration argument:

* There is no nonzero real divisor class \(Q\) with \(Q^2=0\). Pairing \(Q^2\) with each \(D_i\) first gives \(xy_i=0\). If \(x=0\), pairing with \(A\) gives \(-2\sum_i\delta_i y_i^2=0\); if \(x\ne0\), all \(y_i\) vanish and \(Q^2A=ax^2\ne0\).
* There is no nonzero nef divisor class \(Q\) with \(c_2(M)Q=0\). Such a class would have \(x=0\), whereas \(AQ^2=-2\sum_i\delta_i y_i^2<0\), contradicting nefness.

In particular the \(D_i\), despite their vanishing cube and Chern pairing, are not nef. The endpoint admits no morphism onto a curve with positive-dimensional fibers, since a pullback divisor from a curve would have square zero. A possible nef cubic-zero class must instead have numerical dimension two and positive Chern pairing. The existence of such a class, and hence an applicable fibration endpoint, has not been established.

If all fixed components are elliptic, persistence gives \(h=1\), and \(M\) is deformation equivalent to the smooth resolution \(Z\), with

\[
(h^{1,1}(M),h^{2,1}(M))=(1+e,1+e).
\]

Even in this particularly small-Hodge branch, neither \(e\) nor \(A^3\) has been bounded here.

## Rational fixed curve and other divisorial contraction

Suppose now that all fixed components have genus at most one, and let \(r\) be the number of rational components. Persistence gives

\[
-r=\gamma=h-1.
\]

Thus \(r\le1\); if a rational component occurs, it is unique and \(h=0\). If all fixed components are rational, there is exactly one and the resolution is rigid with \(\rho(Z)=2\).

There is a useful restriction even when elliptic components are also present. Let \(D\subset Z\) be a prime divisor distinct from all the original \(E_i\). Write its numerical class as

\[
D=\alpha L+\sum_i\beta_iE_i.
\]

Since \(q(D)\) is a surface and \(A_0\) is ample, \(L^2D>0\), hence \(\alpha>0\). A general fiber \(f_i\subset E_i\) is not contained in \(D\), so

\[
Df_i\ge0,\qquad \beta_i=-\frac12Df_i\le0.
\]

Equations (3) now give the strict inequality

\[
\boxed{c_2(Z)D
=\alpha c_A+4\sum_i(g_i-1)\beta_i>0.}
\tag{15}
\]

Every other primitive **divisorial** contraction therefore has smoothable target. Indeed, the possible nonsmoothable type II exceptions are \(\mathbf P^2\) and \(\mathbf F_1\), whose Chern pairings are \(-6\) and \(-4\). The possible nonsmoothable type III exceptions have rational base and exceptional cube \(7\) or \(8\), hence Chern pairing \(-2\) or \(-4\). These are excluded by (15). The exact smoothability statements are [Gross, *Deforming Calabi–Yau threefolds*, corrected 2025 version, Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022v2#page=43) and [Gross, *Primitive Calabi–Yau threefolds*, Theorem 0.4](https://arxiv.org/pdf/alg-geom/9512002#page=4). The original rational ruled divisor has cube \(8\) and Chern pairing \(-4\), so this argument deliberately leaves its contraction unresolved.

There is a quantitative refinement in the free, unique-rational-component case with no elliptic component. Let \(E\) be the sole exceptional divisor, \(W=\operatorname{Bl}_C X\), and \(F\subset W\) its exceptional divisor. The double cover \(p:W\to Z\) is branched along \(E\), so \(E=2B\) for an actual line bundle \(B\), with

\[
p^*L=b^*H,\qquad p^*B=F,
\]

where \(b:W\to X\) is the blowup. Since \(\operatorname{Pic}(W)/\mathrm{tors}\) has basis \(b^*H,F\), pullback proves

\[
\operatorname{Pic}(Z)/\mathrm{tors}=\mathbb ZL\oplus\mathbb ZB.
\tag{16}
\]

For every prime \(D\ne E\), its class is \(uL-vB\), where \(u\ge1\) and \(v\ge0\) are integers. Hence

\[
c_2(Z)D=u(d+c)+2v\ge d+c.
\tag{17}
\]

If \(D\) is the exceptional surface of a primitive type II contraction, then it is a generalized del Pezzo surface, \(\chi(\mathcal O_D)=1\), and \(D^3\ge1\). Riemann–Roch gives

\[
c_2(Z)D=12-2D^3\le10.
\]

Thus

\[
\boxed{\text{an alternative type II contraction forces }d+c\le10.}
\tag{18}
\]

For an alternative type III contraction, rigidity forces its base to be rational: the positive-genus deformation directions of a ruled exceptional divisor would inject into the deformation space of \(Z\). More generally, [Gross, Proposition 1.2](https://arxiv.org/pdf/alg-geom/9512002#page=5) gives the requisite codimension bound for its normalization. Its exceptional divisor then satisfies

\[
D^3=6-\frac12c_2(Z)D
\le6-\frac{d+c}{2}.
\tag{19}
\]

This contraction is smoothable by (15), but (19) gives no uniform source-volume bound: the exceptional cube can become negative.

The unresolved alternatives include a small contraction whose image has a single ordinary double point, and a nonbig real nef boundary ray whose rationality is not known. The single-node exception is exactly the remaining primitive type I exception in [Gross, Theorem 5.1](https://arxiv.org/pdf/alg-geom/9506022v2#page=38). A real cubic-zero boundary ray alone supplies neither an integral semiample divisor nor a fibration. No claim that the other nef boundary must be divisorial is used.

## Consequence and remaining step

Elliptic fixed components no longer obstruct quotient smoothability. They increase the endpoint Picard rank by one each, while leaving a primitive ample ray intrinsically recoverable from the unpolarized cubic/Chern data. Therefore any finiteness theorem for these smooth endpoints, even unpolarized, would bound the original primitive volume.

What is missing is a reason that all such endpoints belong to a class already known to be finite. Their explicit Chern-null directions do not produce nef divisors; their cubic excludes every square-zero class. In the rational branch, alternative divisorial contractions have smoothable target, and type II alternatives already bound the volume in the free rigid case, but the other cone boundary and subsequent transition endpoint remain uncontrolled. Mixed loci containing rational and higher-genus curves are not covered by the positive-genus smoothing theorem or by the sign argument (15).

These are quotient-transition and volume implications. They do not identify the deformation class of the original \(X\) with that of the resolution or the smoothing endpoint.
