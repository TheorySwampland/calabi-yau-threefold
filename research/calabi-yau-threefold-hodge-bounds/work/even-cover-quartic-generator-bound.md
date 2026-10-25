# Uniform quartic generator bound

Date: 2026-10-25. Status: new uniform bound for the actual source and cover section rings, pending separate mathematical review. The full even-cover ring has at most thirty primitive quartic generators, independently of volume, the rank of any exceptional root configuration, or multiplicity along a null curve. Its invariant quartic subspace has dimension at most fifteen. The proof bounds the genus lost in the canonical fixed part and uses multiplication on the actual integral moving curve.

## Result

Retain the actual even-scroll cover $U$ with its original carried polarization $L$. Put

$$
L^3=2V,\qquad V\ge730,\qquad
m=c_2(U)L\in\{4,8,12,16,20\},
\tag{1}
$$

and let $R=\bigoplus_{n\ge0}H^0(U,nL)$ be its full section ring. Write

$$
Q_4(R)=R_4/(R_1R_3+R_2R_2)
\tag{2}
$$

for its actual primitive quartic space. On the minimal resolution $S$ of a general invariant degree-one surface section, write

$$
|K_S|=|M|+Z,\qquad a=K_SZ,\quad b=MZ.
\tag{3}
$$

Thus $Z$ is the entire scheme-theoretic fixed divisor, including every multiplicity and exceptional component. Then

$$
\boxed{h^1(Z,\mathcal O_Z)\le10,\qquad
\dim Q_4(R)\le30,\qquad
\dim Q_4(R)^+\le15.}
\tag{4}
$$

The superscript denotes the invariant eigenspace of the actual cover involution. The following rowwise bounds are stronger.

| $m$ | $h^1(Z,\mathcal O_Z)$ | $\dim Q_4(R)$ | $\dim Q_4(R)^+$ |
| --- | --- | --- | --- |
| $4$ | $\le10$ | $\le30$ | $\le15$ |
| $8$ | $\le9$ | $\le27$ | $\le12$ |
| $12$ | $\le7$ | $\le21$ | $\le9$ |
| $16$ | $\le6$ | $\le18$ | $\le9$ |
| $20$ | $\le4$ | $\le12$ | $\le6$ |

The [quartic-generation theorem](free-double-quartic-generation.md) already removes every higher generator degree. Thus (4) is a uniform bound on all remaining generator degrees above three, not a bound on an auxiliary Hilbert-series coefficient. It does not prove that this bounded space vanishes or produce a negative deformation of the cone.

## The actual canonical surface and its defect

