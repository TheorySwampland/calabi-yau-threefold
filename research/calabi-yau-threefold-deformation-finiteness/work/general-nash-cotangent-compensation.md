# Cotangent compensation by fractional modification

Date: 2026-10-27. Status: a new geometric initial certificate that does not require a finite complete intersection cover. It applies to an actual prepared negative part whose support is SNC and whose negative restriction is nef and big on every component. The construction changes an actual rank-three cotangent extension on a root stack by finitely many elementary transformations. Its normalized charge approaches a nonnegative value as the root order increases. The general case with square-zero surface restrictions, or singular and nonnormal support, remains open. The deductions await independent mathematical review.

## Result

Let \(Y\) be a projective canonical threefold with \(K_Y\sim0\), isolated singularities, and a smooth strict projective crepant resolution. Let \(D\) be a rational effective movable class, and choose a prepared model
\[
f:X\longrightarrow Y,
\qquad L=f^*D=P+N,
\qquad N\ge0,
\qquad -N\text{ is }f\text{-nef}.
\tag{NH1}
\]
Write \(N=\sum_i n_iE_i\) on its positive support. Suppose that
\[
\sum_iE_i\text{ is SNC},
\qquad
H_i=-N|_{E_i}\text{ is nef and big for every }i.
\tag{NH2}
\]
In particular each \(E_i\) is smooth and projective. No complete intersection, quotient, finite uniformization, or free conormal presentation is assumed for the corresponding germs of \(Y\).

For the full-exceptional endpoint \(X\dashrightarrow X_r\to T\) of the actual positive part, with \(P_r=g^*\beta\), one has
\[
\boxed{c_Y(D)\ge\widehat c_2(T)\beta\ge0.}
\tag{NH3}
\]
The same nonnegativity holds on the closure of the set of movable classes possessing such certificates. This does not assert that (NH2) can be achieved for every movable class by changing its prepared model.

