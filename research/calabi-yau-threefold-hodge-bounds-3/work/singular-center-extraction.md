# Singular curve extraction and the conductor correction

Date: 2026-11-01. Status: new deduction, pending separate mathematical review. The [sectional-genus minimum](adjoint-cube.md) is the starting point. Normal blowups of connected reduced nodal curves do not provide a new descent: at a least-cube minimum they again require an arithmetic-genus-one centre with zero numerical cost. For a nonnormal blowup, normalization subtracts an explicit conductor intersection from the objective. Producing a centre for which that correction gives a smaller admissible pair remains open.

## Intersection on a singular blowup

Let $T$ be smooth projective and birational to a strict Calabi–Yau threefold, and let $M$ be integral nef-big. Write

$$
a=M^3,\qquad b=K_TM^2,\qquad J=2a+b.
$$

Let $C\subset T$ be a projective local complete intersection curve, possibly nonreduced, with ideal $I$. Set

$$
\pi:Y=\operatorname{Bl}_I(T)\longrightarrow T,\qquad I\mathcal O_Y=\mathcal O_Y(-E),
\qquad L=\pi^*M-wE,
$$

where $w\ge1$ is integral. Assume that $L$ is nef and big. This whole-space nefness is a hypothesis, not a consequence of the numerical formulas below. Put

$$
d=M[C],\qquad k=K_T[C],\qquad
n=\deg\det N_{C/T}=2p_a(C)-2-k.
$$

The final identity is Gorenstein adjunction on the lci curve; degrees and the arithmetic genus include its complete scheme structure. The blowup is integral because its Rees algebra is a subalgebra of the polynomial ring of the integral variety $T$. Locally it is the hypersurface $fu-gv=0$ in $T\times\mathbf P^1$, where $f,g$ generate the regular ideal. It is consequently Gorenstein, with

$$
K_Y=\pi^*K_T+E.
$$

The regular-embedding blowup formulas give

$$
\pi_*E=0,\qquad \pi_*E^2=-[C],\qquad E^3=-n.
$$