The [canonical fixed-cycle theorem](even-cover-quartic-fixed-cycle.md#the-invariant-surface-and-its-canonical-ring) supplies an integral normal Du Val invariant section $D=(x=0)$, its minimal resolution $S$, and

$$
K_S^2=W=2V,\qquad q(S)=0,\qquad p_g(S)=r,
\qquad R/(x)\simeq R(S,K_S).
\tag{5}
$$

The complete canonical map is birational. Passing to the quotient by $x$ leaves (2) unchanged, since $xR_3\subset R_1R_3$.

Let $d$ be the degree of the complete canonical image of $S$. It equals the degree $d^{\dagger}$ of the first cover image. Indeed, $x$ cuts a general invariant hyperplane, hence a hyperplane through the anti-coordinate projection point. The actual section is integral and its map is birational, so it supplies the unique two-dimensional component of that hyperplane section. The fixed projection centre is a point and cannot supply a further two-dimensional component. Thus the hyperplane-section degree is $d^{\dagger}$.

Resolve the isolated base points of the moving system $|M|$, including infinitely near points. If their successive multiplicities are $m_i$, put

$$
Q=\sum_i m_i^2.
$$

The free moving divisor upstairs has square $d=M^2-Q$. Since $K_S=M+Z$, one obtains the exact identities

$$
\beta:=W-d=a+b+Q,\qquad Z^2=a-b.
\tag{6}
$$

The [source-to-cover defect theorem](source-base-curve-cover-ramification.md#the-anti-coordinate-projection-controls-the-actual-cover-defect) gives

$$
\begin{array}{c|ccccc}
m&4&8&12&16&20\\ \hline
\beta\text{ upper bound}&14&12&10&8&6.
\end{array}
\tag{7}
$$

Both $K_S$ and $M$ are nef; the latter has no fixed component and is big because its map is birational. If $Z\ne0$, the two-connectedness and adjunction parity of a canonical divisor give $b\ge2$ and $b\in2\mathbf Z$. These facts were proved directly in the fixed-cycle theorem. Hence $0\le a\le\beta-2\le12$. Hodge index gives

$$
Z^2\le\frac{a^2}{W}<1,
$$

because $W\ge1460$. Thus $Z^2\le0$, or $a\le b$. The integer

$$
\kappa:=a+\frac b2
\tag{8}
$$

therefore satisfies

$$
\boxed{\kappa\le\left\lfloor\frac{3\beta}{4}\right\rfloor.}
\tag{9}
$$

Indeed $a+b/2\le3(a+b)/4\le3\beta/4$. If $Z=0$, then $a=b=\kappa=0$ and the same conclusion holds.

## Cohomology of the full fixed scheme

Assume $Z\ne0$. The divisor sequence

$$
0\longrightarrow\mathcal O_S(K_S+M)
\longrightarrow\mathcal O_S(2K_S)
\longrightarrow\mathcal O_Z(2K_S)\longrightarrow0
\tag{10}
$$

has $H^1(S,2K_S)=0$ by nef-big vanishing and

$$
H^2(S,K_S+M)\simeq H^0(S,-M)^*=0.
$$

Consequently $H^1(Z,\mathcal O_Z(2K_S))=0$. Riemann–Roch for this effective Cartier divisor gives

$$
h^0(Z,2K_S)
=2a-\frac{Z^2+a}{2}
=a+\frac b2=\kappa.
\tag{11}
$$

Choose a moving section which does not vanish identically on any component of $Z$. Because $Z$ is Cohen–Macaulay, multiplication by that section is injective, even when $Z$ is nonreduced. Adjunction gives an injection

$$
\omega_Z=\mathcal O_Z(K_S+Z)
\hookrightarrow\mathcal O_Z(2K_S).
\tag{12}
$$

Serre duality on the Gorenstein curve $Z$ and (11) yield

$$
\boxed{h^1(Z,\mathcal O_Z)\le\kappa.}
\tag{13}
$$

No bound on the number, rank or multiplicity of the null components is used. Substituting (7) into (9) gives the first column of the table.

## The moving curve is not hyperelliptic

Let $M_0\in|M|$ be general. It is integral and reduced. On the base resolution $\pi:S'\to S$, write $N$ for the free moving divisor and let $F\in|N|$ be the strict transform of $M_0$. Bertini makes $F$ smooth, and $F\to M_0$ is its normalization. The moving map is birational, so its restriction to $F$ is birational as well.

The successive blowup formulas give

$$
N^2=d=M^2-\sum_i m_i^2,
\qquad K_{S'}N=K_SM+\sum_i m_i.
$$

Since $K_SM=M^2+b$, adjunction on $F$ yields

$$
2g(F)-2-2d
=b+\sum_i m_i(m_i+1)\ge0.
\tag{14}
$$

Thus $d\le g(F)-1$. This rules out hyperellipticity by a direct curve argument. If $F$ admitted a degree-two map $h:F\to\mathbf P^1$, choose a base-point-free pencil inside the restricted moving system which does not factor through $h$. Such a pencil exists because the entire restricted system is birational. Its map $u:F\to\mathbf P^1$ has degree $d$, and $(h,u)$ is birational onto its image: the degree-two function-field extension has no proper intermediate field. The image has bidegree $(2,d)$ on $\mathbf P^1\times\mathbf P^1$, so its arithmetic genus is $d-1$. Therefore $g(F)\le d-1$, contradicting (14).

It follows that $F$ is not hyperelliptic. In particular, the integral Gorenstein curve $M_0$ cannot admit a finite degree-two map to $\mathbf P^1$. Its arithmetic genus is large, since $g(F)\ge d+1$ and $d\ge r-2$. This verifies the genus and nonhyperellipticity hypotheses needed for multiplication below.

## Multiplication supported on the moving curve

Set

$$
C=M_0+Z\in|K_S|.
$$

Because $M_0$ is integral, numerical three-connectedness is vacuous. It lies on the smooth surface $S$, so [Franciosi–Tenni, Theorem 3.3](https://pagine.dm.unipi.it/franciosi/lavori/franciosi-tenni2.pdf#page=9), applies and gives

$$
\operatorname{Sym}^2H^0(M_0,\omega_{M_0})
\twoheadrightarrow H^0(M_0,\omega_{M_0}^2).
\tag{15}
$$

This theorem covers integral singular divisors on a smooth surface; no smoothness of $M_0$ is assumed.

Residual duality supplies a natural inclusion, with extension by zero,

$$
\omega_{M_0}\hookrightarrow\omega_C.
\tag{16}
$$

Its square gives an injective map

$$
\omega_{M_0}^2\hookrightarrow\omega_C^2
\tag{17}
$$

compatible with products of sections. Here the product assertion matters. Locally on $S$, write $M_0=(f)$ and $Z=(g)$, so $C=(fg)$, with $f$ prime and $g$ not divisible by $f$. Up to a local dualizing trivialization, (16) is multiplication by $g$ in $\mathcal O_S/(fg)$. Its product is multiplication by $g^2$, whose annihilator is exactly $(f)$. Hence (17) is injective, including at a nonreduced intersection with $Z$.

Consequently the image of

$$
\mu_C:\operatorname{Sym}^2H^0(C,\omega_C)
\longrightarrow H^0(C,\omega_C^2)
\tag{18}
$$

contains a subspace isomorphic to $H^0(M_0,\omega_{M_0}^2)$.

Both squared dualizing sheaves have vanishing first cohomology. For $M_0$ this follows from integrality and the positive degree of $\omega_{M_0}$. For $C$, Serre duality reduces it to $H^0(C,\mathcal O_C(-2K_S))=0$. The sequence with $-3K_S$, $-2K_S$ and this restriction proves the vanishing, since $H^0(S,-2K_S)=0$ and

$$
H^1(S,-3K_S)\simeq H^1(S,4K_S)^*=0.
$$

Riemann–Roch now gives

$$
\begin{aligned}
\dim\operatorname{coker}\mu_C
&\le h^0(C,\omega_C^2)-h^0(M_0,\omega_{M_0}^2)\\
&=3\bigl(p_a(C)-p_a(M_0)\bigr)\\
&=3\left(a+\frac b2\right)=3\kappa.
\end{aligned}
\tag{19}
$$

The last equality follows from $p_a(C)=W+1$, $2p_a(M_0)-2=M^2+K_SM$, and (6). Thus the bound measures exactly the arithmetic genus carried by the fixed part and its attaching scheme.

## Lifting to actual quartic generators

Regularity of $S$ gives

$$
H^0(S,2K_S)\twoheadrightarrow H^0(C,\omega_C),
$$

because the preceding term is $H^1(S,K_S)=0$. Nef-big vanishing likewise gives surjectivity for $4K_S$ restricted to $C$. If $c$ defines $C$, these restriction maps identify

$$
\operatorname{coker}\mu_C\simeq
\frac{H^0(S,4K_S)}
{H^0(S,2K_S)^2+c\,H^0(S,3K_S)}.
\tag{20}
$$

The actual primitive quartic quotient further divides by the products with all canonical sections. Therefore (5), (19) and (20) prove

$$
\boxed{\dim Q_4(R)\le3\kappa
\le3\left\lfloor\frac{3\beta}{4}\right\rfloor.}
\tag{21}
$$

Applying (7) gives the second column of the table. Equivalently, the actual degree-two annihilator in the invariant $(1,1,2,2)$ Artin reduction, identified with $Q_4(R)^*$ by the quartic-generation theorem, has dimension at most thirty.

## Invariant quartic and source control

The same argument applies to the source ring

$$
A=\bigoplus_{n\ge0}H^0(X,nH)=R^+.
$$

Its general degree-one section is Du Val, its minimal resolution is regular with birational canonical map, and its surface moving degree equals the first source-image degree. The [source defect bound](source-base-curve-cover-ramification.md#extending-the-source-budget-to-the-two-lowest-rows) gives, in the five rows,

$$
\beta_{\mathrm{source}}\le7,6,5,4,3.
\tag{22}
$$

Here $K^2=V\ge730$ still exceeds the square of every possible fixed degree, so the proof of (9) applies unchanged. Formula (21) gives

$$
\dim Q_4(A)\le15,12,9,9,6.
\tag{23}
$$

The inclusion $A\subset R$ induces a surjection

$$
Q_4(A)\twoheadrightarrow Q_4(R)^+.
\tag{24}
$$

Indeed every invariant degree-four section belongs to $A_4$, while its decomposable subspace in the cover additionally contains products of two anti-invariant sections. Equation (23) therefore proves the last column of the table.

These bounds retain the original involution and polarization. They do not replace $L$ by a new minimum selector, require a reduced base scheme, or bound the size of an exceptional ADE configuration. The accepted vanishing criterion $H^1(Z,\mathcal O_Z)=0$ still kills the entire quartic space; in the remaining case, the present result bounds that cohomology by ten and bounds the actual generator space by thirty. Establishing vanishing or using the bounded quartic space to produce an integrated negative cone deformation remains a further step.
