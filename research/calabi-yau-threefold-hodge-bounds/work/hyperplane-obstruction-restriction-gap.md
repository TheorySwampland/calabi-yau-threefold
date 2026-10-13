# Hyperplane restriction and the actual obstruction equation

## Status

Pending review. The canonical-surface multiplication theorem supplies surjections among coherent obstruction groups. This note identifies the geometric restriction diagram and gives an explicit differential graded Lie algebra showing that those linear maps, even with the accepted tangent and obstruction cutoffs, do not by themselves make the cubic or quartic Kuranishi equations redundant.

The example is a formal deformation model, not a Calabi–Yau threefold. It does not rule out additional identities coming from the geometry of vector fields. Its purpose is to locate precisely the extra compatibility needed by a restriction-based integration argument.

## Marking a hyperplane

Let $X$ be a smooth strict Calabi–Yau threefold and $H$ very ample. Put

$$
\pi:U=\operatorname{Tot}(H^{-1})\setminus X\longrightarrow X,
\qquad
V_k=H^1(U,T_U)_{-k},\qquad W_k=H^2(U,T_U)_{-k}.
$$

The accepted [negative-weight calculation](negative-weight-semiregularity-gap.md) identifies

$$
V_k\simeq H^1(X,T_X(-kH)),\qquad
W_k\simeq H^1(X,\Omega_X^1(kH))^*\quad(k>0).
$$

Choose a smooth $S=(\sigma=0)\in|H|$. The section $\sigma$ determines a global regular function $F$ of weight one on $U$. Its smooth zero divisor is

$$
D=\pi^{-1}(S)\simeq\operatorname{Tot}(K_S^{-1})\setminus S.
$$

Arbitrary vector fields on $U$ do not restrict to vector fields on $D$. The correct sheaf of Lie algebras is

$$
\mathcal L=T_U(-\log D).
$$

**Proposition.** For every $k>0$, the inclusion into $T_U$ induces an isomorphism

$$
H^2(U,\mathcal L)_{-k}\xrightarrow{\sim}W_k.
\tag{1}
$$

For $k\ge2$ it also induces $H^1(U,\mathcal L)_{-k}\simeq V_k$, while in weight minus one there is an exact sequence

$$
0\longrightarrow\mathbf C
\longrightarrow H^1(U,\mathcal L)_{-1}
\longrightarrow V_1\longrightarrow0.
\tag{2}
$$

**Proof.** The logarithmic tangent sequence is

$$
0\longrightarrow\mathcal L\longrightarrow T_U
\xrightarrow{\delta\mapsto\delta(F)|_D}
\mathcal O_D(D)\longrightarrow0.
$$

Taking weight $-k$, the cohomology of the final term is the cohomology on $S$ of $(1-k)K_S$. Its first cohomology vanishes for every $k>0$: use $q(S)=0$ for $k=1$, and Serre duality and Kodaira vanishing for $k\ge2$. Its zeroth cohomology is $\mathbf C$ for $k=1$ and zero for $k\ge2$.

Moreover, the normal map factors as

$$
T_U\xrightarrow{\delta\mapsto\delta(F)}\mathcal O_U
\longrightarrow\mathcal O_D,
$$

with the indicated weight shift by one. The middle second-cohomology group is

$$
H^2(U,\mathcal O_U)_{1-k}
=H^2(X,(1-k)H)=0.
$$

Here strictness treats $k=1$, and Kodaira vanishing and duality treat $k\ge2$. Thus the map from $W_k$ to the normal term in degree two is zero, proving (1).

Finally $H^0(U,T_U)_{-k}=0$: the weight-$-k$ Atiyah sequence reduces this to $H^0(X,-kH)=0$ and $H^0(X,T_X(-kH))=0$, the latter following from $T_X\simeq\Omega_X^2$ and negative Kodaira–Akizuki–Nakano vanishing. The degree-one portion of the same long exact sequence proves (2) and the remaining assertion. $\square$

Thus marking the hyperplane preserves the entire negative obstruction space. The extra weight-minus-one tangent in (2) moves the principal divisor by a constant; it does not remove an obstruction coordinate.

## What restriction to the surface cone detects

There is a second exact sequence

$$
0\longrightarrow F T_U\longrightarrow\mathcal L
\longrightarrow T_D\longrightarrow0.
\tag{3}
$$

Multiplication by $F$ identifies the weight-$-k$ part of the first term with $(T_U)_{-(k+1)}$. Using (1), its degree-two long exact sequence gives

$$
\ker\left(W_k\longrightarrow H^2(D,T_D)_{-k}\right)
=\operatorname{im}\left(W_{k+1}\xrightarrow{\cdot F}W_k\right).
\tag{4}
$$

Under the identifications above, the dual of the map on the right is precisely

