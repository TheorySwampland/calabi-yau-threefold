# Source transfer from the quadruple-contact pencil

Date: 2026-10-28. Starting state: `f2a94a1`. Status: new source comparison and exclusion of the exact global quadruple-contact configuration, with complete proofs below; pending separate mathematical review. The contracted point inventory and all singularities away from the contact curve are retained. No minimum-polarization assumption is imposed on the half-branch class.

## Result and exact hypothesis

Let $X$ be a strict smooth projective Calabi–Yau threefold, and let $R\subset F=\mathbf C(X)$ be an actual non-Galois cubic subfield with a rationally connected smooth projective model. Let $L/R$ be its $S_3$ normal closure. Write the finite normalization over the original source as

$$
q:Z=\operatorname{Norm}_L(X)\to X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad b\in H^0(X,N^2),\qquad B=(b=0)\text{ reduced}.
$$

Use the actual standard anti-invariant section $s\in H^0(X,N)$, so that

$$
t=\frac{\Omega_2-\Omega_3}{\Omega_1}=\frac{s}{y},
\qquad y^2=b,
\qquad u=t^2=\frac{s^2}{b},
\qquad L=F(t).
\tag{1}
$$

Suppose $D\subset X$ is an actual reverse type-B companion, with exact cubic contact

$$
b-s^2=d_D^3h,
\qquad s|_D\ne0,
\qquad h|_D\ne0.
\tag{2}
$$

