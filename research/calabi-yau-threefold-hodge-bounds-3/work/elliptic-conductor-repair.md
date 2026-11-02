# Elliptic conductor extraction and its integral boundary

Date: 2026-11-01. Ninth-batch continuation from `65a0dc2`. Blowing up a generator of a smooth cubic elliptic cone produces a nonnormal Gorenstein slc surface. Its normalization, conductor, pinch points, and subsequent smooth ambient extraction are explicit. Retaining the conductor extraction as a coefficient-one boundary preserves the complete adjoint and has a calculable cost. This is a local diagnostic and a possible tool for genuinely nonnormal members. The actual negative curves of a normal member cannot encounter this configuration, by [canonical-cycle-curve.md](canonical-cycle-curve.md). New deductions await separate mathematical review.

## The actual cubic-cone blowup

Let $T_0$ be smooth near a point $o$, and consider the local hypersurface and smooth curve

$$
S_0=(xt^2=v^3+x^3),\qquad R=(x=v=0).
\tag{1}
$$

The projectivized cone is a smooth plane cubic $E$. The point corresponding to $R$ is $p=[0:0:1]\in E$. This is the degree-three simple elliptic germ reached by the smooth-curve blowup

$$
(w^2=xv^3+x^4),\qquad (x=w=0),\qquad w=xt.
$$

Blow up the actual ambient curve $R$, writing $\pi:T_1\to T_0$. In the chart $x=vu$, its strict surface is

$$
S_1=(ut^2=v^2(1+u^3)).
\tag{2}
$$

The exceptional fibre over $o$ is

$$
B=(v=t=0)\simeq\mathbf P^1.
$$

Equation (2) is generically a double crossing along $B$; in particular, $S_1$ is not normal. The other chart, $v=xa$, has equation $t^2=x^2(a^3+1)$ and completes the same fibre. The generic multiplicity of $S_0$ along $R$ is one, so ordinary curve-blowup adjunction gives

$$
K_{T_1}+S_1=\pi^*(K_{T_0}+S_0).
\tag{3}
$$

This is an actual strict-transform calculation. Normality is not preserved by (3).

## Normalization and conductor

Write $L=\mathcal O_E(1)$, of degree three. The minimal resolution of the cone is

$$
\mu:Y=\operatorname{Tot}(L^{-1})\longrightarrow S_0.
$$

Denote its zero section by $E_0$ and its fibre over $p$ by $F_p$. Then

$$
E_0^2=-3,\qquad I_R\mathcal O_Y=\mathcal O_Y(-E_0-F_p).
\tag{4}
$$

Indeed, the linear coordinates vanishing on $R$ vanish once in the radial direction and have common zero exactly $p$ on $E$. Thus $Y$ maps to the actual ambient blowup. Its restriction over $B$ is the degree-two morphism

$$
f:E_0\longrightarrow B\simeq\mathbf P^1,
\qquad f=|L(-p)|.
\tag{5}
$$

The map $Y\to S_1$ is proper, birational, and has finite fibres: $E_0$ maps finitely by (5), while every other curve remains uncontracted. Therefore it is finite and is precisely the normalization $\nu:Y\to S_1$.

The conductor can be checked in the rings. Where $u\ne0$, adjoin $w=t/v$ to (2), obtaining

$$
\mathcal B=\mathbf C[u,u^{-1},v,w]/(uw^2-1-u^3).
$$

The strict-transform ring is the subring

$$
\mathcal A=\mathbf C[u,u^{-1}]+v\mathcal B.
$$

Its conductor in $\mathcal B$ is $v\mathcal B$, identified with $(v,t)$ downstairs. The complementary radial chart gives the same assertion at the points omitted here. Consequently

$$
\boxed{\text{The conductor is reduced }E_0\text{ upstairs and reduced }B\text{ downstairs}.}
\tag{6}
$$

The degree-two map (5) has four simple branch points. For (2), their values are $u=0$ and the three roots of $1+u^3=0$. After an analytic coordinate change, a branch point has equation

