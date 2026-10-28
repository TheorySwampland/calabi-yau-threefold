# The fixed divisor of a cubic canonical map to an elliptic surface

Date: 2026-10-28. Starting state: `54d1800`. Status: new exact finite-duality calculation and its numerical consequences, with proofs below, pending separate mathematical review. The result applies to the actual resolved canonical map, including its fixed divisor. It gives no absolute bound for that divisor or for the source Hodge numbers.

## Actual setting and result

Retain the original field tower of [jet-adjoint-section-field.md](jet-adjoint-section-field.md), and suppose its complete generic canonical map has degree three. Work over $k=\mathbf C(t)$, or after geometric base change when computing intersections. Resolve the canonical image and its map to obtain

$$
h:S\longrightarrow T,
\qquad
[k(S):k(T)]=3,
\tag{1}
$$

where $S,T$ are smooth projective geometrically integral surfaces. Let $H$ be the pullback to $T$ of the hyperplane bundle of the actual canonical image. Thus $H$ is generated, nef, and big, and there is an effective divisor $Z$ on $S$ with

$$
K_S\sim h^*H+Z,
\qquad
H^0(S,K_S)=s_Z\,h^*H^0(T,H).
\tag{2}
$$

The equality in (2) means equality of the complete section spaces, not only containment of a chosen subsystem. It holds for this resolved actual canonical map: the image coordinates give all canonical sections; conversely any extra section of $H$ would pull back, after multiplication by $s_Z$, to an extra canonical section.

Assume $p_g(T)=q(T)=0$ and that $T$ is birational to a properly elliptic surface. Let $G$ be a general fibre of its Iitaka fibration and put

$$
a=H\cdot G>0.
$$

**Theorem.** The actual data (1)–(2) determine effective divisors $B,P$ on $T$ and a line bundle $L$ on $T$ satisfying

$$
\boxed{
h_*Z=2B+P,\qquad P\ge B\ge0,
\qquad 2L\sim H+K_T-P,
\qquad h^0(T,L)=0.
}
\tag{3}
$$

In particular, $P$ is nonzero, so

$$
\boxed{h_*Z\ne0.}
\tag{4}
$$

Thus some fixed canonical curve on the resolved source maps onto a curve on the chosen smooth target. Fixed curves contracted to target points cannot account for the whole fixed part in this cubic sector.

There is also the following dichotomy:

$$
\boxed{
P\cdot G\ge a
\quad\text{or}\quad
(H-P)^2\le K_T^2-8\le-8.
}
\tag{5}
$$

Consequently $H-P$ cannot be nef and big. Equations (3) and (5) identify a necessary fixed-divisor contribution for the actual cubic canonical map. They do not assert that $Z$ vanishes for the jet construction.

## The finite algebra retains the actual map

Take the Stein factorization

$$
S\xrightarrow{p}V\xrightarrow{g}T.
\tag{6}
$$

Here $V$ is normal, $p$ is birational, and $g$ is finite of degree three. A normal surface is Cohen–Macaulay; since $T$ is smooth, miracle flatness makes $g$ finite flat. The input is [Stacks Project, Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R4). Therefore

$$
\mathcal A=h_*\mathcal O_S=g_*\mathcal O_V
=\mathcal O_T\oplus\mathcal E
\tag{7}
$$

is a rank-three vector-bundle algebra, where $\mathcal E$ is the rank-two kernel of the trace. Characteristic zero gives the splitting by one third of the trace.

No Gorenstein or rational-singularity hypothesis at the isolated singular points of $V$ is imposed. The canonical module of the finite algebra gives

$$
g_*\omega_V\simeq\mathcal A^\vee\otimes\omega_T.
\tag{8}
$$