Assume $N$ is ample and there is a smooth connected projective curve $C\subset D\cap(s=0)$ along which the degree-four transverse normal cone of $B$ has four distinct geometric directions at **every** point. Equivalently, the projective quartic normal cone is finite étale over the whole curve. These are precisely [Theorem B of the quadruple-contact repair](reverse-contact-repair.md#setting-and-result). No smoothness or canonicality is assumed for the remaining branch singularities.

**Theorem.** This configuration cannot occur for the actual cubic field above.

Before the final contradiction, the elliptic alternative of the produced pencil already gives the genuine source comparison

$$
\boxed{
\mu(X)\le D^3\le12,\qquad
h^0(X,D)=2,\qquad
g(C)\le13,\qquad
N^3\le96,\qquad
\operatorname{vol}(L)\le96.
}
\tag{3}
$$

Here $D$ is an integral nef-big class on the original $X$, so its cube is an actual candidate for the source minimum. No identification of $N$ with that minimum is used. In particular, this intermediate comparison alone excludes the contact in an actual residual sector with $\mu(X)\ge730$.

The final argument excludes the elliptic alternative too, rather than claiming it is a nonempty bounded family. The two decisive inputs are a full-fibre divisibility forced by the actual contact pencil and the unavoidable reduced pole divisor of (1) on the original source.

## Accepted projective contact data

The preceding repair produces

$$
N|_D\simeq\mathcal O_D(2C),\qquad
\operatorname{div}(h|_D)=C,\qquad
3K_D\sim3C,
$$

with $D$ normal, integral, nef and big. It also gives a crepant contraction to a canonical point model, isomorphic near $D$, and an effective exceptional divisor $E$ disjoint from $D$ such that

$$
\boxed{3N\sim6D-E,\qquad
D^3=g(C)-1,\qquad
6D^3<N^3\le8D^3.}
\tag{4}
$$

These results are accepted here without another audit. In particular, $E$ is not set to zero and its coefficients are not bounded.

Put $H_h=(h=0)$. Then $D\cap H_h=C$ scheme-theoretically, and the two divisors are transverse along $C$. Blow up that curve:

$$
\pi:W=\operatorname{Bl}_C X\to X,
\qquad P=\pi^{-1}(C),
\qquad D'=\pi^*D-P.
$$

Write $H_h'$ and $E'$ for the other strict transforms. The accepted relation gives the disjoint members

$$
\boxed{3D'\sim3H_h'+2E'.}
\tag{5}
$$

They generate an actual base-point-free pencil $g:W\to\mathbf P^1_z$. In particular $D'$ is nef and $D'^3=0$. The divisor $D'$ is the strict transform of $D$ and is isomorphic to it: $C$ is Cartier on the smooth neighborhood of $C$ in $D$.

Let

$$
W\xrightarrow{f}T\xrightarrow{\nu}\mathbf P^1_z
\tag{6}
$$

be the connected Stein factorization. The curve $T$ is $\mathbf P^1$, since $H^1(W,\mathcal O_W)=H^1(X,\mathcal O_X)=0$. Set $e=\deg\nu$. The fibre $g^{-1}(0)=3D'$ has only one prime component, so $\nu^{-1}(0)$ has one point $p_0$, totally ramified. Thus

$$
\boxed{e\in\{1,3\},\qquad
f^*p_0=\frac3eD'.}
\tag{7}
$$

This is a statement about the complete fibre, not merely one component of it.

## The full double cover comes from the base

Normalize $W$ in $L$, writing $q_1:Y_1\to W$. At the ordinary quadruple curve the exceptional branch multiplicity is even. Hence the reduced branch is the strict transform $B_1$ of $B$, with half-branch line bundle

$$
N_1=\pi^*N-2P,
\qquad B_1\in|2N_1|.
$$

Equation (4) gives

$$
\boxed{3N_1\sim6D'-E'.}
\tag{8}
$$

The divisor $E'$ is vertical for (6), since it occurs in the pencil member on the right of (5). Restrict (8) to the proper connected generic fibre $S_\eta$ of $f$. The line bundle $N_1|_{S_\eta}$ is three-torsion. The effective branch restriction $B_1|_{S_\eta}$ is therefore an effective torsion divisor and must be zero. Hence $N_1|_{S_\eta}$ is also two-torsion, and is trivial.

In a trivialization, the generic branch section is a constant in $\mathbf C(T)^*$. Consequently

$$
\boxed{L=F\,\mathbf C(A),\qquad [\mathbf C(A):\mathbf C(T)]=2,}
\tag{9}
$$

for a smooth connected projective curve $A$. The morphism $Y_1\to T$ has connected Stein factorization $Y_1\to A\to T$. Thus the quadratic cover changes only the base field of the generic surface; it is not an additional cover of that surface.

The actual section $s$ has order two along $C$, so it transforms to $s_1\in H^0(W,N_1)$. Its generic-fibre restriction is again a constant. Thus $t=s_1/y_1$ belongs to $\mathbf C(A)$. Since $t$ is nonconstant and $\mathbf C(A)$ is relatively algebraically closed in $L$, the curve $A$ is precisely the connected Stein base of the standard canonical pencil.

The original branch restriction to $D$ is the actual square $s|_D^2$, with divisor $4C$. After this blowup,

$$
B_1\cap D'=\varnothing.
\tag{10}
$$

The double cover over $D'$ is split, giving two disjoint copies $D_P,D_Q$ of $D$. The variety $Y_1$ is smooth on a neighborhood of both copies, because it is étale over smooth $W$ there. It is also smooth near the full inverse image $P_Y=q_1^{-1}P$: the quartic directions are distinct everywhere along $C$.

These local smooth neighborhoods are all that will be used. Other singularities of $Y_1$ are retained.

## The two possible connected bases

On a ruling line $\ell\simeq\mathbf P^1$ of $P\to C$, the pencil (5) is a ratio of cubes of two independent normal coordinates. Its degree is three. Thus $f|_\ell$ has degree $3/e$.

The curve $G=q_1^{-1}\ell$ is a smooth elliptic curve, a double cover of $\ell$ branched at its four distinct normal directions. Its morphism to $A$ has degree $3/e$, by the degree-two maps on the two sides of the diagram.

The standard ratio on $G$ is $s_2/y$, where $s_2$ is the quadratic normal term and

$$
y^2=b_4=s_2^2+x^3h_1.
$$

Here $x$ is the tangent equation of $D$ and $h_1$ is nonzero and linear. The quadratic $s_2$ does not vanish in the direction $x=0$. A common zero of $s_2$ and $b_4$ must therefore be the one possible zero of $h_1$. Each ordinary branch point contributes one pole unless such a common zero cancels it. Hence

$$
\boxed{\deg(t:G\to\mathbf P^1)=3\text{ or }4.}
\tag{11}
$$

If $e=1$, the degree-three map $G\to A$ and (11) force $\deg(t:A\to\mathbf P^1)=1$. Thus $A\simeq\mathbf P^1_t$.

If $e=3$, then $G\to A$ is an isomorphism, so $A$ is elliptic. The accepted [connected canonical-base theorem](invariant-hodge-control.md#result) makes the standard map have degree three. Its elliptic translation conclusions, refined in [the complete canonical-line theorem](cubic-conductor-production.md#rank-one-in-the-elliptic-relative-canonical-bundle), give

$$
\boxed{
q(L)=1,\qquad p_g(L)=3,\qquad
H^0(Y,K_Y)=H^0(A,J),\qquad\deg J=3,
}
\tag{12}
$$

on a smooth equivariant model, with a common fixed divisor understood in the last identification. The invariant canonical line under $H$ is spanned by $\Omega_1$, and the anti-invariant canonical space has dimension two. These accepted conclusions do not assume that $Y_1$ is canonical away from $C$.

## The reduced source pole

The function $u=s^2/b$ is nonconstant on the projective normal source. It therefore has a pole. At a prime of smooth $X$ its order is

$$
2\operatorname{ord}(s)-\operatorname{ord}(b),
$$

where the first order is nonnegative and the reduced branch has order zero or one. Every pole of $u$ consequently has order exactly one.

At a valuation $w$ of $L$ above such a pole, the quadratic extension $t^2=u$ has ramification index two. Hence

$$
\boxed{w(t)=-1.}
\tag{13}
$$

This valuation is retained on any common model dominating the finite normalization of the original $X$. It will contradict divisibility of the full pole fibre, not merely the order of a selected branch component.

## The rational alternative is impossible

Suppose $e=1$. Then $A=\mathbf P^1_t$ and its quotient by $H$ has coordinate $u=t^2$. Since $T$ is that quotient, $u$ is a Möbius coordinate on $T$.

Along $D$ the contact relation gives $u=1$. Equation (7) therefore says that the entire source fibre at $u=1$ is $3D'$. The double cover is unramified and split there, so the entire fibres on $Y_1\to A$ are

$$
\boxed{(t=1)=3D_P,\qquad(t=-1)=3D_Q.}
\tag{14}
$$

The two copies are Cartier: their ambient variety is smooth near their support, and they are locally zero off that support. Pulling (14) to any common resolution preserves divisibility of every fibre coefficient by three.

Choose such a resolution equivariantly for $S_3$, also dominating the normalization over $X$. The standard action is

$$
t\longmapsto-t,
\qquad t\longmapsto\frac{t+3}{1-t}.
$$

It permutes the three values $\infty,1,-1$. Equivariance therefore makes the full fibre at infinity divisible by three as well. This contradicts the pole valuation (13). No fibre component has been omitted from (14).

## An intermediate source comparison in the elliptic alternative

Now suppose $e=3$. By (7), $D'$ is a reduced full source fibre. Its two lifts $D_P,D_Q$ are the entire reduced fibres over distinct points $P,Q\in A$.

The degree-one line bundle $J(-P-Q)$ has a nonzero section. Via (12), choose the resulting holomorphic canonical form $\Theta$ on a smooth equivariant model. It vanishes along both lifted copies of $D$. Its line is $H$-stable because $H$ exchanges $P,Q$. It cannot be invariant, since the only invariant form $\Omega_1$ is a unit at their generic points. Thus $\Theta$ is anti-invariant.

At the horizontal divisor $P_Y$ over the ordinary quadruple curve, the three standard forms have generic order one. The complete canonical space comes from the same saturated line $J$, so every canonical form shares this fixed order, including $\Theta$.

Near the inverse image of $D$, the pullback of its defining section has divisor

$$
\operatorname{div}(d_D)=D_P+D_Q+P_Y.
\tag{15}
$$

All three terms are cancelled by the zeros just described. The partial cover is smooth on this neighborhood by (10). Therefore, for every $a\in H^0(X,\mathcal O_X(D))$,

$$
\frac{a}{d_D}\Theta
$$

extends there as a regular canonical form. Away from the inverse image of $D$, the ratio has no pole, so it multiplies an already holomorphic form on the smooth model. This retains all higher valuations over $C$, the isolated surface singularities of $D$, and the separate point inventory $E$.

The construction is injective and preserves the anti-invariant character. Equation (12) gives

$$
h^0(X,D)\le2.
\tag{16}
$$

Conversely $D'$ is a reduced full fibre of the connected source pencil, so it has two independent sections which push to sections of $D$. Thus $h^0(X,D)=2$.

Kawamata–Viehweg vanishing and Calabi–Yau Riemann–Roch for the integral nef-big $D$, together with nonnegativity of $c_2(X)D$, give

$$
2=\frac{D^3}{6}+\frac{c_2(X)D}{12},
\qquad \boxed{D^3\le12.}
\tag{17}
$$

This is a genuine source-volume bound, since $D$ already lies on $X$. It does not transfer the complete volume of a divisor from a nonminimal model by assertion.

For the retained-defect cover comparison, set $Q=\pi^*D+D'=2\pi^*D-P$. It is nef and big with $Q^3=4D^3$. Finite double-cover adjunction gives

$$
K_{Y_1}=q_1^*(\pi^*N-P)
\le_{\mathbf Q\mathrm{-lin}}q_1^*Q,
$$

because $2D-N\sim_{\mathbf Q}E/3\ge0$. Pluricanonical sections on a smooth model inject into the reflexive sections on $Y_1$, whether or not its remaining singularities are canonical. Therefore

$$
\boxed{\operatorname{vol}(L)\le(q_1^*Q)^3=8D^3\le96.}
\tag{18}
$$

Combining (4), (17), and (18) gives all the comparisons in (3). They are intermediate consequences of this alternative, which is excluded next.

## The elliptic alternative is impossible as well

At the generic point of $D_P$, exact cubic contact and the unit $s_1+y_1$ give

$$
t-1=\frac{s_1-y_1}{y_1}
=-\frac{(d')^3h'}{y_1(s_1+y_1)},
$$

with the understood units from the curve blowup. Its order is exactly three. The analogous order of $t+1$ at $D_Q$ is three.

Since these are reduced full fibres over $P,Q$, the orders on the base curve itself are

$$
\operatorname{ord}_{P}(t-1)=3,
\qquad \operatorname{ord}_{Q}(t+1)=3.
$$

The standard map $t:A\to\mathbf P^1$ has degree three. These orders exhaust its fibres:

$$
\boxed{t^{-1}(1)=3P,\qquad t^{-1}(-1)=3Q.}
\tag{19}
$$

The $S_3$ action preserves the intrinsic connected base $A$ and makes this map equivariant. Conjugating (19) by the element sending $1$ to infinity gives

$$
\operatorname{div}_\infty(t)=3R_A
\tag{20}
$$

for a single point $R_A\in A$. Every divisorial valuation of $L$ which is a pole of $t$ restricts to a positive integral multiple of the normalized valuation at $R_A$. Its value on $t$ is therefore divisible by three. Equation (13) contradicts this.

Both possible connected bases have been eliminated. This proves the theorem.

## Remaining scope

The exclusion concerns an actual reverse type-B companion, ample $N$, and four distinct transverse directions along the entire smooth projective contact curve. It does not exclude an ordinary quadruple germ at a single generic point when the directions collide elsewhere. Higher common-tangent contact, nonordinary transverse geometry, and nonample half-branch classes remain outside the theorem.

The nonminimal pencil was used to identify the actual base extension and its full fibres. It was not treated as a Calabi–Yau fibration. The intermediate generator $\Theta$ gives a direct source comparison even before the final contradiction; no unproved equality $N=2D$, disappearance of $E$, or canonicality at unrelated branch defects was required.

The previous quadruple-repair statements remain valid conditional constructions. Their exact hypotheses are now excluded for the actual cubic field in this theorem. They should not be listed as a separate surviving large-volume reverse-contact sector. The unrestricted Hodge-bound problem remains unresolved.
