# Null-prime support of a foliation destabilizer

Research date: 2026-10-16. Status: new global divisor-face and foliation consequence, pending separate mathematical review. The conclusion excludes transverse destabilizers when the smooth threefold has no normal-null prime. It does not establish an Euler sign for the remaining semistable or ray-aligned nonfree case.

## Divisor-face theorem

Let $X$ be a smooth projective threefold, let $n\ne0$ be a nef real divisor class with $n^2\equiv0$, and fix an ample class $H$. Define

$$
\mathcal F_n=\overline{\operatorname{Eff}}^1(X)\cap(nH)^\perp,
\qquad
\mathcal C_n=\operatorname{Cone}\{[B]:B\text{ is prime and }nBH=0\}.
$$

The cone on the right consists of finite nonnegative real combinations. Then

$$
\boxed{\mathcal F_n=\mathbf R_{\ge0}n+\mathcal C_n.}
\tag{1}
$$

In particular, if no prime divisor is numerically trivial for $n$, then

$$
\boxed{\overline{\operatorname{Eff}}^1(X)\cap(nH)^\perp
=\mathbf R_{\ge0}n.}
\tag{2}
$$

The prime condition $nBH=0$ is equivalent to $n|_B\equiv0$. This can be checked after resolving the normalization of $B$: the pullback of $n|_B$ is nef and has zero pairing with the pullback of the ample class; adding a small ample class upstairs, or using surface Hodge index, gives numerical triviality.

To prove (1), take $D\in\mathcal F_n$ and use the divisorial Zariski decomposition

$$
D=P_\sigma(D)+N_\sigma(D)=P+Z.
\tag{3}
$$