For this finite-duality identification, see [Stacks Project, §49.2, equation (49.2.0.1) and Lemma 49.2.12](https://stacks.math.columbia.edu/tag/0BUK). The natural inclusion $p_*\omega_S\hookrightarrow\omega_V$ follows by restricting to the smooth locus and using that the dualizing sheaf of the normal Cohen–Macaulay surface is reflexive. It can be strict at singular points, which causes no identification of those two sheaves in this proof.

The section $s_Z$ in (2), followed by this inclusion and (8), produces a global homomorphism

$$
\lambda:\mathcal A\longrightarrow\mathcal N,
\qquad
\mathcal N=\mathcal O_T(K_T-H).
\tag{9}
$$

Its value on the unit is a section of $K_T-H$, and it is zero. Indeed a nonzero such section, multiplied by a nonzero section of $H$, would give a nonzero section of $K_T$, contrary to $p_g(T)=0$. Thus

$$
\lambda(1)=0.
\tag{10}
$$

Multiplication in $\mathcal A$ defines the symmetric bilinear pairing

$$
\beta:\mathcal A\otimes\mathcal A\longrightarrow\mathcal N,
\qquad
\beta(x,y)=\lambda(xy).
\tag{11}
$$

It is nondegenerate over the function field of $T$. A nonzero linear functional on a finite field extension gives such a nondegenerate pairing: for $x\ne0$, choose $z$ with $\lambda(z)\ne0$ and take $y=x^{-1}z$. This uses the actual degree-three field, not a proposed cover with separately prescribed branch data.

## The line bundle forced by the isotropic unit

Define

$$
\mathcal M=\ker\bigl[\lambda|_{\mathcal E}:\mathcal E\to\mathcal N\bigr].
\tag{12}
$$

This rank-one kernel is a line bundle. Locally on the regular surface it is the kernel of a nonzero row with two entries. Removing their divisorial common factor leaves entries with no common prime factor, and the kernel is generated by the corresponding coprime syzygy. Equivalently, it is a rank-one reflexive sheaf on a smooth surface. The quotient $\mathcal E/\mathcal M$ may fail to be locally free at finitely many points; no everywhere-subbundle assertion is needed.

At the generic point, the orthogonal complement of the isotropic unit line is

$$
1^\perp=\ker\lambda=\mathcal O_T\oplus\mathcal M.
$$

Nondegeneracy of the rank-three pairing makes its induced pairing on $1^\perp/\langle1\rangle$ nondegenerate. Consequently the restriction of (11) is a nonzero map of line bundles

$$
\mathcal M^{\otimes2}\longrightarrow\mathcal N.
$$

Let $P\ge0$ be its zero divisor. Then

$$
\mathcal M^{\otimes2}\simeq\mathcal O_T(K_T-H-P).
\tag{13}
$$

Write $L$ for the line bundle $\mathcal O_T(H)\otimes\mathcal M$. Equation (13) gives

$$
2L\sim H+K_T-P.
\tag{14}
$$

Multiplication by $s_Z$ induces an injection

$$
\mathcal A\otimes\mathcal O_T(H)
\lhook\joinrel\longrightarrow h_*\omega_S.
\tag{15}
$$

This is regular on all of $T$: functions in $\mathcal A=p_*\mathcal O_S$ pull back to regular functions on $S$, which multiply the regular section $s_Z$. Its generic injectivity implies injectivity because the left side is torsion-free.

By completeness in (2), every global section in the image of (15) is already contributed by its $\mathcal O_T(H)$ summand in (7). Hence

$$
H^0(T,\mathcal E\otimes\mathcal O_T(H))=0.
$$

The inclusion $\mathcal M\subset\mathcal E$ proves

$$
\boxed{H^0(T,L)=0.}
\tag{16}
$$

All sheaves, maps, and divisors in (9)–(16) are defined over the original field $k$. No descent of a geometrically chosen polarization or half-divisor has been assumed: $L$ is constructed from the actual finite algebra.

## The exact fixed-divisor identity

Let $B$ be the divisorial common zero of $\lambda$. More precisely, the reflexive hull of its image is

$$
(\operatorname{im}\lambda)^{**}
=\mathcal N(-B),\qquad B\ge0.
\tag{17}
$$

Since the scalar defining the map $\mathcal M^{\otimes2}\to\mathcal N$ is a value of $\lambda$, its zero divisor satisfies $P\ge B$.

Fix any prime divisor of $T$ and work over its discrete valuation ring. The inclusion $\mathcal M\subset\mathcal E$ is a subbundle there, so choose a basis $(1,m,z)$ for $\mathcal A$ with $m$ generating $\mathcal M$. The matrix of (11) is

$$
\begin{pmatrix}
0&0&b_0\\
0&p_0&c_0\\
b_0&c_0&d_0
\end{pmatrix},
\qquad
\det\beta=-b_0^2p_0.
\tag{18}
$$

The orders of $b_0$ and $p_0$ are the coefficients of $B$ and $P$. Thus the determinant divisor of $\beta$ is $2B+P$.

The same determinant has divisor $h_*Z$. At the prime under consideration, the normal finite surface $V$ is regular at the generic points above it. In this codimension-one locus, (15), expressed through finite duality, is exactly multiplication by the section $s_Z$ from a line bundle to the canonical module. Its cokernel length over each source discrete valuation ring is the vanishing order of $s_Z$, namely the corresponding coefficient of $Z$. Restriction of scalars multiplies that length by the residue-field degree. Summing gives precisely the pushforward divisor coefficient. Curves contracted by $h$ contribute zero.

Comparison with (18) proves

$$
\boxed{h_*Z=2B+P.}
\tag{19}
$$

This computation only uses codimension one of the Stein normalization. Isolated non-Gorenstein points or a strict Grauert–Riemenschneider subsheaf at those points do not create an additional divisor term in (19).

## The obstruction on the elliptic fibre

For any smooth model $T$ of the properly elliptic target,

$$
\chi(\mathcal O_T)=1,
\qquad K_T^2\le0,
\qquad K_T\cdot G=G^2=0,
$$

and $G$ is nef. The square is zero on the smooth minimal model and decreases under point blowups. From (14),

$$
2(K_T-L)\sim K_T-H+P.
$$

If $P\cdot G<a=H\cdot G$, this divisor has negative intersection with the nef fibre $G$. Therefore $h^0(T,K_T-L)=0$, and Serre duality gives $h^2(T,L)=0$. Together with (16), this implies $\chi(T,L)\le0$.

Surface Riemann–Roch and (14) give the exact formula

$$
\boxed{
\chi(T,L)=1+\frac{(H-P)^2-K_T^2}{8}.
}
\tag{20}
$$

It follows that $(H-P)^2\le K_T^2-8$, proving (5). If $H-P$ were nef and big, then $(H-P)\cdot G>0$ and $(H-P)^2>0$, contradicting the same inequality. Taking $P=0$ contradicts $H^2>0$ and proves (4).

The conclusion is stronger than excluding $Z=0$: even a nonzero $Z$ supported entirely on curves contracted by $h$ is impossible. It remains a statement about the chosen smooth target. A curve of $T$ carrying $P$ can itself be exceptional over the raw canonical image, so it is not automatically a curve on that singular image or on its minimal elliptic model.

## The clean obstruction beyond the elliptic case

The algebraic identity (3) only requires $p_g(T)=q(T)=0$ and the complete canonical setup. If $P=0$, then $h^2(T,L)=0$ without using an elliptic fibre. A nonzero section of $K_T-L$ would square to a section of $K_T-H$, which was excluded in (10). Thus (16) and (20) imply the necessary inequality

$$
\boxed{P=0\quad\Longrightarrow\quad H^2\le K_T^2-8.}
\tag{21}
$$

For the actual nonruled canonical-image sector, the inherited $p=h^0(T,H)\ge30$ gives $H^2\ge p-2\ge28$ by the degree–codimension inequality, because $H$ maps $T$ birationally onto its nondegenerate image. A smooth $p_g=q=0$ nonruled surface has $K_T^2\le9$, by classification and the Miyaoka–Yau bound on its minimal model. Hence (21) also excludes $P=0$ for the general-type target sector of the actual cubic construction. This is a fixed-divisor obstruction; it does not eliminate cubic canonical maps with the required nonzero defect.

## Relation to the torsor bound

For a multiple fibre $m_iG_i$ of the minimal elliptic target, pullback to $T$ and intersection with $H$ give $m_i\mid a$. This elementary divisibility involves the actual hyperplane class; it does not say $m_i\mid3$.

The companion [elliptic-target-production.md](elliptic-target-production.md) controls the full generic genus-one torsor index using this actual class and a Castelnuovo estimate. It also constructs the resulting finite rational subfield and keeps its dependence on $p$ explicit. The present calculation addresses a different condition: the canonical cubic algebra forces the non-effective half-adjoint line (14), and its precise discrepancy from the clean case is paid for by $h_*Z$ in (19).

No bound for $B$, $P$, or $Z$ has been proved here. The original jet surface can have additional base and normalization corrections, so setting $Z=0$ would discard part of the actual construction. The exact divisor identity and fibre inequality provide requirements on those corrections; they do not control their size or close the unrestricted Hodge-bound problem.
