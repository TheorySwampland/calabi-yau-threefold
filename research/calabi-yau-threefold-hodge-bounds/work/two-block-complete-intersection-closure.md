# Forward closure of the reached two-block complete intersection

Research date: 2026-10-14. This is a new all-branch deduction for the particular $(3,56)$ class reached in [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md). The complete argument is pending independent review. The statement includes arbitrary projective flops, smooth projective deformation within the reached classes, and small contractions of arbitrary relative Picard rank.

## Result

Let $P=\operatorname{Bl}_p\mathbf P^3$, write $H$ for the hyperplane pullback, $E$ for the exceptional divisor, and $L=H-E$. Let $V$ be a hyperplane class on a second $\mathbf P^2$. Start with the smooth deformation class of a general complete intersection

\[
Y\subset P\times\mathbf P^2,
\qquad [Y]=(H+L+V)(H+L+2V).
\tag{1}
\]

Its Hodge pair is $(3,56)$. The entire forward closure under the allowed operations has precisely the following Hodge pairs:

\[
\boxed{(3,56),\ (2,62),\ (2,83),\ (2,132),\ (2,272),\ (1,149).}
\tag{2}
\]

There are at most seven smooth deformation classes: at most two classes with pair $(3,56)$ and one specified class for each of the other pairs. This upper bound does not assert that the two $(3,56)$ phases are distinct deformation classes. There are at most two nontrivial small transitions on any path from (1), and

\[
h^{1,1}+h^{2,1}\leq274.
\tag{3}
\]

All four Picard-rank-two families in (2) occur as first small successors after suitable flops. The $(2,62)$ family has the double octic $(1,149)$ as its only small successor. The other three rank-two classes and the double-octic class have no projective flop or nontrivial projective small transition.

## Divisor and curve on the original model

Lefschetz gives $\operatorname{Pic}(Y)=\mathbf ZH\oplus\mathbf ZL\oplus\mathbf ZV$. All three generators are nef, being restrictions of nef divisors on the ambient product. Three actual exceptional curve types determine the reverse inclusion:

| Curve | $H$ | $L$ | $V$ | Contraction |
| --- | --- | --- | --- | --- |
| $C_{28}$ | $1$ | $0$ | $0$ | Incidence map to a nodal bicubic |
| $C_7$ | $0$ | $1$ | $0$ | Blowdown to the nodal complete intersection in $\mathbf P^3\times\mathbf P^2$ |
| $C_{77}$ | $0$ | $0$ | $1$ | Projection to the double-cover Stein target over $P$ |

The first two types and their disjoint nodal contractions are constructed in [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) and [ci-double-octic-transition.md](ci-double-octic-transition.md). The third type is constructed below; its exceptional locus also contains conics of twice the displayed numerical class. Testing a nef divisor against the three rows yields

\[
\operatorname{Nef}(Y)=\langle H,L,V\rangle_{\mathbf R_{\geq0}}.
\tag{4}
\]

All three facets are small. Their smoothing classes are

| Supporting facet | Node count | Relative rank | Smoothing class |
| --- | --- | --- | --- |
| $\langle L,V\rangle$ | $28$ | $1$ | Bicubic in $\mathbf P^2\times\mathbf P^2$, $(2,83)$ |
| $\langle H,V\rangle$ | $7$ | $1$ | Complete intersection of bidegrees $(2,1),(2,2)$ in $\mathbf P^3\times\mathbf P^2$, $(2,62)$ |
| $\langle H,L\rangle$ | $77$ | $1$ | Double cover of $P$ branched in $|-2K_P|$, $(2,132)$ |

No smaller nonzero face is small. The rays $L$ and $V$ have cube zero and give genus-one fibrations. The ray $H$ contracts the divisor $S=E\cap Y$, since $H|_S=0$. Thus arbitrary nonprimitive small faces have been excluded by examining the complete cone, rather than by replacing a higher-rank contraction with a chain of smoothable primitive ones.

## The 77-node double-cover contraction

