# Free conic deformation with isolated nodes

Date: 2026-10-25. Status: new extension of the conic cotangent argument to a disjoint ordinary small exceptional locus, pending separate mathematical review. Extra isolated ordinary curves do not obstruct the global free-quotient surjection or unobstructedness. The actual full-smoothing conclusion under the curve-span condition is proved in [conic-node-span-removal.md](conic-node-span-removal.md).

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Suppose its entire exceptional locus is

$$
\operatorname{Exc}(g)=E\sqcup L_1\sqcup\cdots\sqcup L_m,
\tag{1}
$$

where the union is disjoint, each $L_j\simeq\mathbf P^1$ has normal bundle $\mathcal O(-1)^{\oplus2}$ and maps to a distinct ordinary double point $q_j$, and $E$ is a smooth rational conic surface mapping to $C\simeq\mathbf P^1$. Assume that near $E$ the map is the blowup of the reduced curve $C$ in a canonical hypersurface target. Write

$$
N=\#\{\text{simple reducible conic fibres}\},\quad
d=E^3=8-N,\quad \rho=\rho(X/Z),\quad h=h^{2,1}(X),
\tag{2}
$$

and assume $N\ge4$. Let $D=p_1+\cdots+p_N$ be the reduced conic discriminant and set

$$
\mathscr L=K_C^2(D)\simeq\mathcal O_C(N-4).
\tag{3}
$$

Then the following statements hold.

* The global map $T\operatorname{Def}(Z)\to H^0(C,\mathscr L)$ onto the free conic deformation quotient is surjective.
* The full analytic deformation base is smooth and

$$
\boxed{\dim\operatorname{Def}(Z)=h+2N-2+m-\rho.}
\tag{4}
$$

* A tangent vector whose free image has simple zeros disjoint from $D$ integrates, and every such integration smooths a neighbourhood of $C$. Its sufficiently small nonzero fibres have at worst ordinary double points coming from the $q_j$.
* If $T$ is any actual nearby full smoothing, then

$$
\boxed{
\Delta h^{1,1}=-\rho,\quad
\Delta h^{2,1}=2N-2+m-\rho,\quad
\Delta S=2N-2+m-2\rho.
}
\tag{5}
$$

The free lift alone does not assert that the isolated nodes smooth. The companion [span-removal theorem](conic-node-span-removal.md) proves that they do smooth globally when every $[L_j]$ lies in the ambient span of the conic fibre components. In that case $\rho\le N+1$, so (5) gives $\Delta S\ge m-4\ge-4$. The [specialization theorem](conic-node-null-prime-decrease.md) then gives a decrease in the carried null-prime count.

