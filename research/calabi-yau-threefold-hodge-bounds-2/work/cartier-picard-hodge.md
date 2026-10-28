# Cartier Picard cohomology and deformation

Date: 2026-10-28. Starting state: `610b294`. Status: new exact comparison and route deductions from standard mixed-Hodge, Picard-deformation, and Milnor-fibre results; proofs below await separate mathematical review. This note isolates the remaining Cartier Picard group and proves that deforming or smoothing the fixed terminal model does not reduce it. No absolute Picard or Hodge bound is obtained, and no additional external rank theorem is adopted.

## Result

Let $f:X\to Y$ be the projective small crepant contraction supplied by [the low-Chern minimum-selector reduction](nef-model-hodge-transfer.md). Thus $X$ is smooth strict projective Calabi–Yau, $Y$ has isolated terminal Gorenstein singularities, and the actual minimum is $H=f^*A$ for an ample Cartier divisor $A$ on $Y$.

List all irreducible components of the reduced exceptional fibres as $C_1,\ldots,C_N$. Put

$$
r=\rho(X)-\rho(Y),\qquad k=N-r,
\tag{1}
$$

where $\rho(Y)$ denotes the rank of Cartier divisor classes.

**Theorem.** There is an exact sequence of mixed Hodge structures

$$
\boxed{
0\longrightarrow H^2(Y,\mathbf Q)
\xrightarrow{f^*}H^2(X,\mathbf Q)
\xrightarrow{\mathrm{res}}\mathbf Q(-1)^N
\longrightarrow H^3(Y,\mathbf Q)
\longrightarrow H^3(X,\mathbf Q)
\longrightarrow0.
}
\tag{2}
$$

Under the first Chern-class identification, the Cartier subspace is exactly

$$
\boxed{
f^*\operatorname{Pic}(Y)_{\mathbf Q}
=\{D\in\operatorname{Pic}(X)_{\mathbf Q}:D\cdot C_j=0
\text{ for every }j\}.
}
\tag{3}
$$

The remaining weight pieces in (2) are

$$
\boxed{
H^2(Y,\mathbf Q)\simeq\mathbf Q(-1)^{\rho(Y)},\quad
W_2H^3(Y,\mathbf Q)\simeq\mathbf Q(-1)^k,\quad
\operatorname{Gr}^W_3H^3(Y,\mathbf Q)\simeq H^3(X,\mathbf Q).
}
\tag{4}
$$

Furthermore:

* In a sufficiently small projective deformation of the fixed $Y$, every finite collection of Cartier line bundles extends after an étale or analytic base change. A basis of $N^1(Y)_{\mathbf Q}$ remains numerically independent. In particular,

    $$
    \rho(Y_t)\ge\rho(Y)
    \tag{5}
    $$

    for nearby projective fibres in the stated neighbourhood.
* If the deformation is an actual smoothing to a smooth strict Calabi–Yau threefold $Y_t$, then

    $$
    \boxed{H^2(Y,\mathbf Q)\simeq H^2(Y_t,\mathbf Q),
    \qquad \rho(Y_t)=\rho(Y).}
    \tag{6}
    $$

Thus passing from the resolution $X$ to a smoothing of its fixed small target can remove the relative rank $r$, but it preserves the entire Cartier rank already on $Y$. The theorem asserts no existence of such a smoothing; its exact existence criterion is recorded separately in [small-model-smoothing-criterion.md](small-model-smoothing-criterion.md).

## Input

The full [entry](../ENTRY.md) was reread for this batch. The smooth-source and small-model deductions retain their recorded evidence status.