Here $P$ lies in the closed movable divisor cone and $Z$ is an effective real divisor with finite support. These are the standard decomposition properties recorded in [Lehmann, Proposition 3.3 and Definition 3.4](https://arxiv.org/pdf/1103.0440#page=10). Both $nHP$ and $nHZ$ are nonnegative, so both vanish. Each prime in $Z$ is therefore $n$-null.

Movability gives $HP^2\ge0$: for a movable integral divisor two general members have an effective intersection cycle, and the inequality passes to nonnegative sums and limits. On the other hand, the ample Hodge-index form

$$
q_H(A,B)=HAB
$$

has signature $(1,\rho(X)-1)$. The nonzero nef class $n$ is isotropic. Its orthogonal complement is negative semidefinite with radical $\mathbf Rn$. Thus $nHP=0$ gives $HP^2\le0$, and equality forces $P=tn$. Pseudoeffectivity and $nH^2>0$ imply $t\ge0$. This proves the forward inclusion in (1). Every term on its right is pseudoeffective and annihilated by $nH$, proving the converse.

This numerical-dimension-one statement uses the nondegenerate ample form $q_H$. It differs from the numerical-dimension-two [closed divisor null face](closed-divisor-null-face.md), where the radical of the degenerate form $q_D$ survives. Formula (1) neither asserts a finite list of null primes nor identifies the closed null face of the curve cone.

## Application to the smooth foliation residual

Keep the smooth simply connected nonabundant setting of [Foliation destabilizer and a curve budget](foliation-boundary-hn-budget.md). Thus $\mathcal F$ is a canonical codimension-one foliation, $E=T_{\mathcal F}$ is reflexive of rank two,

$$
N=\det E^*,\qquad n=c_1(N),\qquad
n^2\equiv0,\quad c_2(X)n=c_2(E)n=0.
$$

Write $N=M^r$, where $M$ is the primitive positive generator of the Picard lattice on the ray of $n$, and $r\ge1$. Fix an integral ample $H$, put $b=nH^2$, and take

$$
\alpha_\varepsilon=(n+\varepsilon H)H,
\qquad 0<\varepsilon<2/b.
$$

If $E$ is unstable for this multipolarization, its saturated destabilizing line $L\subset E$ has $\ell=c_1(L)$ satisfying

$$
n\ell\equiv0,
\qquad -b/2<\ell H^2\le0.
\tag{4}
$$

The cited curve-budget theorem proves (4). A further global input is that $-\ell$ is pseudoeffective. Indeed, $L$ is saturated in $T_X$, hence contraction gives a torsion-free rank-one image of $\Omega_X^1\to L^*$ with determinant $L^*$. Generic cotangent positivity for $K_X\equiv0$ makes this determinant pseudoeffective, in the form of [Lazić–Peternell, Theorem 2.10](https://epiga.episciences.org/4276/pdf). This is the same determinant-positivity input used in the accepted [graded one-form argument](graded-one-form-connection.md#input).

Combining (1) and (4) gives

$$
\boxed{-\ell=tn+\sum_i z_i[B_i],\qquad
t,z_i\ge0,\quad n|_{B_i}\equiv0.}
\tag{5}
$$

In particular, every destabilizer whose class is not proportional to $n$ forces the existence of an actual $n$-null prime divisor. This assertion needs no foliation terminalization or passage to a singular model.

If the smooth $X$ has no such prime, then $-\ell\in\mathbf R_{\ge0}n$. Numerical triviality of a line bundle on this simply connected strict Calabi–Yau is triviality, and the primitive-ray lattice identification gives

$$
\boxed{L\simeq M^{-a},\qquad a\in\mathbf Z,\quad 0<a<r/2.}
\tag{6}
$$

Here $a=0$ is impossible because $H^0(X,T_X)=0$, while the strict upper inequality is exactly destabilization in (4). Consequently,

$$
\boxed{r\le2\quad\Longrightarrow\quad
E\text{ is }\alpha_\varepsilon\text{-semistable}
\quad(0<\varepsilon<2/b).}
\tag{7}
$$

The exponent in (7) is measured against the primitive Picard-ray generator; replacing $M$ by an arbitrary chosen power would lose this conclusion.

## Nonfree curve consequence

Under the same absence of null primes, every unstable sheaf has an exact sequence

$$
0\longrightarrow M^{-a}\longrightarrow E
\longrightarrow I_\Gamma M^{a-r}\longrightarrow0,
\qquad 0<a<r/2,
\tag{8}
$$

where $\Gamma$ is empty or a pure Cohen–Macaulay curve. Put

$$
k=c_2(E)H,\qquad
\lambda=\operatorname{length}\mathcal Ext^1(E,\mathcal O_X).
$$

The line in (8) is, in fact, the maximal destabilizing line for every ample multipolarization, not only the one used to obtain it. To see this, let $\beta$ be such a curve class and put $m=c_1(M)$. Any saturated line $L'\subset E$ different from $M^{-a}$ at the generic point maps nontrivially to the quotient in (8). Consequently

$$
M^{a-r}\otimes(L')^{-1}\simeq\mathcal O_X(A)
\quad\text{for some effective divisor }A,
$$

and therefore

$$
\mu_\beta(L')=(a-r)m\beta-A\beta
\le(a-r)m\beta<-a\,m\beta
=\mu_\beta(M^{-a}).
\tag{8a}
$$

The strict inequality uses $r>2a$ and $m\beta>0$. A saturated line with the same generic image is the same line. Thus $M^{-a}$ is the unique first Harder–Narasimhan term for every ample multipolarization.

In particular, in the absence of null primes, if boundary instability occurs for one ample $H$, then the resulting line destabilizes for every ample polarization. Conversely, boundary semistability for one ample $H$ rules out boundary instability for every other ample $H$. The latter statement concerns sufficiently small parameters $\varepsilon$ in each of the stated intervals; it does not assert semistability everywhere in the ample cone.

The exact identities of the cited curve-budget theorem specialize to

$$
\boxed{H[\Gamma]=k,\qquad n[\Gamma]=0,\qquad
\lambda=-2\chi(\mathcal O_\Gamma)=2p_a(\Gamma)-2.}
\tag{9}
$$

If $H$ is very ample and $\lambda>0$, the Cohen–Macaulay curve genus bound gives

$$
\boxed{k\ge4,\qquad \lambda\le k(k-3).}
\tag{10}
$$

Thus the transverse degree-two survivor from the earlier curve-budget note is excluded in the absence of null primes. More generally, combining (10) with the established locally free incidence sign gives

$$
\boxed{e(X)<0,\ k\le3
\quad\Longrightarrow\quad
E\text{ is }\alpha_\varepsilon\text{-semistable}.}
\tag{11}
$$

Indeed $e(X)<0$ forces $\lambda>0$ by the [locally free incidence theorem](incidence-kernel-isotropy.md), and instability would contradict (10).

The empty-curve case in (8) is excluded when $e(X)\le0$. If $\Gamma=\varnothing$, the extension class lies in

$$
\operatorname{Ext}^1(M^{a-r},M^{-a})
=H^1(X,M^{r-2a})=0.
$$

The final equality is the accepted acyclicity of all nonzero ray powers. Hence $E\simeq M^{-a}\oplus M^{a-r}$, whose two positive two-form twists have degrees $a$ and $r-a$. This is compatible only with the split branch, where [the strict incidence theorem](split-foliation-euler-sign.md) gives $e(X)\ge2$. In particular the empty-curve case is excluded when $e(X)\le0$. No empty-curve exclusion without that Euler assumption is asserted.

## A mixed differential identity

There is a further global constraint on the line field in (8). Let

$$
\omega\in H^0(X,\Omega_X^1\otimes M^r),\qquad
v\in H^0(X,T_X\otimes M^a)
$$

define $\mathcal F$ and the inclusion $M^{-a}\subset E$. Fix a nowhere-vanishing volume form $\Omega$ and write $f=\operatorname{div}_\Omega v$ in a local frame of $M$. Then

$$
\boxed{\mathcal L_v\omega=\frac ra f\omega.}
\tag{12}
$$

For a frame change with $v'=u^av$ and $\omega'=u^r\omega$, the tangency $\omega(v)=0$ gives

$$
\mathcal L_{v'}\omega'
=u^{a+r}\bigl(\mathcal L_v\omega+r\,v(\log u)\omega\bigr),
\qquad
f'=u^a\bigl(f+a\,v(\log u)\bigr).
$$

Therefore $\mathcal L_v\omega-(r/a)f\omega$ is a global one-form of twist $M^{r+a}$. The [entire graded one-form bound](graded-one-form-connection.md) permits only the occupied twist $r$. Since $a>0$, the new form vanishes, proving (12).

In particular the local flows of $v$ preserve the foliation singular ideal. In coordinates, if $\omega=\sum_i w_i\,dx_i$, then (12) says

$$
v(w_i)=\frac ra f w_i-\sum_jw_j\,\partial_i v^j,
$$

so the ideal generated by the $w_i$ is preserved. This identity applies to the single two-form case; a second two-form is not needed.

## Remaining gap

Equations (5)–(12) constrain actual global destabilizers using pseudoeffectivity, absence of null primes, the primitive normal exponent, and nonabundance. They do not replace $\Gamma$ by the foliation singular curve $C$. In particular, (9) allows a positive-genus curve $\Gamma$ to support a nontrivial Serre extension, even though all nonzero powers of $M$ are acyclic. The contribution supported on $\Gamma$ is not killed by line-bundle cohomology.

The numerical face theorem extends by the same pushforward argument to suitable canonical models, but the displayed sheaf and Chern calculations here are asserted on smooth $X$. Removing null primes by crepant contraction may produce singularities and does not automatically transport (7) or (11) to the resulting reflexive tangent sheaf. That transfer, or an exclusion of the curve in (8), remains an additional task.

No estimate for $\lambda$ or a horizontal determinant defect is being promoted to an Euler sign. The general nonfree semistable case and the ray-aligned nonfree unstable case with $k\ge4$ remain open.