$$
H^1(X,\Omega_X^1(kH))
\xrightarrow{\cdot\sigma}
H^1(X,\Omega_X^1((k+1)H)).
$$

Now assume $\operatorname{Pic}(X)=\mathbf ZH$ and $c_2(X)H<H^3$. For very general $S$, the accepted [canonical-surface theorem](canonical-surface-negative-tangent-bound.md), equation (4), makes the maps for $k=2,3,4$ surjective. Hence

$$
W_4\hookrightarrow W_3\hookrightarrow W_2,
$$

and the [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md) gives $W_5=0$. Formula (4) therefore says:

* The image of weight-minus-two obstruction restriction is $W_2/W_3$.
* The image of weight-minus-three obstruction restriction is $W_3/W_4$.
* Weight-minus-four obstruction restriction is injective on $W_4$.

These are statements about the targets of obstruction maps. They do not identify the restricted Kuranishi equations with zero, or identify cubic and quartic equations as polynomial consequences of quadratic ones. In particular, the surface vanishing of higher negative **tangent** groups is not vanishing of these degree-two **obstruction** groups.

## Independent equation with the same linear pattern

Here is an explicit finite differential graded Lie algebra over $\mathbf C$. The differential has cohomological degree one; the bracket has degree zero and adds the listed weights. All unlisted components and brackets are zero.

Its degree-one basis is

$$
a,b,c\text{ of weight }-1,\qquad
u,v\text{ of weight }-2,\qquad
w\text{ of weight }-3.
$$

Its degree-two basis is

$$
A,B,P_2\text{ of weight }-2,\qquad
C,P_3\text{ of weight }-3,\qquad
P_4\text{ of weight }-4.
$$

Every degree-two element is central. Define

$$
du=A,\qquad dv=B,\qquad dw=C,
$$

and define the symmetric brackets of the odd degree-one elements by

$$
[a,a]=2P_2,\quad [b,b]=2A,\quad [c,c]=2B,
\quad [b,u]=P_3,\quad[c,v]=C,\quad[c,w]=P_4.
\tag{5}
$$

This is a differential graded Lie algebra: every iterated bracket vanishes by centrality, and the derivation identity for the differential holds because brackets with degree-two elements vanish. Its cohomology is

$$
H^1_{-1}=\mathbf C^3,\qquad H^1_{-k}=0\ (k\ge2),
$$

$$
H^2_{-2}=\mathbf CP_2,\quad
H^2_{-3}=\mathbf CP_3,\quad
H^2_{-4}=\mathbf CP_4,\qquad
H^2_{-k}=0\ (k\ge5).
\tag{6}
$$

There is also a weight-raising chain map $\mu$ given by

$$
\mu(P_4)=P_3,\qquad\mu(P_3)=P_2,\qquad\mu(P_2)=0,
$$

and zero on every other basis element. It induces injections $W_4\to W_3\to W_2$, dual to surjections among the three one-dimensional $b$ spaces. If desired, a polynomial ring of section variables can act on the complex by sending each linear form $\sigma$ to $\lambda(\sigma)\mu$ for a fixed nonzero linear functional $\lambda$. Every section outside the hyperplane $\ker\lambda$ then gives the required injective chain on $H^2$. This does not assert additional compatibility of that module action with the Lie bracket.

Write a prospective Maurer–Cartan element as

$$
\gamma=xa+yb+zc+Uu+Vv+Ww.
$$

The coefficients of $A,B,C$ in $d\gamma+\tfrac12[\gamma,\gamma]$ force

$$
U=-y^2,\qquad V=-z^2,\qquad W=z^3.
$$

The remaining coefficients are

$$
x^2P_2-y^3P_3+z^4P_4.
$$

Thus, after an inessential target sign change, its Kuranishi map is

$$
\boxed{\kappa(x,y,z)=(x^2,y^3,z^4).}
\tag{7}
$$

All three equations are essential: they form a regular sequence, and their common complex zero is only the origin. In particular, neither the cubic nor the quartic equation is a consequence of the quadratic equation. This holds despite $b_2=b_3=b_4=1$, all higher obstruction weights vanishing, and all tangent weights below minus one vanishing.

The example satisfies exactly the linear multiplication pattern at issue; it does not purport to realize the full Lie–Rinehart structure of vector fields on $U$, or to arise from a Calabi–Yau cone. Therefore it disproves an inference from the coherent surjections alone, rather than disproving a possible geometric strengthening.

## Remaining requirement

The canonical-surface surjections cannot alone replace the three sets of equations by $b_2$ equations or force an integrable negative direction. Formula (4) shows where a further geometric argument must act: it must control the actual obstruction values in the successive surface restriction images, or prove an additional compatibility between multiplication by sections and the transferred Kuranishi operations. Such compatibility is additional data beyond the accepted cohomology surjectivity theorem.
