# Integral nef repair from a normal member

Date: 2026-11-01. Ninth-batch deduction. An actual integral normal member suffices for the repair previously proved for a Du Val member. The essential additional input is Yau's canonical-cycle inequality for an isolated surface hypersurface singularity. Together with the actual Cartier intersection budget, it forces every negative curve to avoid every non-Du-Val singular point. The repair therefore operates only in the Du Val region, preserves one fixed minimal resolution, and leaves all noncanonical germs unchanged. New deductions await separate mathematical review.

## Actual input and output

Retain the elliptic curve blowup and divisor from [elliptic-du-val-repair.md](elliptic-du-val-repair.md):

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,
\qquad P=\pi^*H_X,\qquad E=\operatorname{Exc}(\pi),
\qquad M=P-E,\qquad Q=P-2E.
$$

Here $X$ is a smooth strict projective CY threefold, $C$ is a smooth elliptic curve with $H_XC=1$ and $\deg N_{C/X}=0$, and $K_W=E$. Assume only

$$
\boxed{M\text{ is nef},\qquad V:=H_X^3>45,\qquad
S\in|Q|\text{ is integral and normal}.}
\tag{1}
$$

The surface is automatically Gorenstein, since it is a Cartier hypersurface in the smooth threefold. No canonical or log canonical singularity hypothesis is imposed.

**Theorem.** A finite sequence $g:T\to W$ of ordinary blowups along smooth rational curves produces an integral nef-big Cartier divisor $A$, the strict transform of $S$, satisfying

$$
\boxed{A^3=V-12,\qquad K_TA^2=4,\qquad
K_T+A=g^*M,\qquad \operatorname{vol}(K_T+A)=V-3.}
\tag{2}
$$

The surface $A$ remains normal. Every blowup centre avoids its current non-Du-Val singular points, and the corresponding germs of the original $S$ remain unchanged. The complete degree-one section space is transported through every step, and the complete adjoint ring is $R(W,M)$. In the notation of [adjoint-cube.md](adjoint-cube.md),

$$
\boxed{\beta(X)\le V-3,\qquad \gamma(X)\le2V-20.}
\tag{3}
$$

The proof neither resolves the untouched noncanonical points nor assumes that arbitrary crepant curve blowups preserve normality. The latter assertion is false without a local restriction, as explained below.

## The canonical cycle and the actual intersection budget

Let $f:\widetilde S\to S$ be the minimal resolution and set

$$
H=f^*K_S=f^*(M|_S),\qquad
B=f^*(K_W|_S),\qquad s=V-5.
$$

The curve-blowup intersection formula and projection formula give

$$
\boxed{H\text{ nef-big},\qquad H^2=s>40,\qquad
B^2=-1,\qquad HB=3.}
\tag{4}
$$

Both $H$ and $B$ are pullbacks of Cartier divisors on $S$. In particular,

$$
\boxed{HZ=BZ=0\quad\text{for every }f\text{-exceptional cycle }Z.}
\tag{5}
$$

The second orthogonality in (5) is essential. Keeping only the square and the $H$-degree of $B$ would lose the exclusion proved below.

Write the canonical divisor formula as

$$
K_{\widetilde S}=H-Z_K.
\tag{6}
$$

The canonical cycle $Z_K$ is effective and integral. For completeness, every irreducible exceptional curve $F$ on the minimal resolution satisfies

$$
K_{\widetilde S}F=2p_a(F)-2-F^2\ge0.
$$