Put $A=H+L=2H-E$ on $P$, so $-K_P=2A$ and $A^3=7$. Projection of (1) to $P$ is given by equations

\[
a(v)\cdot u=0,\qquad u^{\mathsf T}Q(v)u=0,
\]

where all entries of $a$ and $Q$ are sections of $A$. Its Stein target is the double cover

\[
W_P:\quad z^2=-a^{\mathsf T}\operatorname{adj}(Q)a,
\tag{5}
\]

branched in $|4A|=|-2K_P|$. The function-field and normality argument is the same explicit one used for the double octic in [ci-double-octic-transition.md](ci-double-octic-transition.md): the displayed degree-two cover is normal with only the nodes enumerated below, and hence is the normalization of $P$ in the projection's function field.

There are $A^3=7$ transverse zeros of $a$. The corresponding fibers are smooth conics; the quadratic part of the branch equation is nondegenerate at each point, so they give seven nodes. Away from these points, restrict $Q$ to the rank-two kernel of $a$. The resulting binary quadratic vanishes identically at the line fibers.

To count them, blow up the seven zeros of $a$, with exceptional divisors $F_i$, and put $M=A-\sum F_i$. The kernel bundle $K$ of $\mathcal O^{\oplus3}\to\mathcal O(M)$ satisfies $c_1(K^*)=M$ and $c_2(K^*)=M^2$. The relevant section is in $\operatorname{Sym}^2K^*\otimes\mathcal O(A)$. Its top Chern class is

\[
4M^3+6AM^2+3A^2M+A^3.
\tag{6}
\]

Here $M^3=0$ and $AM^2=A^2M=A^3=7$, so (6) has degree 70. The matrix-section parameter space generates this bundle at every point. Generality gives transverse zeros and avoids the exceptional divisors, since a nonsingular conic contains no line. Each zero has the local determinant equation of an ordinary double point. Thus $Y\to W_P$ is a projective small resolution of 70 lines and seven conics. All have $H=L=0$ and positive $V$-degree, establishing the third row of the curve table.

Varying the branch section in $|4A|$ gives a projective flat smoothing to a smooth double cover $T\to P$. The conifold formula gives $h^{1,1}(T)=2$ and $h^{2,1}(T)=56+77-1=132$. A direct check is

\[
e(T)=2e(P)-e(R)=12-\bigl(2c_1(P)c_2(P)+4c_1(P)^3\bigr)
=12-(48+224)=-260.
\tag{7}
\]

## Flop of the original three facets

Each facet's projective flop has a controlled geometric destination.

For $\langle L,V\rangle$, use the other incidence resolution of the same determinantal bicubic. It lies in $\mathbf P_B(\mathcal O(1)\oplus\mathcal O(2))\times A$ instead of $\mathbf P_A(\mathcal O(1)\oplus\mathcal O(2))\times B$. Transposing the general tensor and interchanging the two planes identifies its family with (1). This is a statement about an actual equation family, not a Hodge-number comparison.

For $\langle H,L\rangle$, the double-cover involution of (5) induces a birational involution of $Y$. It exchanges the two local small resolutions at each node, so the flop is abstractly isomorphic to $Y$. The divisor action is

\[
H\longmapsto H,\qquad L\longmapsto L,
\qquad V\longmapsto3(H+L)-V.
\tag{8}
\]

Indeed, on the dense open set where the two projected points are distinct, the norm of the divisor $u_0=0$ is the resultant of a linear and a quadratic equation on that coordinate line. Its class is $3A$, giving $V+\iota^*V=3A$. The class in (8) has negative degree on all exceptional curves, which characterizes the opposite relative ample chamber. This also proves the self-flop directly, without requiring an ambient CICY theorem for the blowup base.

Only the facet $\langle H,V\rangle$ leads to a new phase which must be studied separately. Write $Y^+$ for the flop of its seven curves.

## Exact cone after the seven flops

