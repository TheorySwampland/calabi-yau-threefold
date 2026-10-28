# Principalizing the whole null fibre

Date: 2026-10-28. Starting state: `bd9e8da`. Status: a new whole-cycle construction and its generation, bigness, and contact criteria; pending separate mathematical review. The construction changes the moving section series. It is not an isolated point subtraction or a repeated canonical endpoint for the unchanged series.

## Result

Let $T$ be smooth projective and birational to a smooth strict Calabi–Yau threefold. Suppose $M$ is a generated big Cartier divisor and its actual normal Stein model is

$$
h:T\longrightarrow B,\qquad M=h^*H,
$$

where $H$ is ample generated Cartier and $h$ is birational with connected fibers. Fix $z\in B$ and assume the **entire scheme fiber** is the reduced union

$$
h^{-1}(z)=E\cup C_1\cup\cdots\cup C_s.
\tag{1}
$$

Here $E$ is an E3, E4, or E5 exceptional divisor for a separate Mori point contraction $f:T\to Y$, the $C_i$ are smooth pairwise disjoint curves not contained in $E$, and every $C_i$ meets $E$ transversely in its smooth locus. Put

$$
t_i=E C_i\ge1,\qquad t=\sum_i t_i,\qquad
n_i=\deg N_{C_i/T}=2g(C_i)-2-K_TC_i,
\qquad w=M^3.
$$

Blow up all $C_i$ simultaneously:

$$
g:W\longrightarrow T,\qquad F_i=\operatorname{Exc}_i(g),\qquad
Z=g^*E+\sum_iF_i.
$$

Then

$$
\boxed{I_z\mathcal O_W=\mathcal O_W(-Z),\qquad
Z-K_{W/T}=g^*E.}
\tag{2}
$$

In particular, the candidate and its adjoint are

$$
\boxed{P=g^*M-Z,\qquad
D=K_W+P=g^*(K_T+M-E).}
\tag{3}
$$

**Generation and bigness criterion.** If the actual sheaf $I_z\otimes H$ is generated on the normal model $B$, then $P$ is free **and big**. Bigness is automatic in this precise scope; it does not need an additional cube assumption.

Consequently, if $K_T+M-E$ is nef and big, (3) is an actual smooth integral admissible pair. For E3/E4, the latter condition follows from

$$
M=f^*M_0,\qquad K_Y+M_0\text{ nef and big}.
\tag{4}
$$

In that case

$$
\boxed{D^3=\operatorname{vol}(K_T+M).}
\tag{5}
$$

Thus an already produced strict comparison $\operatorname{vol}(K_T+M)<\nu_{\rm old}$ gives a genuine smaller admissible objective. The attached curves no longer obstruct nefness of the moving divisor: their blowups are part of $Z$, and their order-one costs exactly match the new canonical discrepancies.

The scheme equality (1) and the unscaled generation of $I_zH$ are hypotheses to be produced. Neither follows from the reduced support or from generation of $M$ alone.

## Why the entire ideal principalizes in one curve step

Write $C=\coprod_iC_i$. Since $E$ is Cartier and meets the smooth $C$ transversely without containing it, the reduced union has ideal

$$
I_{E\cup C}=I_E\cap I_C=\mathcal O_T(-E)I_C.
\tag{6}
$$

This follows locally from $(x)\cap(y,z)=x(y,z)$ at an intersection point, with $E=(x=0)$ and $C=(y=z=0)$. Assumption (1) makes (6) the actual pulled-back point ideal, not merely an ideal with the same support.

The blowup of the disjoint smooth curves gives

$$
I_C\mathcal O_W=\mathcal O_W(-\sum_iF_i),\qquad
K_{W/T}=\sum_iF_i.
$$

No $F_i$ is a component of $g^*E$, since its center is not contained in $E$. These identities prove (2)–(3). The ambient $W$ is smooth. In E4 the transformed exceptional quadric may remain singular as a divisor; resolving that divisor's support is unnecessary for principalizing the ideal or constructing the smooth admissible ambient variety.

If $I_zH$ is generated, pulling its evaluation to $W$ generates $P$. This is a new section series, namely the sections vanishing on the whole null fiber. It includes the curve correction that the impossible isolated subtraction omitted.

## Point-ideal generation on the normal model forces a big projection

The following elementary observation supplies the bigness assertion.

**Lemma.** Let $B$ be normal projective and nonuniruled, and let $H$ be ample generated. If $I_zH$ is generated at every point of $B$, the moving system obtained by resolving it is big.

**Proof.** The complete $H$-morphism

$$
\phi:B\longrightarrow V\subset\mathbf P^{r-1},\qquad r=h^0(B,H),
$$

is finite because $H$ is ample. The sections of $I_zH$ are exactly the hyperplanes through $\phi(z)$. Their generated ideal therefore gives

$$
\phi^{-1}(\phi(z))=\{z\}\quad\text{scheme-theoretically}.
\tag{7}
$$

A finite morphism of integral varieties with such a fiber has generic degree one. Indeed the stalk of its finite direct-image algebra has fiber dimension one, so its unit generates that module by Nakayama. The local finite algebra equals the target local ring, and their function fields agree. Equivalently, a finite module's fiber dimension is at least its generic rank.

