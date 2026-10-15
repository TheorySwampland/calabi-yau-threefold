# Isolated rigidity and the ordinary Euler characteristic

Date: 2026-10-16. Status: a new deduction from the accepted endpoint rigidity and ADE product theorem, using local Hodge theory; pending separate independent review. Local Euler control requires the additional deformation argument linked below.

Batch-thirty update: [projective crepant rigidity](projective-crepant-rigidity-euler.md) supplies the additional deformation argument missing below. For smooth projective crepant resolutions it kills the supported third-cohomology term, including non-SNC fibres, and gives local defect $2r$ and endpoint $e(X)=2\sum_p r_p\ge0$. The logarithmic calculation here remains valid; its last section records the earlier gap, now closed under those projective crepant hypotheses.

## Result

Let $g:X\to Y$ be the canonical endpoint of [Reflexive cotangent duality defect](reflexive-cotangent-duality-defect.md), and accept [Local triviality along a singular elliptic curve](ade-singular-curve-local-triviality.md). Then

$$
\boxed{e(Y)=0,\qquad b_3(Y)=2\rho(Y)+2.}
\tag{1}
$$

The quotient-singularity hypothesis in [Reflexive Euler obstruction](canonical-reflexive-euler.md#quotient-singularity-consequence) is unnecessary at this endpoint. No classification of its isolated germs as quotient singularities is needed.

More precisely, every isolated singular point has a rational homology sphere as its link, and the shifted graded pieces of the Du Bois complex satisfy

$$
\boxed{\underline\Omega_Y^p\simeq\Omega_Y^{[p]}
\quad(0\le p\le3),}
\tag{2}
$$

where the right side is concentrated in degree zero. The pointwise assertions only require an isolated canonical Gorenstein threefold singularity with $T^1=0$; existence of a crepant resolution is not needed for them.

This does **not** prove that $e(X)=0$ or that the Euler change under $g$ is nonnegative. Explicit rigid cyclic quotients below have arbitrarily large positive local Euler change.

## Local Hodge calculation

Let $(V,v)$ be an isolated canonical Gorenstein threefold germ with $T^1_{V,v}=0$. Choose a sufficiently small contractible Stein representative and a good equivariant resolution $\pi:\widetilde V\to V$, with reduced simple-normal-crossing exceptional divisor $E$. The resolution used in this calculation need not be crepant. Put $U=V\setminus\{v\}$ and write $L_v$ for the link.

Use [Friedman–Laza, *Deformations of singular Fano and Calabi–Yau varieties*, Theorem 2.1(i), (v), (vi)](https://arxiv.org/pdf/2203.04823v7#page=13). Its hypothesis is explicitly “dimension three or local complete intersection,” so its dimension-three application here does not impose a complete-intersection assumption. The relevant exact sequences are

$$
\begin{aligned}
0&\longrightarrow H^1(\widetilde V,\Omega^2_{\widetilde V}(\log E))
\longrightarrow T^1_{V,v}
\longrightarrow H_E^2(\widetilde V,\Omega^2_{\widetilde V}(\log E))
\longrightarrow0,\\
0&\longrightarrow H^1(\widetilde V,\Omega^2_{\widetilde V}(\log E)(-E))
\longrightarrow T^1_{V,v}\longrightarrow K\longrightarrow0,\\
K&\simeq H^3(L_v,\mathbf C)\oplus K'.
\end{aligned}
\tag{3}
$$

Thus every term in (3), except the displayed zero terms themselves, vanishes. In particular

$$
H^3(L_v,\mathbf C)=0.
\tag{4}
$$

The same source, Corollary 1.8, gives $H_E^1(\widetilde V,\Omega^2_{\widetilde V}(\log E))=0$. Local duality, together with the last vanishing in the first line of (3), now gives

$$
H^q(\widetilde V,\Omega^1_{\widetilde V}(\log E)(-E))=0
\qquad(q=1,2).
\tag{5}
$$

For $p=2$, the second line of (3) kills $q=1$, and the vanishing theorem in its Theorem 1.2 kills $q\ge2$ because $p+q>3$. Cohomology in degree at least three vanishes for both sheaves by relative fibre dimension. Consequently

$$
R^q\pi_*\Omega^p_{\widetilde V}(\log E)(-E)=0
\qquad(p=1,2,\ q>0).
\tag{6}
$$

To identify degree zero, the elementary exact sequence for a simple-normal-crossing divisor is

$$
0\longrightarrow\Omega^p_{\widetilde V}(\log E)(-E)
\longrightarrow\Omega^p_{\widetilde V}
\longrightarrow\Omega_E^p/\mathrm{torsion}\longrightarrow0.
\tag{7}
$$

Rationality gives $H^0(E,\Omega_E^p/\mathrm{torsion})=0$ for $p=1,2$: use [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, Proposition 3.1(iii)](https://epiga.episciences.org/14673/pdf#page=10) for $p=1$, and Corollary 1.3(ii) of the preceding paper for $p=2$. Extension of forms identifies $\pi_*\Omega^p_{\widetilde V}$ with $\Omega_V^{[p]}$. Therefore (7) gives

$$
\pi_*\Omega^p_{\widetilde V}(\log E)(-E)=\Omega_V^{[p]}.
\tag{8}
$$

For an isolated singularity, the Du Bois blowup triangle identifies, for $p>0$,

$$
\underline\Omega_V^p\simeq
R\pi_*\Omega^p_{\widetilde V}(\log E)(-E).
\tag{9}
$$

This is the specialization of [Du Bois, Proposition 4.11](https://www.numdam.org/item/10.24033/bsmf.1932.pdf#page=33), using (7) and the simple-normal-crossing description of the exceptional divisor. Equations (6)–(9) prove (2) for $p=1,2$ at $v$. For $p=0$, rational singularities are Du Bois. For $p=3$, the sheaf in (9) is $\omega_{\widetilde V}$, and rationality plus Grauert–Riemenschneider vanishing gives $R\pi_*\omega_{\widetilde V}\simeq\omega_V=\Omega_V^{[3]}$.

The link is a connected oriented five-manifold. For an isolated rational threefold singularity, $H^1(L_v,\mathbf C)=H^4(L_v,\mathbf C)=0$, as also shown in the proof of Theorem 2.1(i) above. Poincaré duality on the link and (4) give $H^2(L_v,\mathbf C)=0$. Thus its only rational cohomology groups are in degrees zero and five. In particular $V$ is a rational homology manifold near $v$.

## Endpoint consequence

Along each singular elliptic curve, the accepted ADE product theorem gives local quotient charts. [Du Bois, Theorem 5.3](https://www.numdam.org/item/10.24033/bsmf.1932.pdf#page=36) identifies the Du Bois graded pieces with reflexive forms on such charts. Together with the local calculation, this proves (2) on all of $Y$.

The Du Bois complex computes ordinary complex cohomology. Its filtered Euler identity therefore becomes

$$
e(Y)=\sum_{p=0}^3(-1)^p\chi(Y,\underline\Omega_Y^p)
=\sum_{p=0}^3(-1)^p\chi(Y,\Omega_Y^{[p]}).
\tag{10}
$$

At the endpoint, $\chi(\mathcal O_Y)=\chi(\omega_Y)=0$ by rationality and the strict Calabi–Yau source. The accepted reflexive Euler theorem gives $\chi(\Omega_Y^{[1]})=0$, and the accepted maximal Cohen–Macaulay duality gives $\chi(\Omega_Y^{[2]})=-\chi(\Omega_Y^{[1]})=0$. Substituting into (10) proves $e(Y)=0$.

Every point of $Y$ is also a rational homology manifold point: this was proved at the isolated points, while quotient charts have this property along the curves. Thus ordinary rational cohomology satisfies Poincaré duality, so $b_4(Y)=b_2(Y)$ and $b_5(Y)=b_1(Y)$. The resolution has connected fibres and $H^1(Y,\mathbf Q)\hookrightarrow H^1(X,\mathbf Q)=0$, giving $b_1=b_5=0$. The exponential sequence, $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$, and pullback to the smooth projective source identify $b_2(Y)=\rho(Y)$. Hence

$$
0=e(Y)=2+2\rho(Y)-b_3(Y),
$$

which proves the second equality in (1). This derivation does not need a separate global purity theorem.

## Exceptional Euler term

For a good resolution of an isolated rigid rational Gorenstein point, let $r$ be the number of exceptional surfaces. [Friedman–Laza, Proposition 3.1(v)](https://epiga.episciences.org/14673/pdf#page=10) gives

$$
b_2(E)=r+b_2(L_v)=r.
\tag{11}
$$

Also $b_0(E)=1$, $b_1(E)=0$, $b_4(E)=r$, and $b_i(E)=0$ for $i>4$. Thus

$$
\boxed{e(E)-1=2r-b_3(E).}
\tag{12}
$$

In the simple-normal-crossing case, the weight spectral sequence and semipurity identify $H^3(E)$ with $\bigoplus_i H^3(E_i)$, so

$$
b_3(E)=2\sum_i h^1(E_i,\mathcal O_{E_i}).
\tag{13}
$$

In particular, a good crepant resolution with rational exceptional surfaces has strictly positive local Euler change $2r$. More generally, $h^1(E_i,\mathcal O_{E_i})\le1$ for every component is sufficient for nonnegative change. This note does not establish that condition for an arbitrary crepant resolution.

Rigidity does not immediately kill the group in (13). Theorem 2.1(iii) cited above splits

$$
H^1(\widetilde V,\Omega^2_{\widetilde V})
\simeq
H^1(\widetilde V,\Omega^2_{\widetilde V}(\log E)(-E))
\oplus H_E^1(\widetilde V,\Omega^2_{\widetilde V}).
\tag{14}
$$

The second summand is the kernel of the map to $T^1$ and realizes the relevant Hodge piece of $H^3(E)$. Thus $T^1=0$ kills the first summand but does not formally kill the second. The compact-support argument cannot replace it by logarithmic cohomology: the entire hypercohomology of $\Omega^\bullet_{\widetilde V}(\log E)(-E)$ already vanishes for every such local representative, by Lemma 1.7 of the same paper.

For an arbitrary smooth crepant resolution whose fibre is not a simple-normal-crossing divisor, resolving that fibre introduces noncrepant blowups. Its Euler characteristic cannot be substituted for the crepant fibre's Euler characteristic without recording those blowup corrections. In particular, (12) alone is not yet a general sign theorem for the original $g$.

## Unbounded rigid cyclic example

For every $n\ge1$, put $r=2n+1$ and

$$
V_n=\mathbf A^3/\tfrac1r(1,1,r-2).
\tag{15}
$$

The weights sum to $r$, and each is coprime to $r$. Consequently the group lies in $\mathrm{SL}_3$, acts freely away from the origin, and the quotient is an isolated Gorenstein canonical singularity. Its toric cone is simplicial, so it is $\mathbf Q$-factorial even analytically.

Both reflexive differential sheaves are maximal Cohen–Macaulay. Indeed, with $S=\mathbf C[x,y,z]$ and $A=S^{\mu_r}$, each covariant module $(S\otimes W)^{\mu_r}$ is an $A$-direct summand of the maximal Cohen–Macaulay module $S\otimes W$, by the Reynolds operator. Off the origin the quotient map is étale, identifying the covariants for $W=(\mathbf C^3)^*$ and $W=\mathbf C^3$ with the cotangent and tangent sheaves. Reflexivity extends these identifications across the origin. The local Ext argument already accepted in the endpoint note therefore gives $T^1_{V_n,0}=0$.

An explicit smooth projective crepant toric resolution avoids a classification theorem. In

$$
N=\mathbf Z^3+\mathbf Z\tfrac1r(1,1,r-2),
$$

start with the positive octant and insert the rays

$$
v_k=\tfrac1r(k,k,r-2k),\qquad 1\le k\le n.
\tag{16}
$$

Insert them in increasing order, each time making the star subdivision of the remaining cone $\langle e_1,e_2,v_{k-1}\rangle$, where $v_0=e_3$. The final maximal cones are

$$
\langle e_1,v_{k-1},v_k\rangle,
\quad\langle e_2,v_{k-1},v_k\rangle\quad(1\le k\le n),
\qquad\langle e_1,e_2,v_n\rangle.
\tag{17}
$$

Each has determinant of absolute value $1/r$ in standard coordinates, exactly the covolume of $N$, and therefore is smooth. All generators lie in the height-one plane $x+y+z=1$, so the resolution is crepant. Each star subdivision is projective, so their composite is projective.

The exceptional fibre $F_n$ has $n$ irreducible surfaces. Every positive-dimensional torus orbit has Euler characteristic zero, while (17) gives $2n+1$ fixed points, all over the origin. Consequently

$$
\boxed{e(F_n)-1=2n,\qquad\rho(\widetilde V_n/V_n)=n.}
\tag{18}
$$

The relative Picard rank follows as well from the $n+3$ rays modulo the rank-three character lattice; the original affine simplicial cone has rational Picard rank zero. Thus the endpoint's local assumptions alone imply neither zero local Euler change nor a uniform bound for that change or for the number of exceptional divisors.

These are local examples, not constructed global endpoints. A Cartier divisor pulled back from $V_n$ is locally trivial and restricts trivially to $F_n$. Hence conditions involving only pullback divisor pairings do not impose a local numerical cost that grows with $n$. A global bound must use information beyond these isolated germs.

## Remaining gap

The ordinary coarse endpoint Euler characteristic is now determined without classifying isolated rigid singularities. After resolving the ADE elliptic curves, their Euler contribution is zero. The unresolved sign question is the Euler contribution of a general isolated rigid canonical Gorenstein point with a smooth projective crepant source, particularly the supported $H^3$ term in (12) and its version for a fibre that is not simple normal crossing. The logarithmic vanishing used to prove (1) leaves precisely that term untouched.