The theorem can be used point by point. At other disjoint point fibers one may retain a previously constructed actual cotangent tower with a nonnegative leading initial charge, including the [finite complete intersection cover tower](general-cotangent-hull-compensation.md#result) and the single-prime certificate. The new construction changes the tower only near the fibers satisfying (NH2). Their leading lower bound tends to zero, while the other fixed positive contributions remain in (NH3).

The main new ingredient is a local extension theorem: when (NH2) holds, any rank-three reflexive sheaf has an extension on a sufficiently fine root stack whose normalized charge against \(N\) is at least \(-C_N/R^2\). It is proved by actual elementary transformations and a global weighted energy; simultaneous semistability of all component restrictions is not required.

## What the Nash extension retains

For an arbitrary isolated Gorenstein germ \(Y\subset\mathbb C^n\), the ordinary differential pullback
\[
B=(f^*\Omega_Y^1)^{**}
\tag{NH4}
\]
is a legitimate rank-three reflexive extension of the cotangent bundle on the puncture. A smooth model dominating the Nash blowup instead supplies a locally free tautological rank-three quotient of the ambient cotangent bundle. Both are actual extensions; taking a Nash graph does not make the relation module free on the original germ.

The generic saturated relation flag retains the exact initial identity
\[
\begin{aligned}
\Theta(B)N
&:=\left(-\operatorname{ch}_2(B)+\frac16c_1(B)^2\right)N\\
&=\frac12\sum_jNJ_j^2+\frac16NJ^2
-NZ_{\mathrm v}-NW-NP_{\mathrm h},
\qquad J=\sum_jJ_j.
\end{aligned}
\tag{NH5}
\]
Here \(P_{\mathrm h}\) is the horizontal codimension-two degeneracy cycle of the actual relation flag, \(Z_{\mathrm v}\) is its vertical defect, and \(W\) is the final hull-width cycle. The [syzygy calculation](general-cotangent-syzygy-defect.md) and [fixed-module criterion](general-cotangent-relation-compensation.md#what-the-general-relation-flag-still-measures) establish this formula, including the final rank-one ideal quotient.

Relative anti-nefness and the supported-square form control every term in (NH5) except \(-NP_{\mathrm h}\). There is no universal polar-degree estimate in this note. In particular, the relation-module syzygies and horizontal defect have not been replaced by virtual ranks or local Ext lengths.

On a smooth Nash model, if \(B\) is the tautological quotient of rank three, the same obstruction can be expressed using Grassmannian classes:
\[
\Theta(B)=\frac13\bigl(2\sigma_{1,1}(B)-\sigma_2(B)\bigr),
\qquad
\sigma_{1,1}=c_2(B),\quad
\sigma_2=c_1(B)^2-c_2(B).
\tag{NH6}
\]
Separate effectivity of the two Schubert classes does not compare them. The proof below obtains a favorable extension by changing its actual lattice. It does not assert positivity of the unmodified Nash quotient.

## A general cotangent extension ceiling

Fix (NH1) and its full-exceptional endpoint. Let
\[
p:\mathcal X\longrightarrow X
\tag{NH7}
\]
be a proper morphism from a smooth Deligne–Mumford threefold stack, generically an isomorphism, with trivial generic stabilizer, and an isomorphism away from the original point fibers. The examples needed below are root stacks along an SNC exceptional divisor. A composition with an ordinary resolution is also allowed, provided the positive higher direct images have the vertical support described below.

Let \(B\) be an actual rank-three reflexive sheaf on \(\mathcal X\), with its specified identification with the pulled-back cotangent bundle off those fibers. Set
\[
F=p^*N,
\qquad
\Gamma_N(B)=\int_{\mathcal X}\Theta(B)F,
\qquad
\Theta(B)=-\operatorname{ch}_2(B)+\frac16c_1(B)^2.
\tag{NH8}
\]
The determinant is exceptional, with its punctured trivialization fixed by the volume form on \(Y_{\mathrm{reg}}\).

For \(3\mid m\), form the actual normalized tower
\[
A_m=\left(\operatorname{Sym}^mB\otimes(\det B)^{-m/3}\right)^{**},
\quad r_m=\binom{m+2}{2},
\quad a_m=\binom{m+3}{4}.
\tag{NH9}
\]
In codimension at most two,
\[
c_1(A_m)=0,
\qquad -\operatorname{ch}_2(A_m)=a_m\Theta(B).
\tag{NH10}
\]
These are Chern identities for an actual reflexive sheaf, irrespective of the relation-module presentation of the original germ.

The [odd Riemann–Roch argument](general-cotangent-hull-compensation.md#equivariant-odd-riemannroch) applies to the proper virtual line class \(\alpha_N=(\mathcal O(N)-\mathcal O(-N))/2\), after scaling \(N\) to be integral. Its pullback has rank zero and trivial stabilizer character on every inertia component. The identity component contributes \(-a_m\Gamma_N(B)+O(m^2)\). A nonidentity inertia surface uses only weighted \(\operatorname{ch}_0(A_m)=O(m^2)\) and \(\operatorname{ch}_1(A_m)=O(m^3)\); inertia curves need only the rank, and inertia points contribute zero. The point singularities of a reflexive sheaf cannot change those degrees.

Consequently, for the derived class \(K_m=Rp_*A_m\),
\[
-\operatorname{ch}_2(K_m)N
=a_m\Gamma_N(B)+O_{B,p,N}(m^3).
\tag{NH11}
\]
The identity term uses ordinary Chern classes of the smooth stack. Its possibly nontrivial canonical class appears only in a rank term because \(c_1(A_m)=0\). The relevant relative stack Riemann–Roch formula is [Edidin, Theorem 4.19 and Corollary 5.3](https://arxiv.org/pdf/1205.4742#page=21).

Now use the actual reflexive sheaf
\[
H_m=(p_*A_m)^{**}.
\tag{NH12}
\]
For a root-stack coarse map, higher direct images vanish by tameness. For the allowed resolution compositions, \(R^1p_*A_m\) is supported on vertical curves and \(R^2p_*A_m\) on points. The hull-width cycle is also vertical. The exact [pushforward correction](general-local-depth-chern-charge.md#finite-cover-pushforward-correction), with invariant pushforward interpreted locally on stack charts, gives
\[
\begin{aligned}
-\operatorname{ch}_2(H_m)N
&=-\operatorname{ch}_2(K_m)N
-N[R^1p_*A_m]_2-N[H_m/p_*A_m]_2\\
&\ge a_m\Gamma_N(B)-O(m^3).
\end{aligned}
\tag{NH13}
\]
No identification of \(H_m\) with the ordinary reflexive pullback of the downstairs symmetric module is required. Its fixed punctured identification is precisely what is used next.

The bulk identity and the full-exceptional transport ledger are
\[
\begin{aligned}
-\operatorname{ch}_2(H_m)L&=a_mc_Y(D),\\
a_m\bigl(c_Y(D)-\widehat c_2(T)\beta\bigr)
&=-\operatorname{ch}_2(H_m)N+Q_m+R_m,
\qquad Q_m,R_m\ge0.
\end{aligned}
\tag{NH14}
\]
Here the endpoint ADE correction is retained. Divide by \(a_m\) and let \(m\to\infty\). This proves the useful universal ceiling
\[
\boxed{
\Gamma_N(B)\le c_Y(D)-\widehat c_2(T)\beta
}
\tag{NH15}
\]
for every actual extension under consideration, without assuming its initial charge is nonnegative. The endpoint and \(\beta\) depend on \(P\), not on the chosen extension.

## An actual fractional Hecke step

Assume (NH2), and let \(p_R:\mathcal X_R\to X\) be the simultaneous root stack of order \(R\) along the positive support of \(N\). Write \(\mathcal E_i\) for its root divisors, so \([\mathcal E_i]=p_R^*[E_i]/R\). Put
\[
h_i=N^2E_i>0,
\qquad d_i=NE_i^2,
\qquad t=R^{-1}.
\tag{NH16}
\]
Since distinct exceptional surfaces meet in effective vertical curves,
\[
h_i=n_i d_i+\sum_{j\ne i}n_jNE_iE_j\le n_i d_i.
\tag{NH17}
\]
Thus every \(d_i\) is positive.

A rank-three reflexive \(B\) restricts to a torsion-free sheaf on the smooth stack surface \(\mathcal E_i\). A torsion-free quotient \(Q\) of rank \(q=1\) or \(2\) defines an actual elementary transformation
\[
0\longrightarrow B'\longrightarrow B
\longrightarrow (i_i)_*Q\longrightarrow0.
\tag{NH18}
\]
The kernel is reflexive by the depth lemma. Its restriction retains the conormal twist of \(Q\); no curve quotient is discarded by an additional hull operation.

Normalize the surface integrals by the generic stabilizer order:
\[
\mu_i(F)=\frac{R}{\operatorname{rk}F}
\int_{\mathcal E_i}c_1(F)p_R^*H_i.
\]
Closed-immersion Riemann–Roch gives the exact change
\[
\boxed{
\Gamma_N(B')-\Gamma_N(B)
=tq\bigl(\mu_i(B|_{\mathcal E_i})-\mu_i(Q)\bigr)
-\frac{t^2q(3-q)}6d_i.
}
\tag{NH19}
\]
This is a fractional step in the coarse exceptional divisor, realized by an ordinary elementary transformation on the root stack. It retains both the quotient determinant and the quadratic normal contribution.

## Simultaneous balancing

The full argument is given in [the fractional balancing theorem](general-point-fiber-log-charge.md#simultaneous-fractional-balancing). Its quantitative input is the surface estimate
\[
R\int_{\mathcal E_i}\Theta(B|_{\mathcal E_i})
\ge-\frac{3}{8h_i}w_i^2,
\qquad
w_i=\mu_{i,\max}-\mu_{i,\min}.
\tag{NH20}
\]
It follows by applying the orbifold Bogomolov inequality to the Harder–Narasimhan factors, the Hodge index theorem to their determinant differences, and the variance bound for numbers in an interval. The generic \(\mu_R\)-gerbe is handled by its character decomposition and a tautological line twist; the other root structures along intersection curves remain present. The nef-and-big version follows by stable perturbation and a Jordan–Hölder filtration. Primary sources for the underlying inequalities are [Jiang–Kundu, Theorem 1.1 and Remark 3.3](https://arxiv.org/pdf/2104.10614#page=3) and [Langer, Theorem 3.13 and Lemma 2.1](https://ems.press/content/serial-article-files/26645#page=11).

Define the fixed constant
\[
C_N=\frac38\sum_i\frac{n_i d_i^2}{h_i}.
\tag{NH21}
\]
If \(\Gamma_N(B)<-C_N/R^2\), (NH20) implies \(w_i>d_i/R\) for at least one component. Its final Harder–Narasimhan quotient has rank \(q\le2\) and satisfies
\[
\mu_i(B|_{\mathcal E_i})-\mu_i(Q)\ge\frac13w_i.
\tag{NH22}
\]
Equation (NH19) then strictly increases \(\Gamma_N\).

Fix an integer \(b>0\) with \(bN\) integral. Stabilizer orders of \(\mathcal X_R\) divide \(R^3\), so integral zero-cycle degrees, and hence the charges, have bounded denominators:
\[
\Gamma_N(B)\in\frac1{6bR^3}\mathbb Z.
\tag{NH23}
\]
Start with \(B=p_R^*\Omega_X^1\), or any other actual rank-three extension, and perform an improving transformation whenever its charge is below \(-C_N/R^2\). A strictly increasing sequence in the fixed lattice (NH23) cannot remain below that fixed threshold. Finitely many steps therefore produce \(B_R\) with
\[
\boxed{\Gamma_N(B_R)\ge-C_N/R^2.}
\tag{NH24}
\]
Transformations on one component may destabilize another. The single weighted charge and its rational lattice control the entire process, so separate componentwise termination arguments are unnecessary. This is a local extension construction; its termination does not use the global ceiling (NH15).

Apply (NH15) to \(B_R\), and then let \(R\to\infty\). This proves (NH3). The order of the limits is explicit: for each fixed \(R\), choose the finite actual extension \(B_R\); first take the symmetric degree \(m\to\infty\) in (NH14), and only then take \(R\to\infty\). No uniform \(O(m^3)\) estimate as the root order varies is needed.

## The square-zero boundary

The condition \(N^2E_i>0\) is not a reformulation of anti-nefness. Actual negative parts can have square-zero restrictions, even on a smooth crepant model. The inequality (NH20) needs its positive denominator. Bogomolov still holds for a sheaf that is semistable for a nonzero nef square-zero class; what fails is this quantitative conversion from a small slope width to a small negative discriminant.

There is a direct surface calibration. On \(\mathbb P^1\times\mathbb P^1\), with ruling classes \(u,v\), take an order-\(R\) root along a smooth divisor of class \(u\), put \(H=v\), and let
\[
A_{R,k}=u/R+kv,
\qquad
F_{R,k}=\mathcal O(A_{R,k})\oplus\mathcal O(-A_{R,k})\oplus\mathcal O.
\]
These are actual bundles on the surface root stack. They satisfy
\[
c_1(F_{R,k})=0,
\qquad w_H(F_{R,k})=2/R,
\qquad \int\Theta(F_{R,k})=-2k/R.
\tag{NH25}
\]
Thus determinant normalization and width \(O(R^{-1})\) alone give no lower bound independent of the remaining determinant direction. This is not a cotangent example for a canonical threefold and not a counterexample to a coupled point-fiber theorem.

The exceptional square matrix can be positive definite while some \(N^2E_i\) vanish. Indeed its scaled matrix is a graph Laplacian plus a nonnegative diagonal, with a positive diagonal contribution in each connected block. This controls global exceptional divisor coefficients. Harder–Narasimhan determinant classes in \(\operatorname{Pic}(E_i)\) need not come from those global divisors, so this matrix alone does not exclude (NH25).

## The remaining descent problem

For rational \(N\), relative semiampleness gives
\[
q:X\longrightarrow Z,
\qquad N=q^*N_Z,
\qquad -N_Z\text{ is ample over }Y.
\tag{NH26}
\]
Exactly the surfaces with \(N^2E_i=0\) have image of dimension at most one under this contraction. Every surviving surface has big induced polarization. This identifies a possible route to remove the quantitative degeneracy.

However, the surviving divisors on \(Z\) may be singular or nonnormal. Their restriction sheaves and elementary transformations must account for conductor data and the quotient singularities along curves. Resolving them again reintroduces components with square-zero polarization. No theorem transferring the balancing construction across this contraction has been established here.

Similarly, replacing an arbitrary exceptional boundary by an SNC resolution does not automatically prove (NH2): the pullback of \(-N\) has zero degree on the new resolution fibers. Those components cannot be discarded from the charge ledger merely because they were introduced by an auxiliary modification.

For equality, (NH24) gives an asymptotically nonnegative extension charge, with root order allowed to grow. It does not supply a fixed strictly positive local functional, a flat actual extension at finite root order, or vanishing of local depth defects. Ordinary quotient equality and the unresolved square-zero descent remain separate problems. The theorem above is a new geometric positivity mechanism for non-LCI germs under (NH2), rather than a resolution of unrestricted Calabi–Yau deformation finiteness.