Thus $V$ is birational to the nonuniruled $B$. Projection of an integral threefold $V$ from one of its points has image of dimension at least two. If it had dimension two, a general projection fiber would be the entire line through the center. The threefold would be a cone with that center as vertex, hence uniruled. This is impossible. The projection has three-dimensional image, and its resolved generated divisor is big. $\square$

Here $B$ is birational to the nonuniruled $T$, so the lemma applies. The divisor resolving this projection is precisely $P$ in (3).

This argument requires generation of the actual point ideal on the **normal Stein model**. It must not be replaced by generation of the pullback of a point ideal from the possibly nonnormal complete projective image. A finite map can have a nonreduced point fiber whose ideal becomes reduced after birational pullback. The weaker image-fiber construction is treated separately below.

## The full cycle and its canonical cost

Let

$$
c_E=E^3=
\begin{cases}
2,&\mathrm{E3/E4},\\
4,&\mathrm{E5}.
\end{cases}
$$

All mixed intersections of $M$ with cycles supported in its fiber vanish. The ordinary smooth-curve blowup formulas therefore give

$$
\boxed{P^3=w-c_E+\sum_i(3t_i+n_i).}
\tag{8}
$$

Define

$$
\beta_i=-2t_i-n_i
=K_TC_i-2g(C_i)+2-2t_i.
$$

More precisely, writing $\widetilde E=g^*E$,

$$
\boxed{
P^2\widetilde E=c_E-t,\qquad
P^2F_i=\beta_i,\qquad
Z^3=(c_E-t)+\sum_i\beta_i,\qquad
P^3=w-Z^3.}
\tag{9}
$$

For example, on $F_i$ one has $P=(g^*(M-E)-F_i)|_{F_i}$, and the first two terms contribute $2(M-E)C_i=-2t_i$, while $F_i^3=-n_i$. This proves the middle formula and records the full normal-bundle contribution.

Whenever $P$ is nef, (9) implies the necessary conditions

$$
\boxed{t\le c_E,\qquad
K_TC_i\ge2g(C_i)-2+2t_i.}
\tag{10}
$$

Thus reduced transverse whole-fiber generation allows at most two attached contact points in E3/E4 and at most four in E5. In particular there are at most that many disjoint attached curves. This is an actual feasibility restriction on (1), not a bound inferred from the reduced support alone.

For E3/E4, (4) gives $K_T+M-E=f^*(K_Y+M_0)$, proving nefness, bigness, and (5). For E5, (3) instead retains

$$
K_T+M-E=f^*(K_Y+M_0)-\tfrac12E.
\tag{11}
$$

Its nefness is a separate requirement; generation of the full moving ideal does not prove it here. If it is nef, its cube is $(K_Y+M_0)^3-1/2$. The new curve discrepancies cancel in both cases; the original index-two point correction in (11) does not cancel.

## The weaker raw-image sector and its cone exception

Suppose instead that (1) is the entire reduced scheme fiber over a point of the **raw complete $M$-image**, and that hyperplanes through this image point generate its pulled-back ideal. The same construction still gives a free $P$ and (2), (3), and (8)–(10). It does not automatically satisfy the normal-model point-ideal hypothesis of the lemma.

The full point system has

$$
h^0(W,P)=h^0(T,M)-1=r-1.
\tag{12}
$$

Indeed its sections are exactly the kernel of evaluation at that image point; the pulled-back fiber ideal is radical by (1), so principalization adds no further sections by integral closure.

There is nevertheless an effective bigness test in E3/E4. If $t=1$, the restriction of $P$ to $\widetilde E$ is the hyperplane system of the quadric through one smooth point, after blowing up that point. It has square one and three sections. If $P^3=0$, its image would be a surface dominated by $\widetilde E$, so restriction would inject all its global sections into that three-dimensional space. Equation (12) would give $r\le4$. Hence

$$
\boxed{\mathrm{E3/E4},\quad t=1,\quad h^0(T,M)\ge5
\quad\Longrightarrow\quad P\text{ is big}.}
\tag{13}
$$

Under (4), this is another actual whole-fiber repair sector, even without identifying the raw point ideal with the point ideal of the normal model.

For $r\ge5$, the only possible zero-cube case in the attached E3/E4 setting has $t=2$. The transformed quadric then maps to a line under its free restricted pencil, while the whole projected image has dimension two. Equivalently, the raw complete $M$-image is a cone with the chosen vertex. No general exclusion of this remaining cone case is proved.

The analogous restriction test for E5 gives a useful conditional refinement: if $1\le t\le3$, then $P^2\widetilde E=4-t>0$ and $h^0(\widetilde E,P|_{\widetilde E})=6-t$. Thus $r\ge8-t$ forces $P$ big. The separate nefness gate in (11) remains even in this sector.

## Scope of the new operation

For the reduced transverse full fiber, the anti-nef exceptional cycle includes both the old surface and every attached curve extraction. The order-one curve multiplicities agree exactly with their relative canonical discrepancies. This makes the moving divisor potentially nef while the new adjoint is the pullback of a precisely identified old divisor, rather than a formal numerical correction.

The unresolved production requirements are the **whole scheme** equality (1), unscaled point-ideal generation in the correct model, and the nef adjoint condition (automatic under (4) for E3/E4, separately retained for E5). Nonreduced fibers, intersecting attached curves, and higher principalization multiplicities have different discrepancy terms and are not covered by (2). No general smaller adjoint minimum or unrestricted Hodge bound is asserted.