The case $m=0$ has a primary literature formulation: [Namikawa, *Global Smoothing of Calabi–Yau Threefolds II*, Theorem 2.1, Lemma 2.2 and Theorem 2.3, pp. 65–67](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/834E0E32CD342F773F21135F2AE661B8/S0010437X01000057a.pdf/div-class-title-global-smoothing-of-calabi-yau-threefolds-ii-div.pdf#page=11), gives the dimension, free-quotient surjectivity and full smoothing for $N\ge4$. The earlier [free-conic note](free-conic-smoothing.md) supplies a direct analytic smoothing proof. The extension here is the addition of the disjoint small-resolution terms.

## The ordinary small-resolution term

Near one $L_j$, use a standard small-resolution chart with coordinates $(u,a,b)$ mapping to the node

$$
xy-zw=0,
\qquad (x,y,z,w)=(a,ub,ua,b).
\tag{6}
$$

Put $R=\mathbf C\{u,a,b\}$. The pulled-back cotangent module has presentation

$$
g^*\Omega_Z^1=R^4/R(ub,a,-b,-ua).
\tag{7}
$$

The differential map sends its four generators to $da$, $u\,db+b\,du$, $u\,da+a\,du$ and $db$. The kernel of the map from $R^4$ is exactly the relation in (7): a vector in the kernel satisfies

$$
c_1=-uc_3,\quad c_4=-uc_2,\quad bc_2+ac_3=0,
$$

and the regular sequence $(a,b)$ gives $(c_2,c_3)=(av,-bv)$. Thus $g^*\Omega_Z^1\to\Omega_X^1$ is injective near $L_j$, and its cokernel is $R/(a,b)\,du$. These cokernels glue as $i_{j*}\Omega_{L_j}^1$, where $i_j:L_j\hookrightarrow X$.

For the codimension-two regular embedding $i_j$, local duality and $\det N_{L_j/X}=\mathcal O(-2)$ give

$$
\mathcal Ext^1_X(i_{j*}\Omega_{L_j}^1,\mathcal O_X)=0,
\qquad
\mathcal Ext^2_X(i_{j*}\Omega_{L_j}^1,\mathcal O_X)=i_{j*}\mathcal O_{L_j}.
\tag{8}
$$

The higher sheaf Ext groups vanish. In particular an outside ordinary curve adds one section to the local deformation contribution, but does not add a term to the dual tangent-sheaf extension.

## The conic kernel is unchanged

Let $j:E\hookrightarrow X$ and put

$$
B=j_*\Omega_{E/C}^1\oplus\bigoplus_{a=1}^m i_{a*}\Omega_{L_a}^1,
\quad A=\ker(\Omega_X^1\to B),\quad M=g^*\Omega_Z^1.
$$

The conic calculation and (7) yield

$$
0\longrightarrow A\longrightarrow\Omega_X^1\longrightarrow B\longrightarrow0,
\tag{9}
$$

$$
0\longrightarrow G\longrightarrow M\longrightarrow A\longrightarrow0,
\quad
G=j_*\bigl(\omega_E\otimes p^*\mathcal O_C(d-4)\bigr).
\tag{10}
$$

There is no summand of $G$ supported on an outside curve. Since the local targets are hypersurfaces, their cotangent presentations remain left exact on pullback to the smooth integral source. Hence the usual derived cotangent comparison, together with $Rg_*\mathcal O_X=\mathcal O_Z$, still identifies

$$
\operatorname{Ext}^1_X(M,\mathcal O_X)=T\operatorname{Def}(Z).
\tag{11}
$$

The global dual of (10) contains

$$
T\operatorname{Def}(Z)
\longrightarrow\operatorname{Ext}^1_X(G,\mathcal O_X)
\xrightarrow{\delta}\operatorname{Ext}^2_X(A,\mathcal O_X),
\qquad
\operatorname{Ext}^1_X(G,\mathcal O_X)=H^0(C,\mathscr L).
\tag{12}
$$

The Serre dual of $\delta$ is the boundary $H^1(X,A)\to H^2(X,G)$. Since $H^0(X,B)=0$, (9) identifies $H^1(X,A)$ with the ambient divisor classes whose restrictions have degree zero on every conic fibre component and every $L_a$. These are precisely the classes numerically trivial on all $g$-contracted curves. They are generated over $\mathbf C$ by pullbacks of Cartier divisor classes from $Z$; their $d\log$ classes lift through $H^1(X,M)$. Therefore

$$
\delta=0.
\tag{13}
$$

This is the argument of [Gross, *Primitive Calabi–Yau Threefolds*, diagram (1.7.2) and the proof of Theorem 1.9, pp. 18–19](https://arxiv.org/pdf/alg-geom/9512002#page=18), with the additional degree conditions from (8). The extra nodes strengthen the numerical-triviality condition in its kernel; they do not change the kernel sheaf $G$. Equations (12)–(13) prove free-quotient surjectivity.

## The mixed tangent dimension

Set $T'=\mathcal Hom_X(A,\mathcal O_X)=\mathcal Hom_X(M,\mathcal O_X)$. Since the node terms have zero first sheaf Ext in (8), dualizing (9) gives the same extension as for the pure conic contraction:

$$
0\longrightarrow T_X\longrightarrow T'\longrightarrow j_*p^*\omega_C\longrightarrow0.
\tag{14}
$$

Its boundary on $H^1(p^*\omega_C)\simeq\mathbf C$ is injective, because its dual evaluates the ambient divisor $E$ with degree $-2$ on a general fibre. Hence $H^1(X,T_X)\simeq H^1(X,T')$.

The second restriction map now has target

$$
H^1(X,B)=
\bigl(\operatorname{Pic}(E)\otimes\mathbf C\bigr)/\mathbf C[f]
\oplus\mathbf C^m.
\tag{15}
$$

Its rank is $\rho$: its dual records exactly all the curve classes contracted by $g$. The two restriction ranks are consequently $1$ and $\rho$, just as in [the pure conic rank argument](nonprimitive-conic-tangent-rank.md#the-two-restriction-ranks). It follows that

$$
\dim\ker\!\left(H^2(X,T')\to\operatorname{Ext}^2_X(A,\mathcal O_X)\right)=\rho-1.
\tag{16}
$$

Put $P_A=\mathcal Ext^1_X(A,\mathcal O_X)$ and $P=\mathcal Ext^1_X(M,\mathcal O_X)$. The former consists of the $N$ length-one conic-node contributions and the $m$ copies $i_{a*}\mathcal O_{L_a}$ in (8), so

$$
h^0(P_A)=N+m,\quad H^1(P_A)=0,
\quad
0\longrightarrow P_A\longrightarrow P\longrightarrow j_*p^*\mathscr L\longrightarrow0.
\tag{17}
$$

Thus $h^0(P)=N+m+(N-3)=2N+m-3$. Equation (13) makes $\operatorname{Ext}^2_X(A,\mathcal O_X)\to\operatorname{Ext}^2_X(M,\mathcal O_X)$ injective. The local-to-global Ext sequence and (16) therefore give

$$
\dim T\operatorname{Def}(Z)-h
=(2N+m-3)-(\rho-1)=2N-2+m-\rho.
\tag{18}
$$

The target deformation sheaf has free conic quotient $\mathscr L$ and only finite-length additional terms, including one at every outside node. Since $N\ge4$, $H^1(Z,\mathcal T_Z^1)=0$. The target is locally a hypersurface, so its formal local obstruction group vanishes. Canonical Calabi–Yau unobstructedness, in the form used in [the free-conic proof](free-conic-smoothing.md#the-exact-dimension-below-degree-five), makes the full base smooth. This proves (4).

## Actual deformation near the curve

Choose a free section whose zeros are simple and avoid $D$, lift it using (12), and integrate it using (4). The [local analytic proof for a free conic section](free-conic-smoothing.md#a-free-section-smooths-the-full-target) applies without change on a neighbourhood of $C$: away from $D$ a hypothetical limiting singular point would be a double zero of the free section; at a marked point the nonzero first-order constant term excludes a singular point independently of accompanying torsion coordinates.

The remaining central singularities are the isolated $q_a$. Their miniversal equation along an actual arc is

$$
xy-zw=\sigma_a(\epsilon).
\tag{19}
$$

If $\sigma_a$ is not identically zero, it is nonzero on a sufficiently small punctured disk. Otherwise the node persists as a locally trivial node family. Hence the constructed general fibres have only ordinary double points. An ample Cartier line bundle on the rational-singularity target extends, so these are actual projective deformations.

## Hodge change on a full smoothing

The conic virtual Euler defect is $4N-4$. Each disjoint ordinary small-resolution component contributes an additional defect $2$. Locality of the cotangent or Milnor calculation therefore gives, for any full smoothing $T$,

$$
e(X)-e(T)=4N-4+2m.
\tag{20}
$$

Writing $\delta=h^{1,1}(X)-h^{1,1}(T)$ and $G=h^{2,1}(T)-h$, Cartier Picard extension and (20) give

$$
\delta+G=2N-2+m,\qquad \delta\le\rho.
\tag{21}
$$

Open versality on the smooth base (4) gives $G\le2N-2+m-\rho$. The opposite inequality follows from (21), so equality holds and $\delta=\rho$. This proves (5).

No bound on the number or total rank of arbitrary isolated small curves was used. The uniform cost becomes available only after the companion argument places their classes in the conic span and proves full smoothability there.
