# The intrinsic fixed part of the quartic canonical image

Date: 2026-10-28. Active baseline: `f2a94a1`. Status: a singular-target canonical model, an actual reflexive algebra and its discriminant double cover, together with exact obstructions to changing the finite order or contracting a positive-degree target curve. These deductions await separate mathematical review. No general vanishing of the intrinsic fixed part or of the residual multiplication coefficient is proved.

## Result

Use the actual quartic generic canonical map from [ruled-height-repair.md](ruled-height-repair.md), over $k=\mathbf C(t)$. Its complete image $T_0$ is now known to be normal, projectively normal and Cohen–Macaulay, with rational singularities. Let $L_0=\mathcal O_{T_0}(1)$, let $p=p_g(S)$, and resolve the complete canonical map on a smooth geometrically integral surface:

$$
h_0:S\longrightarrow T_0,
\qquad K_S=h_0^*L_0+Z,\qquad Z\ge0,
\qquad h^0(T_0,L_0)=p.
\tag{1}
$$

Write its Stein factorization as

$$
S\xrightarrow{\sigma}Y_0\xrightarrow{q_0}T_0,
\qquad F=k(S),\quad R=k(T_0),\quad [F:R]=4,
$$

and define the effective Weil divisors

$$
\bar Z=\sigma_*Z,
\qquad P_0=(q_0)_*\bar Z.
\tag{2}
$$

The divisor $P_0$ is the intrinsic pushed fixed part on the actual complete image. It is distinct from the divisor $P=h_*Z$ on an arbitrarily chosen smooth target resolution.

**Theorem.** The following assertions hold.

* If $P_0>0$, every smooth target retaining the same generated complete canonical frame has positive pushed fixed part. Changing such a target cannot reach the perfect-pairing hypothesis of [quartic-algebra-repair.md](quartic-algebra-repair.md).
* If $P_0=0$, the actual finite normalization $Y_0$ is Gorenstein canonical and

$$
\boxed{\omega_{Y_0}\simeq q_0^*L_0.}
\tag{3}
$$

  In this case $Y_0$ is the canonical model of $S$. Positive fixed part supported only on the exceptional curves of a smooth target resolution causes no defect in the exact algebra over $T_0$.
* Put $\mathcal A_0=(q_0)_*\mathcal O_{Y_0}$ and $\mathcal N_0=\omega_{T_0}\otimes L_0^{-1}$. If $P_0=0$, there is an actual decomposition of reflexive modules

$$
\boxed{
\mathcal A_0\simeq\mathcal O_{T_0}\oplus\mathcal N_0\oplus\mathcal E_0,
\qquad
\mathcal E_0\simeq\mathcal Hom(\mathcal E_0,\mathcal N_0),
\qquad \operatorname{rank}\mathcal E_0=2,
}
\tag{4}
$$

  where the last isomorphism is induced by a perfect symmetric pairing. Its determinant gives a possibly nontrivial $2$-torsion Weil class

$$
\boxed{
\left[\det\mathcal E_0\right]-[\mathcal N_0]
\in\operatorname{Cl}(T_0)[2].
}
\tag{5}
$$

  Here determinant and tensor powers are taken reflexively. The finite algebra need not be locally free at the singular points of $T_0$.
* The binary form in (4) produces, over the original $k$, a finite cover $\rho:T_1\to T_0$ of degree at most two, étale over the smooth locus of $T_0$. Unless its field already supplies a quadratic intermediate in $F/R$, the actual normalization in $FR_1$, where $R_1=k(T_1)$, has a decomposition into four rank-one reflexive summands. A vanishing test for one specified multiplication coefficient then gives a quadratic intermediate in the **original** extension $F/R$, not merely after base change.

The last coefficient is identified below. Its vanishing is not inferred from the existence of the decomposition. Thus the theorem produces a canonical model and an explicit algebraic reduction for the exceptional-only fixed-part sector. It does not assert that every positive $P$ is exceptional over $T_0$.

## The fixed divisor on the actual image is invariant

The equality (1) gives a nonzero section of

$$
\omega_{Y_0}\otimes q_0^*L_0^{-1}
$$

by the inclusion $\sigma_*\omega_S\subseteq\omega_{Y_0}$. Its divisor at the codimension-one points of $Y_0$ is exactly $\bar Z$. Those points are regular, and their valuations are unchanged by further resolution of the complete canonical map. This proves that (2) is independent of that resolution.