The only possible negative case would be a smooth rational $(-1)$-curve, excluded by minimality. The exceptional intersection matrix is negative definite with nonnegative off-diagonal entries. Its inverse is entrywise nonpositive, so the discrepancy coefficients are nonpositive. They are integral because $S$ is Gorenstein. Moreover, on a connected exceptional fibre either they all vanish or they are all strictly negative: a zero coefficient adjacent to a negative coefficient would give negative canonical intersection. The zero case is exactly a Du Val point. Thus $\operatorname{Supp}(Z_K)$ is precisely the union of exceptional fibres over the non-Du-Val points. This is also [Yau, Proposition 2.1, p.755](https://homepages.math.uic.edu/~yau/35%20publications/The%20Multiplicity.pdf#page=4).

## The two numerical types of a negative curve

The following argument applies at every stage of the construction once (4)–(6) and the adjoint pullback identity have been preserved.

Let $D\subset S$ be an integral curve with $QD<0$, and let $\overline D$ be its strict transform on $\widetilde S$. Put

$$
k=H\overline D\ge0,\qquad
m=B\overline D,\qquad z=Z_K\overline D\ge0.
$$

Since $QD=k-m<0$ and the degrees are integral, $m\ge k+1$. Adjunction on the smooth surface gives

$$
\overline D^2=2p_a(\overline D)-2-k+z\ge-k-2.
\tag{7}
$$

Apply the negative definite Hodge-index form on $H^\perp$ to $B-(3/s)H$ and $\overline D-(k/s)H$. The same numerical calculation as in the Du Val repair yields

$$
s(m^2-k-2)\le k^2+6km+9k+18.
\tag{8}
$$

If $m\ge2$, use $0\le k\le m-1$ to obtain

$$
s\le\frac{7m^2+m+10}{m^2-m-1}\le40,
$$

contrary to (4). Hence $k=0$ and $m=1$. Hodge index gives $\overline D^2<0$, so (7), with its exact adjunction equality, forces

$$
\boxed{
\overline D\simeq\mathbf P^1,\qquad
(\overline D^2,Z_K\overline D)=(-2,0)\ \text{or}\ (-1,1).
}
\tag{9}
$$

The second alternative is the only new numerical possibility compared with a Du Val member. The first alternative avoids $\operatorname{Supp}(Z_K)$, and therefore its image avoids every non-Du-Val point.

## Yau's inequality excludes the noncanonical encounter

**Lemma.** Under (4)–(6), no negative curve has the second type in (9).

**Proof.** Suppose $\overline D^2=-1$ and $Z_K\overline D=1$. The curve meets the exceptional fibre of exactly one non-Du-Val point $p$. Let $Z_f$ be that fibre's fundamental cycle, and put

$$
d=-Z_f^2,\qquad r=\overline D Z_f\ge1.
$$

The exact input is [Stephen S.-T. Yau, *The Multiplicity of Isolated Two-Dimensional Hypersurface Singularities: Zariski Problem*, American Journal of Mathematics 111 (1989), 753–767, Theorem 3.7, p.765](https://homepages.math.uic.edu/~yau/35%20publications/The%20Multiplicity.pdf#page=14). On the minimal resolution of any isolated normal surface hypersurface singularity, his exceptional canonical divisor $K$ satisfies

$$
-K\ge(-Z_f^2-2)Z_f.
$$

With our sign convention $Z_{K,p}=-K$, this is

$$
\boxed{Z_{K,p}\ge(d-2)Z_f.}
\tag{10}
$$

It requires no ellipticity hypothesis. Intersecting (10) with the nonexceptional curve $\overline D$ gives $1\ge(d-2)r$, so $d\le3$. Negative definiteness of the span of $\overline D$ and $Z_f$ gives $d>r^2$. Consequently

$$
r=1,\qquad d\in\{2,3\}.
\tag{11}
$$

Now use the full Cartier information. The negative Gram matrix of this span and the intersections with $B$ are

$$
G=\begin{pmatrix}1&-1\\-1&d\end{pmatrix},
\qquad (B\overline D,BZ_f)=(1,0).
$$

Both cycles are $H$-null. The squared norm of the projection of $B-(3/s)H$ to their span, for the positive form obtained by negating intersection, is therefore

$$
(1,0)G^{-1}\binom10=\frac d{d-1}\ge\frac32.
$$

Its total squared norm is only $1+9/s<3/2$. This is impossible. $\square$

The local inequality and its application are also recorded in [canonical-cycle-curve.md](canonical-cycle-curve.md). The conclusion is

$$
\boxed{
QD<0\ \Longrightarrow\
H\overline D=0,\quad B\overline D=1,\quad
\overline D^2=-2,\quad Z_K\overline D=0.
}
\tag{12}
$$

In particular every negative curve avoids every non-Du-Val point. Neither a bound for the singularity multiplicity nor a separation assumption on whole connected components of $\operatorname{Null}(H)$ is needed.

## The curve is a smooth ambient centre

Although $\overline D$ is smooth by (12), its image still requires an argument at the Du Val points it meets. Fix such a point $q$ and let $Z_q$ be its fundamental cycle. Then

$$
Z_q^2=-2,\qquad HZ_q=0.
$$

The nonzero effective divisor $\overline D+Z_q$ is $H$-null. Thus

$$
0>(\overline D+Z_q)^2=-4+2\overline D Z_q,
$$

which forces $\overline D Z_q=1$ whenever the curve meets this fibre. For a rational double point, the maximal ideal pulls back to $\mathcal O_{\widetilde S}(-Z_q)$; the image multiplicity of the smooth nonexceptional curve is therefore one. See [Brevik, *Curves on normal rational cubic surfaces*, Proposition 5.3, p.91](https://msp.org/pjm/2007/230-1/pjm-v230-n1-p05-s.pdf#page=20), whose local statement applies to any rational double point, and the references given in [elliptic-du-val-repair.md](elliptic-du-val-repair.md).

There is a unique preimage point and simple contact with the exceptional fibre. The map $\overline D\to D$ is consequently an isomorphism, and $D$ is a smooth rational curve in the ambient threefold. Equations (12) give

$$
K_WD=1,\qquad QD=-1,\qquad
\deg N_{D/W}=2g(D)-2-K_WD=-3.
\tag{13}
$$

The same statement applies with $W,Q$ replaced by their current transforms.

## The blowup stays in the Du Val region

At stage $i$, blow up one negative curve:

$$
\rho_i:T_{i+1}=\operatorname{Bl}_{D_i}T_i\longrightarrow T_i,
\qquad F_i=\operatorname{Exc}(\rho_i),\qquad
S_{i+1}=\rho_i^*S_i-F_i.
\tag{14}
$$

Normality makes $S_i$ generically smooth along $D_i$, so the displayed divisor is its actual strict transform. The canonical formula gives

$$
\boxed{K_{T_{i+1}}+S_{i+1}
=\rho_i^*(K_{T_i}+S_i).}
\tag{15}
$$

By (12), a neighborhood of $D_i$ in $S_i$ has only Du Val singularities. In that neighborhood the pair $(T_i,S_i)$ is purely log terminal by inversion of adjunction. Equation (15) preserves its discrepancies and has zero exceptional boundary coefficient. Hence the new coefficient-one surface is normal and klt there, and is Du Val because it is Gorenstein. This is precisely the local argument already used in the Du Val repair; [Kollár, *Families of varieties of general type*, Theorem 11.17.1](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf#page=417) supplies inversion of adjunction. Outside the centre, the surface is unchanged. In particular, no non-Du-Val germ is altered.

The restricted surface map is crepant and modifies only the Du Val region. Its minimal resolution is therefore the same fixed $\widetilde S$: locally this is uniqueness of the minimal Du Val resolution, while elsewhere the map is an isomorphism. In particular the pulled-back canonical divisor $H$ and the cycle $Z_K$ in (6) remain unchanged.

Put

$$
B_i=f_i^*(K_{T_i}|_{S_i}),\qquad
Z_i=f_{i+1}^*(F_i|_{S_{i+1}}).
$$

The ideal of the centre becomes invertible on this fixed resolution. Thus $Z_i$ is an effective integral cycle, has coefficient one on the strict transform of $D_i$, and has all its other components over the Du Val points met by $D_i$. It avoids $\operatorname{Supp}(Z_K)$. The update is

$$
\boxed{B_{i+1}=B_i+Z_i,\qquad
Z_i^2=-2,\qquad B_iZ_i=1,\qquad HZ_i=0.}
\tag{16}
$$

Indeed, using $S_iD_i=-1$, $K_{T_i}D_i=1$ and $\deg N_{D_i/T_i}=-3$, the exceptional intersection formula gives

$$
Z_i^2=-S_iD_i+\deg N_{D_i/T_i}=-2,
\qquad B_iZ_i=K_{T_i}D_i=1.
$$

These identities preserve $B_i^2=-1$ and $HB_i=3$. Since $B_{i+1}$ is again an actual Cartier pullback, it is orthogonal to every exceptional cycle for $f_{i+1}$. All hypotheses used to prove (12) therefore hold again. This closes the induction: a later negative curve cannot newly enter the untouched noncanonical region.

The ambient intersections are also preserved:

$$
\begin{aligned}
S_{i+1}^3-S_i^3
&=-3S_iD_i+\deg N_{D_i/T_i}=0,\\
K_{T_{i+1}}S_{i+1}^2-K_{T_i}S_i^2
&=-K_{T_i}D_i+2S_iD_i-\deg N_{D_i/T_i}=0.
\end{aligned}
\tag{17}
$$

## Finite termination

There are only finitely many $H$-null curves on the smooth surface $\widetilde S$. A Kodaira decomposition of the nef-big $H$ puts each such curve into the support of one fixed effective divisor. Their numerical classes are independent and have negative definite intersection matrix: a numerical relation could be separated into disjoint effective divisors with equal class, which would give a nonnegative square in $H^\perp$, contradicting Hodge index.

Let $\Lambda$ be the integral lattice generated by those $H$-null curves disjoint from $\operatorname{Supp}(Z_K)$. Each is a smooth rational $(-2)$-curve, by (6) and adjunction. Every correction $Z_i$ in (16) lies in $\Lambda$. The orthogonal complement of $\Lambda$ in the class of $B_i$ stays fixed, while the square of its projection to $\Lambda_{\mathbf R}$ stays fixed by (16). A bounded sphere in a coset of a negative definite integral lattice contains only finitely many lattice points.

For a fixed ample divisor $A_0$ on $\widetilde S$, every step strictly increases $A_0B_i$ because $Z_i$ is nonzero and effective. Thus no projected lattice point can recur, and the process terminates. The argument requires neither a bound for the number of operations nor a bound for the rank of the lattice.

At termination the effective Cartier divisor $A=S_N$ has nonnegative intersection with every curve it contains. Its intersection with a curve outside it is already nonnegative, so $A$ is nef. Initially $Q^3=V-12$ and $K_WQ^2=4$; (17) gives their final values. The positive cube makes $A$ big. Equation (15) gives $K_T+A=g^*M$, whose volume is $M^3=V-3$.

Every complete section of $S_i$ vanishes along $D_i$, since $\mathcal O_{D_i}(S_i)\simeq\mathcal O_{\mathbf P^1}(-1)$. Hence the whole degree-one section space is transported under (14). Equation (15), with the usual pushforward of the structure sheaf under a smooth blowup, identifies every graded piece of the adjoint ring. This proves (2)–(3).

## Why unrestricted crepant extraction was not sufficient

The preceding exclusion is needed even though (15) is a crepant identity. Here is the exact local normality test, independent of the global intersection budget.

Let $S=(f=0)$ be a normal surface in a smooth threefold, and let a smooth curve $D\subset S$ have local ideal $(x,y)$, with parameter $t$ along $D$. At a singular point $p$, write the quadratic part as

$$
f_2=ax^2+bxy+cy^2+dxt+eyt;
$$

there is no pure $t^2$ term because $f\in(x,y)$. In the curve-blowup chart $y=xv$, the strict equation is $F=f(x,xv,t)/x$. Along the exceptional fibre over $p$, its two possibly nonzero first derivatives are

$$
F_x=a+bv+cv^2,\qquad F_t=d+ev.
\tag{18}
$$

If $\operatorname{mult}_pS=2$, these polynomials are not both zero, and the strict surface is smooth at the generic point of that exceptional $\mathbf P^1$. If $\operatorname{mult}_pS\ge3$, both vanish identically and the strict surface is singular along that entire generic exceptional curve. The other chart gives the same test. Away from these fibres the map is an isomorphism on the surface, since $D$ is Cartier in its smooth locus. The integral strict surface is a hypersurface, hence $S_2$; Serre's criterion therefore proves

$$
\boxed{\text{The strict surface is normal near the inverse image of }D
\iff \operatorname{mult}_pS=2\text{ at every singular }p\in D.}
\tag{19}
$$

Even a normal crepant extraction through a noncanonical point need not be dominated by the original minimal resolution. Blowing up a smooth point on a discrepancy-$-1$ exceptional component introduces an exceptional curve of discrepancy zero. The positivity argument that forbids extra blowups over a Du Val minimal resolution is unavailable there. These local phenomena are developed in [canonical-cycle-curve.md](canonical-cycle-curve.md).

The actual theorem avoids both problems by proving that its centres never meet a noncanonical point. It does not infer normality or a fixed resolution merely from the crepant formula.

## Remaining gate

The surface-member requirement is now an actual integral normal member, rather than a smooth, Du Val, or log canonical member. Its normality along every fixed base curve still needs proof in any application. Once it holds, isolated noncanonical hypersurface singularities impose no further gate for this integral nef repair.

The resulting divisor lies on a smooth birational model with nontrivial canonical divisor. The unchanged-trace obstruction to recovering a smaller complete polarization on a CY model remains. Thus this theorem gives the stated adjoint and canonical-minimum comparisons; it does not by itself bound $V$, $\gamma$, or the original Hodge sum.