These formulas concern the actual Cartier exceptional divisor, including its possible multiplicity. Replacing it by reduced support would change them. General blowup intersection formalism is recorded in the [Stacks Project, blowup formula, Tag 0FVA](https://stacks.math.columbia.edu/tag/0FVA).

First suppose $Y$ is normal. For a smooth resolution $f:W\to Y$, set $N=f^*L$. Every divisor in $K_W-f^*K_Y$ maps to codimension at least two in $Y$, so projection formula gives $K_WN^2=K_YL^2$. No discrepancy sign or rational-singularity assumption is needed. Thus the actual smooth admissible pair $(W,N)$ has

$$
\begin{aligned}
a'&=a-3w^2d+w^3n,\\
b'&=b+2wd-w^2(n+k),\\
J'-J&=(-6w^2+2w)d+(2w^3-w^2)n-w^2k.
\end{aligned}
\tag{1}
$$

Nefness on the effective exceptional Cartier divisor also gives

$$
0\le L^2E=2wd-w^2n,\qquad n\le\frac{2d}{w}.
\tag{2}
$$

If $C$ is reduced, its singular locus is finite. The blowup is smooth over the smooth locus of $C$, and its possible singularities over those finitely many points have dimension at most one. The hypersurface $Y$ is Cohen–Macaulay and regular in codimension one, hence normal. In particular (1) applies to reduced nodal curves without an added normality assumption.

## A connected nodal centre at the minimum

**Theorem.** Let $(T,M)$ attain $\gamma$ with least cube, as in [adjoint-cube.md](adjoint-cube.md). Let $C\subset T$ be a connected reduced nodal lci curve. If the above $L$ is nef-big, then

$$
\boxed{p_a(C)=1,\qquad M[C]=K_T[C]=\deg\det N_{C/T}=0.}
\tag{3}
$$

The smooth-resolution pair has $J'=J$ and $a'=a$.

**Proof.** Since $d\ge0$, equations (1)–(2) and minimality imply

$$
0\le J'-J\le-w^2(2d+k),\qquad k\le-2d.
$$

Consequently

$$
2p_a(C)-2=k+n\le-2d+\frac{2d}{w}\le0.
$$

Connectedness and reducedness give $p_a(C)=h^1(C,\mathcal O_C)\ge0$. Only arithmetic genera zero and one remain.

If $p_a(C)=1$, then $k=-n$. Equations (1)–(2) give

$$
\frac{3w-1}{w^2}d\le n\le\frac{2d}{w}.
$$

For $w\ge2$ this forces $d=0$, hence $n=k=0$. For $w=1$ it gives $n=2d$, $J'=J$ and $a'=a-d$. The least-cube choice forces $d=0$ again.

Suppose $p_a(C)=0$. Then $C$ is a tree of smooth rational components $C_i$. Write

$$
N_{C/T}|_{C_i}\simeq\mathcal O_{\mathbf P^1}(u_i)\oplus\mathcal O_{\mathbf P^1}(v_i),
\qquad d_i=M C_i\ge0.
$$

At least one summand has negative degree. Otherwise tree induction, using evaluation surjectivity at each node, shows that $N_{C/T}$ is globally generated and $H^1(C,N_{C/T})=0$. Embedded deformations are then unobstructed. At every node the normal sheaf maps surjectively to the one-dimensional local smoothing space. Global generation makes each induced linear map on $H^0(C,N_{C/T})$ nonzero; a section outside the finitely many kernels smooths all nodes. At a smooth point of $C$, global generation also makes the universal evaluation map a submersion. Nearby smooth rational deformations therefore cover an open subset of $T$, contradicting nonuniruledness.

The exceptional surface over $C_i$ is $\mathbf P((N_{C/T}|_{C_i})^*)$. Its two distinguished sections have $L$-degrees $d_i-wu_i$ and $d_i-wv_i$, so

$$
u_i,v_i\le\frac{d_i}{w}.
$$

On a component with a negative summand, $u_i+v_i\le d_i/w-1$; on every other component $u_i+v_i\le2d_i/w$. Summing gives

$$
n\le\frac{2d}{w}-1.
\tag{4}
$$

Since $k=-2-n$, equation (1) now gives

$$
\begin{aligned}
J'-J&=(-6w^2+2w)d+2w^3n+2w^2\\
&\le-2w(w-1)(d+w).
\end{aligned}
$$

For $w\ge2$ this is negative. For $w=1$, minimality requires equality, so $n=2d-1$ and $a'=a-d-1<a$. The assumed bigness makes $(W,N)$ admissible, contradicting the least-cube choice. This proves (3). $\square$

The genus-one numerical argument also excludes any integral reduced singular centre of arithmetic genus one with positive $M$-degree, without requiring a node. The theorem is stated for connected nodal curves to keep its genus-zero deformation argument independent of a classification of Gorenstein curve singularities.

## Normalization of a nonreduced-centre blowup

For a nonreduced lci centre, $Y$ need not be normal. Let $\nu:\overline Y\to Y$ be its finite normalization and let $\Delta$ be the effective Weil divisor associated with the divisorial part of its conductor ideal. Finite duality gives, in codimension one,

$$
K_{\overline Y}=\nu^*K_Y-\Delta.
\tag{5}
$$

Only this codimension-one identity is used; neither Cohen–Macaulayness nor a Cartier canonical divisor on the entire normalization is assumed. Locally at each conductor divisor it is the Gorenstein conductor/dualizing-module formula. See [Piene, *Polar classes of singular varieties*, §2, p.261](https://www.numdam.org/item/10.24033/asens.1346.pdf), for the finite-duality formula.

Let $h:W\to\overline Y$ be a smooth resolution, set $\overline L=\nu^*L$ and $N=h^*\overline L$, and put

$$
c=\Delta\,\overline L^2\ge0.
$$

The discrepancy away from the strict transform of $\Delta$ is $h$-exceptional and pairs to zero with $N^2$. The exact smooth-source formula is therefore

$$
\boxed{
\begin{aligned}
a'&=a-3w^2d+w^3n,\\
b'&=b+2wd-w^2(n+k)-c,\\
J'-J&=(-6w^2+2w)d+(2w^3-w^2)n-w^2k-c.
\end{aligned}}
\tag{6}
$$

Normalization supplies an actual negative term, not an unspecified resolution cost. For an actual nef-big ideal extraction, it decreases $J$ precisely when

$$
c>(-6w^2+2w)d+(2w^3-w^2)n-w^2k.
\tag{7}
$$

If equality holds in (7) and $a'<a$, the operation still contradicts the least-cube normalization. At a normalized minimum, the reverse inequality is thus a necessary bound on the conductor intersection of every such actual extraction.

## What a ribbon changes

A locally planar ribbon on smooth support has local ideal $(x,y^2)$ with $x,y$ transverse parameters. Its blowup has normal charts: one is smooth and the other is a transversal $A_1$ surface singularity times the support. Hence there is no divisorial conductor term. Negative arithmetic genus alone does not create a missing normalization correction for this ribbon.

By contrast, the lci ideal $(x^p,y^q)$ with both exponents greater than one has a nonnormal blowup. Put $g=\gcd(p,q)$. Its normalization has one transverse Rees divisor $F$, with

$$
\nu^*E=\frac{pq}{g}F,\qquad
\operatorname{coeff}_F(\Delta)=\frac{pq-p-q+g}{g}.
\tag{8}
$$

The first formula is the ideal's order along the primitive weighted valuation $(q/g,p/g)$; its canonical discrepancy is $p/g+q/g-1$, giving the second formula by (5). Thus applying (1) directly to a nonnormal blowup overcounts the canonical contribution. Equal exponents normalize to an ordinary weighted smooth-curve extraction, recovering the already treated case.

## An anisotropic monomial centre

The conductor correction is real, but unequal fixed monomial weights on a split smooth support still do not give a descent at the normalized minimum.

Let $C\subset T$ be smooth, with $N_{C/T}=L_1\oplus L_2$, and put $n_i=\deg L_i$, $d=MC$, $k=K_TC$. Assume an actual lci thickening $Z$ is given by $(x^p,y^q)$ in compatible transverse coordinates, for positive integers $p,q$, with the two directions corresponding to $L_1,L_2$. Compatibility here includes the induced two sections of the weighted projective normal bundle and the identification

$$
\det N_{Z/T}|_C=L_1^p\otimes L_2^q.
$$

For example, these conditions hold for the indicated monomial ideal in a formal neighborhood identified with that of the zero section of $L_1\oplus L_2$, whenever the thickening is supplied as an actual algebraic subscheme. Splitting of $N_{C/T}$ alone is not an assertion that such a global thickening exists.

Let $Y=\operatorname{Bl}_Z T$, and assume the Cartier divisor $L=\pi^*M-E$ is nef-big. Pull it back through normalization and a smooth resolution, obtaining an admissible pair $(W,N)$. Set

$$
h=\gcd(p,q),\qquad u=pn_1,\qquad v=qn_2,\qquad S=u+v.
$$

The complete scheme has $[Z]=pq[C]$ and normal determinant degree $pqS$. Formula (8) and the conductor identity consequently give

$$
\boxed{
\begin{aligned}
a'&=a-3pq\,d+pqS,\\
b'&=b-pq\,k+(p+q-h)(2d-S),\\
J'-J&=(-6pq+2p+2q-2h)d+(2pq-p-q+h)S-pq\,k.
\end{aligned}}
\tag{9}
$$

To see the conductor term directly, $L^2\nu^*E=pq(2d-S)$ and $\nu^*E=(pq/h)F$, so $\overline L^2F=h(2d-S)$. Multiplying by the conductor coefficient in (8) subtracts $(pq-p-q+h)(2d-S)$ from the formal $b'$ on the nonnormal blowup. This gives exactly (9).

The two sections of $F$ have $\overline L$-degrees $d-pn_1$ and $d-qn_2$. Hence whole-space nefness implies

$$
u\le d,\qquad v\le d.
\tag{10}
$$

**Proposition.** If $(T,M)$ attains $\gamma$ with least cube, this extraction can only satisfy

$$
\boxed{g(C)=1,\qquad d=k=n_1=n_2=0,\qquad a'=a,\quad J'=J.}
\tag{11}
$$

**Proof.** Since $2pq-p-q+h>0$, equations (9)–(10) give

$$
0\le J'-J\le-pq(2d+k),\qquad k\le-2d.
$$

Thus adjunction yields

$$
2g(C)-2=k+n_1+n_2\le-2d+\frac d p+\frac d q\le0.
$$

For a rational support, at least one normal summand is negative, by the nonuniruledness argument used above. Relabel so that $n_2\le-1$, hence $v\le-q$. Substituting $k=-2-n_1-n_2$ into (9), and then using $u\le d$, $v\le-q$, gives

$$
\begin{aligned}
J'-J
&=(-6pq+2p+2q-2h)d
 +(2pq-p+h)u+(2pq-q+h)v+2pq\\
&\le(-4pq+p+2q-h)d-2pq(q-1)+q(q-h).
\end{aligned}
$$

The coefficient of $d$ is strictly negative. If $q\ge2$, the constant is at most $-q(q-1)<0$, because $p\ge1$ and $h\ge1$. If $q=1$, then $h=1$ and the constant is zero. The only remaining possibility is $q=1,d=0$ with equality, which forces $n_1=0$, $n_2=-1$. But then $a'=a-p<a$, contradicting the secondary minimum. Rational support is impossible.

For elliptic support, $k=-n_1-n_2$, so

$$
\begin{aligned}
J'-J
&=(-6pq+2p+2q-2h)d
 +(2pq-p+h)u+(2pq-q+h)v\\
&\le-(2pq-p-q)d.
\end{aligned}
$$

If $(p,q)\ne(1,1)$, the coefficient is strictly negative, forcing $d=0$. Positivity of the coefficients of $u,v$, together with (10), then gives $u=v=0$. If $(p,q)=(1,1)$, equality forces $u=v=d$, and $a'=a-d$; the secondary minimum again gives $d=0$. Equation (11) follows. $\square$

Thus a single split weighted valuation does not evade the smooth-centre obstruction, even though its nonnormal presentation carries a positive conductor. The conductor restores the correct weighted canonical calculation; it cannot be counted as an independent benefit after that calculation has already been made.

## Remaining operation

The possible conductor mechanism requires more general normal-cone geometry, several Rees valuations, or variation of the local ideal along its support, together with actual global nefness. Formula (6) tracks their conductor contribution but neither constructs such an ideal nor proves (7) for one. A sequence of principalizing blowups could also pass through intermediate transforms of $M$ that fail to be nef; the single-step obstruction does not automatically apply to such a sequence whose final transform is nef.

The separate [small-degree adjunction construction](small-degree-adjunction.md) shows why cube one, effectivity, a single reduced base point, and an adjoint-nef endpoint alone cannot bound the invariant. Those conditions occur with arbitrarily large canonical intersection on nonminimal models of a fixed CY threefold. The global minimizing property must enter a successful operation. No bound for $\gamma$ or the original Hodge sum follows from the current note.