The divisor $S=E\cap Y$ is the blowup of the second $\mathbf P^2$ at seven points: its exceptional curves are precisely the seven curves just flopped. Its strict transform $E^+\subset Y^+$ is therefore a regular section isomorphic to $\mathbf P^2$. By adjunction,

\[
E^+|_{E^+}=K_{E^+}=-3V|_{E^+}.
\tag{9}
\]

Use the same letters $H,E,V$ for the transported divisor classes, and set

\[
D=E+3V.
\tag{10}
\]

The classes $H,V$ remain nef because they descend through the common contraction. The class $D$ is nef as well: it restricts to zero on $E$, while for any irreducible curve $C\not\subset E$, both $E\cdot C$ and $V\cdot C$ are nonnegative. This uses the effectivity of the Cartier divisor $E$.

Again three actual curve types prove the reverse inclusion:

| Curve on $Y^+$ | $H$ | $V$ | $D$ |
| --- | --- | --- | --- |
| A flopped seven-node curve | $0$ | $0$ | $1$ |
| A line in the section $E\simeq\mathbf P^2$ | $0$ | $1$ | $0$ |
| Residual component of a 28-node fiber | $3$ | $0$ | $0$ |

For the last row, the projection to the second plane has generic fiber degree $(H,E,V)=(4,1,0)$. At one of the 28 bicubic-incidence nodes, one component is the ruling line of $P\to\mathbf P^2$ and has degree $(1,1,0)$. The residual effective component has degree $(3,0,0)$. Generically it is a twisted cubic and is disjoint from $E$; these fibers avoid the seven flopped fibers. Equivalently, any irreducible component of the residual effective curve with positive $H$-degree supplies the needed third axis. Therefore

\[
\boxed{\operatorname{Nef}(Y^+)=\langle H,V,D\rangle_{\mathbf R_{\geq0}}.}
\tag{11}
\]

The facet $\langle H,D\rangle$ contracts the divisor $E$. The facet $\langle H,V\rangle$ is the seven-node small contraction whose flop returns to (1). The remaining facet $\langle V,D\rangle$ is small and gives the relative Weierstrass model, as explained next. The rays $H,D$ already contract $E$, and $V$ has cube zero. Thus there is no additional higher-rank small face in this phase either.

## Weierstrass contraction and self-flop

The fibration $Y^+\to\mathbf P^2$ has the regular zero section $E$. It has no reducible fiber in codimension one. This can be seen directly in the two-quadric presentation: a reducible intersection of two quadrics through a fixed point lies in codimension at least two in the space of pairs. For example, allowing a line component imposes six linear conditions on the two quadrics and adds four parameters for the line; for a line through the fixed point the corresponding numbers are four and two. The conic-component calculation gives the same codimension bound. General coefficient sections are transverse to these loci, so a two-dimensional base meets them only at finitely many points. The seven flops modify only seven fibers.