$$
X^2=ZY^2,
\tag{7}
$$

the pinch point. At other points of $B$, the two sheets give an ordinary double crossing. Thus $S_1$ is semismooth. Since

$$
K_Y=-E_0,\qquad \nu^*K_{S_1}=K_Y+E_0=0,
\tag{8}
$$

the normalization with its reduced conductor is log smooth with coefficient one. The surface is therefore Gorenstein slc. The terminology and normalization criterion agree with [Fujino, *Fundamental theorems for semi log canonical pairs*, Definitions 2.1–2.3](https://www.math.kyoto-u.ac.jp/~fujino/fund-slc6.pdf); here the conclusion follows from the displayed equations and the smooth pair $(Y,E_0)$.

The downstairs conductor is also explicit as a log curve:

$$
K_{E_0}=f^*\left(K_B+\frac12\operatorname{Br}(f)\right)=0.
$$

In particular the elliptic conductor is not replaced by an unmarked rational curve: its four half-weight branch points retain the genus-one datum.

## The exact gluing quotient

The local subring calculation says that a regular function on $Y$ descends exactly when its restriction to $E_0$ descends along $f$. Since

$$
f_*\mathcal O_{E_0}=\mathcal O_B\oplus\mathcal O_B(-2),
$$

one obtains the exact sequence

$$
0\longrightarrow\mathcal O_{S_1}
\longrightarrow\nu_*\mathcal O_Y
\longrightarrow i_*\mathcal O_B(-2)
\longrightarrow0.
\tag{9}
$$

For the complete affine-cone model, $H^1(Y,\mathcal O_Y)=\mathbf C$: the total-space projection gives the summands $H^1(E,L^n)$, and only $n=0$ contributes. Its map to $H^1(B,\mathcal O_B(-2))=\mathbf C$ in (9) is an isomorphism, by restriction to the zero section and the trace splitting. Thus

$$
H^1(S_1,\mathcal O_{S_1})=H^2(S_1,\mathcal O_{S_1})=0
$$

in this affine-cone blowup. Conductor gluing cancels the elliptic normalization cohomology. This calculation does not assert the same vanishing for an arbitrary projective member.

## One more curve blowup gives a smooth integral boundary

Blow up the smooth ambient curve $B$:

$$
\sigma:T_2=\operatorname{Bl}_B T_1\longrightarrow T_1,
\qquad G=\operatorname{Exc}(\sigma).
$$

Because $S_1$ has generic multiplicity two along $B$, its strict transform is

$$
S_2=\sigma^*S_1-2G.
$$

The two local charts have equations

$$
t=vw:\quad uw^2=1+u^3,
\qquad
v=tz:\quad u=z^2(1+u^3).
\tag{10}
$$

Both are smooth, and each is independent of its exceptional radial coordinate. Therefore $S_2$ is the normalization $Y$ near this configuration, and $S_2$ and $G$ meet transversely along the smooth elliptic curve $E_0$.

Retain the effective integral Cartier boundary

$$
A_2=S_2+G=\sigma^*S_1-G.
$$

Then

$$
\boxed{
K_{T_2}+A_2=\sigma^*(K_{T_1}+S_1)
=(\pi\sigma)^*(K_{T_0}+S_0).
}
\tag{11}
$$

The pair is log smooth near the entire extracted fibre. If the construction is made in a projective threefold, (11) preserves the complete adjoint section ring and its volume. It does not identify the strict surface alone with the adjoint-preserving divisor: the coefficient-one ruled component $G$ is essential.

## Numerical cost and exceptional positivity

The curve $B$ is a fibre of the first ambient exceptional ruled surface. Its normal sequence splits as

$$
N_{B/T_1}\simeq\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1).
$$

Hence

$$
K_{T_1}B=-1,\qquad S_1B=1,\qquad \deg N_{B/T_1}=-1.
\tag{12}
$$