The abstract blowup sequence, its mixed-Hodge compatibility, and weight strictness come from [Deligne, *Théorie de Hodge III*, §8.3](https://www.numdam.org/item/PMIHES_1974__44__5_0/). The line-bundle deformation argument is the square-zero unit sequence and the algebraicity of the relative Picard stack, as described in [the Stacks Project, §108.8](https://stacks.math.columbia.edu/tag/0DM9). The smoothing calculation uses the connectivity and bouquet theorem for an isolated hypersurface singularity from [Milnor, *Singular Points of Complex Hypersurfaces*](https://www.jstor.org/stable/j.ctt1bd6kvv).

The companion [hyperplane-cartier-monodromy.md](hyperplane-cartier-monodromy.md) proves the precise fixed-part and local-node statements used below. Neither note uses the external October 5 top-form rank assertion from the explicitly conditional record.

## The cohomology of the small contraction

Put $P=\operatorname{Sing}Y$ and $E=f^{-1}(P)_{\rm red}$. The abstract blowup square formed by $E\subset X$ and $P\subset Y$ gives

$$
\cdots\longrightarrow H^i(Y)
\longrightarrow H^i(X)\oplus H^i(P)
\longrightarrow H^i(E)
\longrightarrow H^{i+1}(Y)\longrightarrow\cdots.
\tag{7}
$$

Each fibre of $E\to P$ is a connected tree of rational curves. Consequently

$$
H^1(E)=H^3(E)=0,\qquad H^2(E)=\mathbf Q(-1)^N.
$$

The finite set $P$ has no positive-degree cohomology. The degree-two and degree-three part of (7) is therefore exactly (2). Its restriction map is the vector of intersection numbers with the component curves $C_j$.

Since $Y$ has rational singularities, $R^if_*\mathcal O_X=0$ for $i>0$ and

$$
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
$$

The analytic exponential sequence identifies $\operatorname{Pic}(Y)$ with $H^2(Y,\mathbf Z)$. After tensoring with $\mathbf Q$, numerical triviality has zero class: pullback to the smooth $X$ is numerically trivial, and $\operatorname{Pic}^0(X)=0$. Thus

$$
\dim H^2(Y,\mathbf Q)=\rho(Y).
\tag{8}
$$

The first injection in (2), followed by the exponential identification on $X$, proves (3). It also shows directly that $H^2(Y)$ is pure of type $(1,1)$.

The map $H^2(X)\to\mathbf Q(-1)^N$ has rank $r$. Its cokernel is therefore a pure Tate structure $\mathbf Q(-1)^k$. The next map in (2) embeds this cokernel into $H^3(Y)$, with quotient the pure weight-three $H^3(X)$. Strictness of the weight filtration proves (4). In particular

$$
b_3(Y)=b_3(X)+k,
\tag{9}
$$

whereas the small-map theorem says $IH^3(Y)=H^3(X)$. Ordinary and intersection cohomology have different roles even in this isolated terminal setting.

## Cartier classes persist under deformation

Consider a projective flat deformation $\mathcal Y\to B$ with central fibre $Y$. For a square-zero extension with ideal $I$, the exact sequence of units

$$
1\longrightarrow I\otimes\mathcal O_Y
\xrightarrow{u\mapsto1+u}\mathcal O_{\mathcal Y'}^*
\longrightarrow\mathcal O_{\mathcal Y}^*
\longrightarrow1
$$

places the obstruction to extending a line bundle in $H^2(Y,\mathcal O_Y)\otimes I$ and the ambiguity of its isomorphism class in $H^1(Y,\mathcal O_Y)\otimes I$. Both vanish. The relative Picard functor is therefore formally étale at every central line bundle. Its local finite presentation makes any fixed finite collection of these extensions effective after shrinking and, if necessary, an étale base change. The analytic formulation gives the same local conclusion.

Choose Cartier divisors $D_1,\ldots,D_{\rho(Y)}$ forming a rational basis, and extend them together with an ample divisor $A$. The pairing

$$
q_A(D,D')=A\cdot D\cdot D'
\tag{10}
$$

is nondegenerate on $N^1(Y)_{\mathbf R}$. For this small model it can be seen on $X$: the polarization induced by $A$ on $IH^2(Y)=H^2(X)$ has Hodge-index signature $(1,\rho(X)-1)$, and the Cartier subspace contains $A$. Its primitive complement is negative definite, so the restriction to the Cartier subspace has signature $(1,\rho(Y)-1)$.

The matrix $(A D_iD_j)$ has nonzero determinant. All its entries remain constant in the flat polarized deformation. Hence no nonzero rational linear combination of the extended $D_i$ can become numerically trivial on a nearby fibre. This proves (5).

The conclusion concerns Cartier classes. It does not say that every Weil class on the singular central fibre extends as a Cartier divisor, and it does not apply to a new birational contraction that replaces $Y$ by a different target.

## A smoothing preserves the Cartier rank exactly

Now suppose $\mathcal Y\to\Delta$ actually smooths $Y$. Choose disjoint small Milnor neighbourhoods of its singular points. Let $U$ be their complement in the central fibre, with boundary the disjoint union of links $L_p$.

Away from these neighbourhoods, nearby fibres are differentiably identified with $U$. The central local pieces are cones on $L_p$, while nearby local pieces are the Milnor fibres $F_p$. In complex dimension three, the link is simply connected and the Milnor fibre has the homotopy type of a bouquet of three-spheres. Therefore

$$
H^1(L_p,\mathbf Q)=0,
\qquad H^1(F_p,\mathbf Q)=H^2(F_p,\mathbf Q)=0.
\tag{11}
$$

Mayer–Vietoris identifies the degree-two cohomology of both the central and nearby whole spaces with the same kernel:

$$
H^2(Y,\mathbf Q)
\simeq
\ker\left[H^2(U,\mathbf Q)\longrightarrow
\bigoplus_p H^2(L_p,\mathbf Q)\right]
\simeq H^2(Y_t,\mathbf Q).
\tag{12}
$$

For the strict Calabi–Yau smoothing, the nearby $H^2$ is entirely algebraic. Combining (8) and (12) proves (6). This argument uses actual local Milnor fibres of the given smoothing, not an assertion that arbitrary local smoothings globalize.

It follows that even a smoothing which removes every isolated singularity leaves the precise Cartier-rank term in the [singular-jet estimate](terminal-model-theorem-bridge.md). Generality in the deformation space cannot turn that fixed target into a Picard-one source unless its Cartier Picard number was already one.

## What hyperplane variation detects

The companion [hyperplane theorem](hyperplane-cartier-monodromy.md) proves that the fixed part of the smooth hyperplane-section variation is

$$
H^2(S,\mathbf Q)^{\pi_1}=\operatorname{im}H^2(X,\mathbf Q),
\tag{13}
$$

with dimension $\rho(X)$. This is larger than the Cartier subspace when $r>0$. In particular, taking invariant cycles does not recover (3) without separately retaining the intersection functionals $D\mapsto D\cdot C_j$.

There is a concrete local reason. A general family of hyperplanes passing through an ordinary node pulls back to a smooth surface family on the small resolution. Its local monodromy on $H^2$ is the identity, including on non-Cartier source classes. The exceptional $(-2)$ curve on the central surface supplies an intersection functional, but that functional is not encoded by the kernel of a nontrivial monodromy operator. The companion note gives the local coordinate calculation.

Nor does producing a surface curve automatically provide a source divisor to which section atomicity applies. If $S_0\in|mH|$ is smooth and contains a nonzero effective exceptional cycle $Z$, and a source line bundle $D$ satisfies

$$
\mathcal O_{S_0}(D)\simeq\mathcal O_{S_0}(Z),
$$

then

$$
mH^2D=H|_{S_0}\cdot Z=0.
$$

Every nonzero effective source divisor $E$ has $H^2E>0$, because $f$ is small and $A^2\cdot f_*E>0$. Hence $h^0(X,D)=0$, even though $D|_{S_0}$ has a nonzero section. The restriction sequence injects this surface section space into

$$
H^1(X,D-mH).
\tag{14}
$$

Thus an exceptional surface root either fails to extend as a line bundle or fails to lift as an effective source divisor. A positive twist changes this degree-zero situation and does not retain an automatic smaller-selector conclusion.

## The remaining requirement

Write $M=\sum_p\mu_p$, $N=\sum_p n_p$, and $\delta=(M-N)/2\ge0$. The completed singular-jet bound is exactly

$$
h^{2,1}(X)+k+\delta+\frac{Q(d,c)}2
\le\rho(Y)+3c
\tag{15}
$$

for the corresponding very ample polarization. Equations (2)–(4) identify $k$ as a weight-two ordinary-cohomology term and $\rho(Y)$ as the Cartier degree-two cohomology. Equations (5)–(6) show why varying or smoothing this fixed model does not reduce that last rank. Equation (13) shows why hyperplane invariant cycles alone do not isolate it.

No absolute upper bound for $\rho(Y)$, $c$, or the right side of (15) is proved here. A successful next step must supply a geometric restriction on the Cartier lattice itself, or change the target by an actual contraction while controlling the lost divisor and Hodge contributions. This is separate from globalizing local smoothings or producing additional surface Hodge classes. The conditional October rank theorem remains outside the accepted premises and is not used to conclude an absolute bound.