Consequently the relative Weierstrass morphism contracts only finitely many fiber components and is projective and small. Its nef supporting face is exactly $\langle V,D\rangle$. For example $D+V=E+4V$ is nef and big: $D^3=9$, and an appropriate multiple supplies the relative section model together with an ample divisor from the base. The standard construction of this morphism is recalled in [Cattaneo, *Crepant resolutions of Weierstrass threefolds and non-Kodaira fibres*, Proposition 2.4](https://arxiv.org/pdf/1307.7997).

Its target has a Weierstrass equation over $\mathbf P^2$ with coefficients in $\mathcal O(12)$ and $\mathcal O(18)$. Varying those coefficients in their full spaces gives the general smooth Weierstrass class with Hodge pair $(2,272)$. This is an actual smoothing of the small terminal target, and the uniqueness of its smooth deformation class is the terminal-Calabi–Yau smoothing input already used in [small-smoothing-class.md](small-smoothing-class.md). No enumeration of physical matter multiplicities is needed for this conclusion.

The flop of this Weierstrass contraction is a self-flop. Fiberwise inversion with origin $E$ induces a birational involution $j$ of $Y^+$ and an automorphism of its Weierstrass model. It fixes $E,V$. A degree-four line bundle on a genus-one curve with chosen origin transforms under inversion to its inverse tensored with eight times the origin. Hence

\[
j^*H\equiv8E-H\pmod{\mathbf QV}.
\tag{12}
\]

There are no additional vertical divisor classes, since there are no reducible codimension-one fibers. Thus (12) has strictly negative degree on every exceptional curve of the Weierstrass contraction. The map is an isomorphism away from this exceptional locus and switches its relative ample sign, so it is the projective flop followed by an isomorphism back to $Y^+$.

One may determine the vertical term explicitly. Relative flops over the plane preserve intersections containing $V$. Using $VE^2=-3$, $VHE=0$, $V^2E=1$, $V^2H=4$, and $VH^2=6$ gives

\[
j^*H=8E-H+24V=8D-H.
\tag{13}
\]

The two adjacent chambers are therefore $\langle H,V,D\rangle$ and $\langle8D-H,V,D\rangle$.

The exact family also appears in [Oehlmann–Schimannek, *GV-Spectroscopy for F-theory on genus-one fibrations*, §5.3](https://arxiv.org/pdf/1912.09493). The cone proof above uses actual divisor and curve classes; it does not assume that their enumeration of fiber invariants proves completeness of an absolute movable cone.

## Exhaustion of every flop model

The two phase families are closed under each possible flop:

| Source family | Flopped small face | Resulting family |
| --- | --- | --- |
| $Y$ | 28-node incidence | $Y$ with transposed tensor |
| $Y$ | 77-node double cover | $Y$ by the covering involution |
| $Y$ | Seven-node blowdown | $Y^+$ |
| $Y^+$ | Seven-node face | $Y$ |
| $Y^+$ | Relative Weierstrass face | $Y^+$ by inversion |

The complete nef cones (4) and (11) show that no small face has been omitted. Every projective terminal $\mathbf Q$-factorial minimal model birational to a smooth Calabi–Yau threefold is connected to it by projective flops; see [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013). Induction along such a sequence therefore leaves at most these two deformation families. This argument permits infinitely many marked chambers: it classifies the possible phase families and successor deformation labels, not markings of $H^2$.

At their small faces the four smoothing classes are exactly those listed in the first result. A projective small contraction supported in the relative interior of a fixed nef face has the same target up to isomorphism, and the terminal target has a unique smooth projective smoothing class. Thus varying a supporting polarization does not introduce additional labels.

## Deformation-class transport and final branch

The two equation families are locally complete in their full Kuranishi spaces by [del-pezzo-complete-intersection-deformation.md](del-pezzo-complete-intersection-deformation.md). The seven-curve flop extends over full Kuranishi families, so the same genericity conclusion applies to $Y^+$. The established [birational-deformation transport](birational-deformation-transport.md) and [whole-class small-successor transport](small-deformation-closure.md) therefore promote the generic cone calculation to every member of each reached smooth projective deformation class, including special members. This uses the transport theorem for successor labels; it does not assert that marked nef cones are identical on special fibers.

The four successor families then behave as follows:

* The bicubic $(2,83)$ has the two projection rays and no small face, as already established in [schoen-forward-small-closure.md](schoen-forward-small-closure.md).
* The complete intersection $(2,62)$ has only its double-octic successor $(1,149)$, even after arbitrary flops, by [ci-double-octic-flop-closure.md](ci-double-octic-flop-closure.md).
* The double-cover class $(2,132)$ has no small face or projective flop; the full deformation-class statement is established in [double-cover-blowup-terminal.md](double-cover-blowup-terminal.md).
* The Weierstrass class $(2,272)$ has no small face or projective flop, by [weierstrass-plane-terminal.md](weierstrass-plane-terminal.md).
* The double-octic endpoint $(1,149)$ has Picard rank one throughout its class, so it has no projective flop or nontrivial projective small transition.

These facts prove (2)–(3) and the stated upper bound of seven deformation classes. They close all forward branches from the particular reached family (1). They do not classify all other multiblock Schoen successors or the entire enlarged Schoen closure.