Let $T$ be any smooth target with a generated line bundle $L$, whose complete section frame is the retained canonical frame and whose map to its image is birational. Since that image is the normal $T_0$, there is a birational morphism

$$
\beta:T\longrightarrow T_0,
\qquad L=\beta^*L_0.
\tag{6}
$$

Resolve the source map compatibly and continue to write its fixed part as $Z$. Proper pushforward and the codimension-one calculation give

$$
\boxed{\beta_*(h_*Z)=P_0.}
\tag{7}
$$

Consequently $P_0>0$ remains represented on every compatible generated target. A target resolution can add exceptional fixed-part charge, but cannot erase the strict transforms of the nonzero divisor (2).

Suppose instead that $P_0=0$. Finiteness of $q_0$ and effectivity imply $\bar Z=0$. The displayed section of the rank-one reflexive sheaf $\omega_{Y_0}\otimes q_0^*L_0^{-1}$ is nonvanishing in codimension one. It therefore identifies this sheaf with $\mathcal O_{Y_0}$, proving (3). This is a reflexive extension argument on the normal surface; it does not require the target to be smooth. The principle that reflexive sheaves and their maps are determined outside codimension two is [Stacks Project, Tag 0EBJ](https://stacks.math.columbia.edu/tag/0EBJ).

Since $Y_0$ is a normal surface, it is Cohen–Macaulay. Equation (3) makes it Gorenstein. All components of $Z$ are now $\sigma$-exceptional, and the actual equality

$$
K_S=\sigma^*K_{Y_0}+Z,\qquad Z\ge0
\tag{8}
$$

proves that $Y_0$ has canonical singularities. The divisor $q_0^*L_0$ is ample because $q_0$ is finite. Thus $Y_0$ is the canonical model of $S$, and its geometric genus and irregularity agree with those of $S$.

This conclusion applies even if $h_*Z$ is positive on every smooth resolution of $T_0$. It removes that exceptional-only defect by retaining the actual singular canonical image, rather than claiming its smooth resolution has a perfect vector-bundle pairing.

## Finite duality on the singular target

Assume $P_0=0$. The normal finite source and target are Cohen–Macaulay surfaces. Finite duality and (3) give an isomorphism of $\mathcal A_0$-modules

$$
\Theta_0:\mathcal A_0\xrightarrow{\sim}
\mathcal Hom(\mathcal A_0,\mathcal N_0),
\qquad b(a,c)=\lambda(ac),\qquad \lambda=\Theta_0(1).
\tag{9}
$$

This uses finite duality for coherent modules, not flatness of $q_0$; see [Stacks Project, Tag 0AX2](https://stacks.math.columbia.edu/tag/0AX2). The module $\mathcal A_0$ is reflexive: it is torsion free, and the normal finite source has depth two over a parameter system of the target. The dualizing module $\mathcal N_0$ is rank-one reflexive.

The target is rational with rational singularities. In particular $H^0(T_0,\omega_{T_0})=0$. Multiplication by any nonzero section of $L_0$ injects $H^0(T_0,\mathcal N_0)$ into this space, so

$$
\lambda(1)=0.
$$

The field trace restricts to an $\mathcal O_{T_0}$-linear map $\tau:\mathcal A_0\to\mathcal O_{T_0}$, with $\tau(1)=4$. It is regular because the trace of an integral element is integral and the target is normal. Under (9), the map

$$
\mathcal N_0\longrightarrow\mathcal Hom(\mathcal A_0,\mathcal N_0),
\qquad n\longmapsto[a\longmapsto\tau(a)n/4]
$$

defines $j:\mathcal N_0\to\mathcal A_0$. Evaluation at $1$ gives $\lambda j=\operatorname{id}_{\mathcal N_0}$. The module generated by $1$ and $j(\mathcal N_0)$ is therefore a direct copy of $\mathcal O_{T_0}\oplus\mathcal N_0$.

Set

$$
\mathcal E_0=\ker\lambda\cap\ker\tau.
\tag{10}
$$

For every local $a\in\mathcal A_0$, subtract $j(\lambda(a))$ and then the scalar

$$
\frac14\tau\bigl(a-j(\lambda(a))\bigr).
$$

The remainder belongs to (10). This gives the direct decomposition in (4). Its summands are reflexive. On the smooth locus of $T_0$, the first two summands are a nondegenerate hyperbolic plane for $b$; their orthogonal complement is (10). The induced symmetric form on $\mathcal E_0$ is nondegenerate there and extends as an isomorphism of reflexive modules across the isolated singular points. Taking the determinant on that smooth locus and extending proves (5).

The difference from a smooth rational target is concrete. Its Picard group is torsion free, whereas the Weil class group of the present singular target need not have trivial $2$-torsion. Even when (5) is trivial, an arithmetic nonsquare can still exchange the two isotropic lines over $k$. The following construction treats both possibilities without assuming either away.

## An actual discriminant double cover

Let $U$ be the smooth locus of $T_0$. The scheme of isotropic lines of the nondegenerate binary form on $\mathcal E_0|_U$ is a finite étale cover of $U$ of degree two. It is defined by the actual form (9). Let $T_1$ be the normalization of $T_0$ in one connected component of its function algebra, and write

$$
\rho:T_1\longrightarrow T_0,
\qquad R_1=k(T_1),\qquad [R_1:R]\le2.
\tag{11}
$$

Normalization is finite. Its restriction over $U$ is the chosen étale cover, so (11) is étale in codimension one. If the isotropic-line cover is disconnected, a component has degree one. A constant quadratic extension is permitted: the construction does not first pass to $\bar k$ and then assume descent.

If $R_1\subset F$ and $[R_1:R]=2$, (11) already gives the desired quadratic intermediate. Otherwise $F_1^{\rm comp}=FR_1$ is a field of degree four over $R_1$. Let $\mathcal A_1$ be the finite normal algebra over $T_1$ in this field, and write $\mathcal N_1=\rho^{[*]}\mathcal N_0$, where $[\,*\,]$ denotes reflexive pullback.

Over $\rho^{-1}(U)$, the normalization is the ordinary étale base change of $Y_0$. The binary form has its two tautological distinct isotropic lines there; they span its rank-two module. Extend them reflexively to $\mathcal L_1,\mathcal L_2$ on $T_1$. Since both finite normal algebras and the displayed summands are reflexive, the decomposition extends uniquely:

$$
\boxed{
\mathcal A_1\simeq
\mathcal O_{T_1}\oplus\mathcal L_1\oplus\mathcal L_2\oplus\mathcal N_1,
\qquad
(\mathcal L_1\otimes\mathcal L_2)^{**}\simeq\mathcal N_1.
}
\tag{12}
$$

Thus the exceptional-only fixed-part sector has an actual split reflexive algebra after a target extension of degree at most two. The extension (11) is a target cover, not automatically an intermediate field of the original quartic extension.

For $i=1,2$, retain the actual multiplication coefficient

$$
\gamma_i:\mathcal L_i^{[2]}\longrightarrow\mathcal L_{3-i}
\tag{13}
$$

obtained by multiplying in $\mathcal A_1$ and projecting with (12). The coefficient in $\mathcal N_1$ is zero, because $\mathcal L_i$ is isotropic for $b(a,c)=\lambda(ac)$. Consequently

$$
\boxed{
\gamma_i=0
\quad\Longrightarrow\quad
\mathcal O_{T_1}\oplus\mathcal L_i
\text{ is a quadratic subalgebra of }\mathcal A_1.
}
\tag{14}
$$

For example, the sufficient test

$$
H^0\!\left(T_1,
\mathcal Hom(\mathcal L_i^{[2]},\mathcal L_{3-i})\right)=0
\tag{15}
$$

forces (14). Multiplication and its projections extend from codimension one as maps of reflexive modules; no generation at a singular point is assumed.

The subalgebra in (14) is normal. It is a direct summand of $\mathcal A_1$, and its intersection description inside the latter is

$$
(\mathcal O_{T_1}\oplus\mathcal L_i)
=\mathcal A_1\cap\operatorname{Frac}(\mathcal O_{T_1}\oplus\mathcal L_i).
$$

Any element of this quadratic field integral over the target is integral over $\mathcal A_1$ and hence belongs to $\mathcal A_1$; the displayed intersection places it in the subalgebra. Thus (14) supplies an actual normal quotient, not only a rank-two generic vector subspace.

## Descent from the quadratic target extension

The following elementary field lemma is useful here.

**Lemma.** Let $F/R$ be separable of degree four and let $R_1/R$ have degree at most two. If $FR_1/R_1$ has degree four and has a quadratic intermediate, then $F/R$ has a quadratic intermediate.

**Proof.** Let $M/R$ be the normal closure, with its transitive action $G$ on the four embeddings of $F$. After the quadratic base extension, the acting group is

$$
G_1=\operatorname{Gal}(M/(M\cap R_1)),
\qquad [G:G_1]\le2,
$$

and $G_1$ is normal in $G$. A quadratic intermediate after base change is a $G_1$-invariant partition of the four embeddings into two pairs. There are exactly three such partitions. The $G$-orbit of a partition fixed by $G_1$ has size at most two. If the orbit has size one, it is already a $G$-invariant partition. If it has size two, the remaining third partition is fixed by $G$. In either case the original transitive action has a two-pair block system, which gives a quadratic intermediate in $F/R$. $\square$

Combining the lemma with (11)–(14) proves the actual-field consequence

$$
\boxed{
P_0=0\ \text{and}\ \gamma_i=0\ \text{for some }i
\quad\Longrightarrow\quad
R\subset K\subset F,
\qquad [K:R]=[F:K]=2.
}
\tag{16}
$$

In the retained Calabi–Yau jet sector, the involution of $F/K$ fixes $R$ and hence all ratios in the original full adjoint space. The packing consequence already established in [quartic-algebra-repair.md](quartic-algebra-repair.md#the-repaired-source-sector) then gives $H^3<256^4$. No rational-connectedness claim about $K$ is needed for this involution argument.

The missing input in (16) is explicit. Splitting the reflexive module does not say that its isotropic line is a subalgebra: the actual coefficient (13) can still be present. The Hirzebruch vanishing calculation in the earlier note is one successful instance of (15), not a proof of that vanishing on every singular image or its discriminant cover.

## No finite order repairs a positive retained pairing

Return to a smooth target $T$, with actual algebra $\mathcal A=q_*\mathcal O_Y$, $\mathcal N=\omega_T\otimes L^{-1}$ and retained functional $\lambda:\mathcal A\to\mathcal N$. Its generically perfect pairing has determinant divisor $P=h_*Z$, as in [the exact defect formula](quartic-algebra-repair.md#the-actual-defect-of-finite-duality).

Suppose $P>0$. There is no finite unital $\mathcal O_T$-order $\mathcal C\subset F$ with fraction field $F$ on which the retained pairing becomes perfect. Indeed normality makes $\mathcal A$ the integral closure, so $\mathcal C\subseteq\mathcal A$. For the dual lattice

$$
\mathcal C^\#=\{x\in F:\lambda(x\mathcal C)\subseteq\mathcal N\},
$$

regularity of the actual pairing gives

$$
\mathcal A\subseteq\mathcal C^\#.
$$

Perfectness would say $\mathcal C^\#=\mathcal C$, hence $\mathcal C=\mathcal A$, contradicting $P>0$. This works at the generic point of a component of $P$, so changing a module at isolated points cannot avoid it. In particular it also excludes finite nonnormal orders and multiplicative elementary transforms of the lattice. The larger dual lattice $\mathcal A^\#$ cannot itself be a finite algebra along $P$.

Nor can a new extendable source factor repair the pairing while keeping $L$. In the setting (1), or its smooth-target version,

$$
\boxed{H^0(S,\mathcal O_S(Z))=k.}
\tag{17}
$$

To see this, multiplication by the fixed section identifies $W=H^0(S,h^*L)$ with the entire canonical section space. If $u\in F$ satisfies $\operatorname{div}(u)+Z\ge0$, then $uW\subseteq W$ under a compatible rational trivialization. The characteristic polynomial of this finite-dimensional endomorphism makes $u$ algebraic over $k$. Geometric integrality of $S$ gives $u\in k$. This assertion concerns sections extending to $S$; normality of an arbitrary finite Stein source does not identify all of its dualizing sections with such sections.

## Scalar division retains every sheet and source valuation

At a target prime $B$, let $e_i,f_i$ be the ramification and residue degrees of its extension DVRs, and let $z_i$ be the orders of the retained fixed canonical section. Then

$$
P_B=\sum_i f_i z_i,
\qquad \sum_i e_if_i=4.
$$

Division by a local target equation to order $d$ is regular in the finite dualizing module exactly when

$$
z_i\ge de_i\quad\text{for every }i.
\tag{18}
$$

The maximum divisorial common-factor order is therefore

$$
\min_i\left\lfloor\frac{z_i}{e_i}\right\rfloor
\le\left\lfloor\frac{P_B}{4}\right\rfloor.
$$

A large determinant order alone does not give the simultaneous inequalities (18). These inequalities also check only divisors on the finite normalization. An actual source operation must check the exceptional curves over points as well, namely the full inequality

$$
h^*D\le Z
\tag{19}
$$

for the proposed effective target divisor $D$. Its genuine change is

$$
L_D=L+D,\qquad Z_D=Z-h^*D,\qquad P_D=P-4D.
$$

Completeness imposes an additional exact constraint:

$$
\boxed{
h^*D\le Z
\quad\Longrightarrow\quad
H^0(T,L+D)=s_DH^0(T,L),
\qquad |L+D|=D+|L|.
}
\tag{20}
$$

The section with divisor $Z_D$ injects $H^0(T,L+D)$ into the $p$-dimensional canonical space. Multiplication by $s_D$ already injects the $p$-dimensional $H^0(T,L)$ into it, proving equality. Since $L$ is generated, (20) identifies the full fixed part of the new complete target system. Every nonzero absorbed divisor therefore destroys global generation. Scalar absorption alone cannot land in the earlier generated perfect-pairing theorem.

On a Hirzebruch surface, write $L=aC_0+mf$ with $a\ge1$ and $m\ge ae$. An effective absorbed divisor has class $uC_0+vf$ with $u,v\ge0$. If $v\ge1$, adding $f$ already increases $h^0(L)$ by $a+1$, contradicting (20). If $e=0$, every nonzero effective addition increases $h^0$. If $e>0$, the only possible absorbed divisors are multiples of $C_0$, and the first addition preserves the section count exactly when

$$
0\le L\cdot C_0=m-ae\le e-1.
\tag{21}
$$

These are necessary conditions, not sufficient source-valuation checks for (19).

## A positive-degree contraction changes the complete frame

Suppose a smooth target contraction $\beta:T\to T'$ contracts a $(-1)$-curve $E$. Put $d=L\cdot E$ and $L'=\beta_*L$, so

$$
L=\beta^*L'-dE.
$$

For $d>0$, retaining an effective canonical fixed part after replacing $L$ by $\beta^*L'$ would require $Z\ge d h^*E$. Equation (20) would then force $|\beta^*L'|=dE+|L|$, contradicting generation if $L'$ were generated.

The accepted image theorem gives the sharper count $H^1(T,L)=0$ in the present setting. For $j=1,\ldots,d$, restriction to $E$ gives

$$
0\longrightarrow\mathcal O_T(L+(j-1)E)
\longrightarrow\mathcal O_T(L+jE)
\longrightarrow\mathcal O_E(d-j)\longrightarrow0.
$$

Inductively $H^1(T,L+jE)=0$, and each step adds $d-j+1$ sections. Hence

$$
\boxed{
h^0(T',L')=h^0(T,L)+\frac{d(d+1)}2
\qquad(d>0).
}
\tag{22}
$$

In particular the full source inequality needed for this contraction cannot hold here, even without requiring $L'$ to be generated: it would inject more than $p$ sections into $H^0(S,K_S)$.

Every compatible generated smooth target in (6) is a resolution of the same $T_0$ and factors through its minimal resolution. Over $\bar k$, such a target can be a Hirzebruch surface or $\mathbf P^2$ only if the minimal resolution of $T_0$ is already one of those surfaces. A Hirzebruch surface has only its negative section available for a nontrivial birational contraction; $\mathbb F_1$ contracts that section to a smooth point. Thus the smooth compatible-target requirement is a restriction on the actual image, not something supplied by running an arbitrary rational-surface MMP.

## Remaining construction

The intrinsic divisor (2) now separates two different tasks. If it is zero, the theorem produces the actual canonical finite source over the singular complete image, its reflexive Frobenius algebra, and its discriminant cover of degree at most two. The remaining algebraic test is the concrete coefficient (13); whenever it vanishes, the resulting quadratic intermediate descends to the original field and the retained jet sector is bounded.

If $P_0>0$, the same complete canonical frame represents it on every compatible generated target. Finite-order changes cannot perfect the retained pairing, and a scalar absorption either fails a source valuation or introduces a fixed divisor into the target system. The exact positive-degree contraction count (22) also prevents treating target minimalization as a free operation.

The current estimates do not force $P_0=0$ or $\gamma_i=0$, and no new source subsystem with either property is constructed here. Further work must supply actual information about that divisor or coefficient, or change the retained source section system with control of its field and volume. Generic-surface canonicality in (3) does not assert canonicality of a global threefold normalization or a source-volume transfer. The unrestricted Hodge bound remains unresolved.