For a curve blowup, $G^2\sigma^*D=-DB$ and $G^3=-\deg N_{B/T_1}$. Applying these identities to $A_2=\sigma^*S_1-G$ gives the exact projective intersection changes

$$
\boxed{
A_2^3=S_1^3-4,\qquad
K_{T_2}A_2^2=K_{T_1}S_1^2+4.
}
\tag{13}
$$

For comparison, keeping only the smooth strict transform $S_2=\sigma^*S_1-2G$ gives $S_2^3=S_1^3-20$ and loses (11). The small cost in (13) comes specifically from retaining the integral conductor boundary.

Moreover $G\simeq\mathbb F_1$. With negative section $C_0$ and ruling fibre $f$, the quotient convention $G=\mathbf P_B(N_{B/T_1}^*)$ gives

$$
\boxed{
A_2|_G=C_0+2f\text{ ample},\qquad
E_0|_G=2C_0+3f=-K_G.
}
\tag{14}
$$

In particular the newly added boundary component has no negative curve for $A_2$. On the normalized surface, $A_2E_0=5$, since $\nu^*S_1$ has degree two on $E_0$ and $E_0^2=-3$. These assertions concern the extracted component and conductor. Curves elsewhere on the normalized surface can still have negative intersection; (14) is not a global nefness theorem.

## The same correction for a genuine double-curve member

There is a useful statement independent of the cone. Suppose a Cartier surface $S\subset T$ in a smooth threefold is semismooth near its smooth double curve $D$. Blowing up $D$ gives its smooth normalization near $D$, denoted $S^\nu$, and a ruled exceptional divisor $F$. The ordinary double-crossing and pinch equations show directly that the components meet transversely. Set

$$
A=S^\nu+F=\rho^*S-F.
$$

Then

$$
\boxed{K_{\operatorname{Bl}_D T}+A=\rho^*(K_T+S).}
\tag{15}
$$

Writing $d=SD$, $k=K_TD$, and $n=\deg N_{D/T}=2g(D)-2-k$, the exact changes and exceptional restriction are

$$
\begin{aligned}
A^3-S^3&=-3d+n,\\
K_{\operatorname{Bl}_D T}A^2-K_TS^2&=-k+2d-n,\\
A|_F&=\mathcal O_{\mathbf P(N_{D/T}^*)}(1)\otimes p^*\mathcal O_D(S).
\end{aligned}
\tag{16}
$$

Thus nefness on the new ruled component is exactly nefness of the rank-two bundle $N_{D/T}^*\otimes\mathcal O_D(S)$. For a rational double curve with $SD=-1$ and $(K_T+S)D=0$, both numerical changes in (16) vanish. This is a conditional adjoint-preserving integral repair mechanism for a nonnormal member; the bundle criterion and subsequent surface nefness still have to be proved in an application.

If $D$ is a base curve of the complete system $|S|$, the degree-one section space is also preserved, since

$$
H^0(\operatorname{Bl}_D T,A)=H^0(T,I_D\mathcal O_T(S))=H^0(T,\mathcal O_T(S)).
$$

Multiplicity two by itself is insufficient for (15) to produce a log-smooth boundary: the ordinary-double and simple-pinch hypotheses supply the needed smoothness and transversality. No such hypothesis has been established for every residual curve of the actual second-subtraction system.

## Scope after canonical-cycle exclusion

The new [canonical-cycle theorem](canonical-cycle-curve.md) excludes a negative repair curve meeting any non-Du-Val point for an actual normal member in the retained numerical range. Therefore the cubic-cone generator in (1) cannot be an actual negative wall with all those global intersection data. The existing normal-member repair does not need to pass through the nonnormal surface (2).

The calculation remains relevant to a different unresolved gate: an actual member may already be nonnormal along a base curve. Equations (15)–(16) exhibit the precise integral boundary, intersection cost, and exceptional nefness condition that would replace normality if its generic singularities were controlled. Neither universal semismoothness nor finite global nef repair for such reducible boundaries is proved here.
