# Mixed tangent–split Schoen branch

Research date: 2026-10-14. The new deductions in this note are pending independent review. This treats the mixed rank-two bundles $E_A=\mathcal O_{\mathbf P^2}(1)\oplus\mathcal O_{\mathbf P^2}(2)$ and $E_B=T_{\mathbf P^2}$. The source phases are kept as separate deformation-class labels: a flop and equality of Hodge numbers do not identify their smooth deformation classes.

## Result and scope

Let $P=\operatorname{Bl}_p\mathbf P^3=\mathbf P_A(E_A)$, let $H$ be the pullback of a hyperplane on $\mathbf P^3$, let $L$ be the pullback from $A=\mathbf P^2$, and put $\xi=H+L=2H-E$. Let $B$ also denote the hyperplane class on a second plane. A general section of

\[
\mathcal O_P(\xi)\boxtimes T_{\mathbf P^2}
\tag{1}
\]

on $P\times\mathbf P^2$ has smooth Calabi–Yau zero scheme $S$ with Hodge pair $(3,51)$. It is reached from Schoen by 21 projective flops, followed by a 48-node contraction of exceptional rank 16 and smoothing: the two diagonal blocks have sizes $7\times6$ and $2\times3$.

The general fixed $S$ has at most five abstract projective terminal minimal models: two split-host eigenline/eigencovector models $S_b,S_c$, one standard complete-intersection model $C$, and two section models $R_b,R_c$. The two $S$ models lie in one connected smooth family; the two $R$ models also lie in one connected smooth family. No deformation equivalence between $S$, $C$, and $R$ is asserted.

The standard complete intersection is

\[
C=\left[\begin{array}{c|ccc}
\mathbf P^2_A&0&1&2\\
\mathbf P^2_B&1&1&1\\
\mathbf P^2_C&1&1&1
\end{array}\right]^{3,51}.
\tag{2}
\]

The direct small-successor Hodge pairs of these models are

\[
(2,83),\quad(2,116),\quad(2,92),\quad(2,56),\quad(2,272).
\tag{3}
\]

The $(2,56)$ family has one further small-successor class, the smooth weighted sextic of Hodge pair $(1,103)$. The other four classes in (3) have no further forward small successor, even after smooth projective deformation and flops.

Consequently the exact Hodge-pair closure of this reached branch is

\[
\boxed{\{(3,51),(2,83),(2,116),(2,92),(2,56),(2,272),(1,103)\}.}
\tag{4}
\]

The deformation-class closure is the set of the three source-phase labels $\mathcal D(S),\mathcal D(C),\mathcal D(R)$ and the six distinct successor labels just listed. There may be coincidences among the three source-phase labels. Thus there are between seven and nine deformation classes; the upper bound is nine. The arguments below provide geometry and local completeness rather than merging labels on numerical grounds.

## Reachability and opposite incidence

Choose two base points of the cubic pencil on $A$ and three noncollinear base points of the pencil on $B$. The first is the regular zero scheme of a section of $\mathcal O(1)\oplus\mathcal O(2)$; the second is the regular zero scheme of a projective vector field with three distinct eigenlines. Both bundles have determinant $\mathcal O(3)$, are globally generated, and fit the exact distinguished-section sequence $0\to\mathcal O\to E\to I_Z(3)\to0$. The two pencil cubics lift because $H^1(\mathcal O)=0$.

The actual determinant degeneration and ruling calculation of [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) therefore apply to these mixed bundles. The diagonal blocks have $42+6=48$ nodes and exceptional rank $(7+6-1)+(2+3-1)=16$. The two cross blocks have sizes $7\cdot3=21$ and $2\cdot6=12$. With the left-incidence convention on $\mathbf P_A(E_A)$, the first is flopped and the second retains its original ruling. The resulting general incidence is (1). Varying the free tensor coefficient reaches the full section space of (1).

The other incidence uses $\mathbf P_B(T_B)$, the flag variety $F_B\subset\mathbf P^2_B\times\mathbf P^2_C$. Its tautological class is $B+C$. The split bundle on $A$ makes its zero scheme the two divisors $A+B+C$ and $2A+B+C$ on $A\times F_B$. This is exactly (2), including its flag equation of degree $(0,1,1)$. The two incidences are the opposite small resolutions of the same determinantal bicubic, with 33 nodes. This identifies $C$ as an actual flop model of $S$, not as a deformation of $S$.

## Three walls on the split host

The nef cone of $S$ is

\[
\operatorname{Nef}(S)=\langle H,L,B\rangle_{\geq0}.
\tag{5}
\]

The three reverse inequalities are supplied by the exceptional curves of the following contractions, whose degree vectors are the three coordinate vectors in this basis.

| Supporting facet | Target and exceptional curve | Smoothing |
| --- | --- | --- |
| $\langle L,B\rangle$ | Determinantal bicubic; 33 lines in the $\mathbf P^1$ fibers of $P\to A$ | Bicubic $(2,83)$ |
| $\langle H,L\rangle$ | Spectral cubic over $P$; 42 eigenlines in the $B$ factor | Cubic in $\mathbf P_A(\mathcal O\oplus\mathcal O(1)\oplus\mathcal O(2))$, $(2,92)$ |
| $\langle H,B\rangle$ | Blowdown of the first factor; six nodes | $Z(\mathcal O_{\mathbf P^3}(2)\boxtimes T_{\mathbf P^2})$, $(2,56)$ |

For the determinant facet, the rank-zero count is

\[
c_2(E_A)c_1(E_B)^2+c_1(E_A)^2c_2(E_B)-2c_2(E_A)c_2(E_B)
=18+27-12=33.
\tag{6}
\]

General tensor sections are transverse to the rank strata, so these are ordinary double points with their standard small incidence resolutions.

For the spectral facet, a section of (1) is a traceless $3\times3$ matrix $M$ with entries in $H^0(P,\mathcal O_P(\xi))$. Its Stein target is $\det(zI-M)=0$ in $\operatorname{Tot}(\mathcal O_P(\xi))$. The nonregular-matrix calculation in [flag-tangent-schoen-closure.md](flag-tangent-schoen-closure.md) applies to this globally generated line bundle: the projected rank-one Segre locus has degree six and codimension three in $\mathbf P(\mathfrak{sl}_3)$. Generality gives transversality and excludes the codimension-four nilpotent stratum. Since $\xi^3=7$, there are $6\cdot7=42$ nodes, each resolved by its eigenline. The transposed matrix gives the opposite resolution.

The compactification $\mathbf P_A(\mathcal O\oplus E_A)$ has anticanonical class $3\eta$, where $\eta$ is tautological. The spectral cubic is an anticanonical divisor disjoint from its quotient $\mathcal O$ section. Varying all cubic coefficients gives the indicated smooth family. Its Hodge pair follows from the 42-node, rank-one transition.

For the third facet, write the two local equations after blowing down $P\to\mathbf P^3$ near $p$ as

\[
F_i(x,b)=\sum_{j=1}^3a_{ij}(b)x_j+O(x^2),\qquad i=1,2.
\tag{7}
\]

The first derivatives form a general bundle map $\mathcal O_B^{\oplus3}\to T_B$. Its rank-one locus is transverse of length $c_1(T_B)^2-c_2(T_B)=9-3=6$, and there is no rank-zero locus. At rank two, the image is smooth along $\{p\}\times B$. At rank one, elimination of one normal variable leaves quadratic part $t_1x+t_2y+q(x,y)$, which is nondegenerate. Thus there are exactly six nodes. The exceptional divisor meets $S$ in the kernel incidence, which is $\operatorname{Bl}_6 B\to B$; only its six exceptional curves are contracted. Varying the full quadratic coefficients removes the condition of vanishing at $p$ and gives the smooth rank-two zero locus in the table.

All three contractions are projective and small of relative Picard rank one. Interior classes of (5) are ample. The edge classes $L$ and $B$ are fiber-type. The remaining edge $H$ is big but contracts the whole surface $S\cap(E\times B)$ to a point; it is not a small contraction. Hence no additional higher-rank small face is omitted.

## Complete-intersection phase

The nef cone of $C$ is the orthant generated by its three plane classes $A,B,C$. Forgetting either of the last two factors is the Type 1 incidence contraction associated to a row $[1,1,1]$. Its opposite incidence is one of the split-host models $S_b,S_c$. The two models are obtained from a matrix and its transpose and belong to the same connected section family (1).

Forgetting the first factor is a Type 2 contraction, associated to the row $[0,1,2]$. On the flag threefold $F=F_{B,C}$, put $\xi=B+C$, so $-K_F=2\xi$ and $\xi^3=6$. The remaining equations consist of one linear and one quadratic equation in $A$, both with coefficients in $\mathcal O_F(\xi)$. The Stein target is a double cover of $F$ with branch divisor in $|4\xi|$.

There are six conic exceptional fibers where the three coefficients of the linear equation vanish. Blow up these six points on $F$, write $l$ for the pullback of $\xi$, and put $c=l-\sum E_i$. The normalized linear equation has kernel bundle $K$ with $c_1(K)=-c$ and $c_2(K)=c^2$. The residual condition that the quadratic vanish on its kernel line has top Chern class

\[
c_3(\operatorname{Sym}^2K^*\otimes\mathcal O(l))
=l^3+3l^2c+6lc^2+4c^3.
\tag{8}
\]

Here $l^3=l^2c=lc^2=6$ and $c^3=0$, giving 60 further exceptional lines. General coefficients make the relevant rank and vanishing loci transverse. The exceptional lines have class $\eta$ and the conics have class $2\eta$; their images are 66 ordinary double points, and the exceptional rank is one. These are also the Type 2 local models of [Brodie–Constantin–Lukas–Ruehle, Theorem 5.6 and Corollary 5.5](https://arxiv.org/pdf/2112.12106). Smoothing the branch equation gives the double-cover family

\[
Q_F\longrightarrow F,\qquad \operatorname{Branch}(Q_F/F)\in|4\xi|,
\qquad (h^{1,1},h^{2,1})=(2,116).
\tag{9}
\]

The deck involution lifts to the actual self-flop of $C$. In the marked Picard group its action is $A\mapsto-A+3(B+C)$, with $B,C$ fixed; see the same source, equation (5.18). This is an isomorphism between the flopped variety and the original abstract variety, so it closes this wall without a deformation-class identification assumption.

Each of the three facets has exceptional curves dual to the omitted plane class, proving the claimed nef orthant. Each edge is pulled back from a plane and has cube zero. Thus the three listed facets are all the small faces of $C$.

## Section phase

Flop the six curves in the third row of the table to obtain $R$. The surface $\operatorname{Bl}_6B\subset S$ becomes a regular section $S_0\cong\mathbf P^2$ of the genus-one fibration $R\to B$. Retain the names $H,L,B$ for the marked classes. Then

\[
S_0=H-L,\qquad S_0|_{S_0}=-3B,\qquad H|_{S_0}=0,
\qquad \zeta=S_0+3B.
\tag{10}
\]

The classes $H$ and $B$ are nef because they descend to the six-node contraction and the base respectively. The class $\zeta$ is nef: its restriction to $S_0$ is zero, while on a curve outside $S_0$ both the effective divisor $S_0$ and the nef class $B$ have nonnegative degree.

For general coefficients the genus-one fibration has no reducible fiber in codimension one. Indeed, at a fixed $b\in B$, evaluation gives arbitrary ordered pairs of quadrics in $\mathbf P^3$ vanishing at $p$, a vector space of dimension 18. A reducible quartic complete-intersection curve contains a line or a conic. The dimensions of the incidences for a line through $p$, a line away from $p$, a conic through $p$, and a conic away from $p$ are respectively

\[
2+2\cdot7=16,\quad 4+2\cdot6=16,\quad
6+2\cdot5=16,\quad 8+2\cdot4=16.
\tag{11}
\]

The reducible locus therefore has codimension at least two. General global coefficients meet it over at most finitely many base points; loci with a surface component have still higher codimension. The six-curve flop changes only finitely many fibers.

The relative Weierstrass morphism is supplied by $|3S_0|$, with an ample base twist to make an absolute linear system. Its existence and its description as contracting precisely fiber components disjoint from the section are [Cattaneo, Proposition 2.4 and Remark 2.5](https://arxiv.org/pdf/1307.7997); the same construction is used in [del-pezzo-section-flop.md](del-pezzo-section-flop.md). By (11), it contracts curves only. Its target is a normal Gorenstein terminal Weierstrass threefold, and varying the full coefficients

\[
y^2z=x^3+f_{12}xz^2+g_{18}z^3
\tag{12}
\]

smooths it to the plane Weierstrass deformation class of Hodge pair $(2,272)$. This contraction is nontrivial: otherwise $R$ would itself be a smooth member of the connected full coefficient family (12), whose Picard number is two, whereas $\rho(R)=3$.

All its contracted curves have $B=\zeta=0$, hence form one numerical ray. Their $H$-degree is positive: a curve with $H=B=0$ would be one of the six curves of the reverse flop, and those have $\zeta$-degree one. Together with a line in $S_0$ and a reverse-flop curve, these provide the three dual rays to give

\[
\operatorname{Nef}(R)=\langle H,B,\zeta\rangle_{\geq0}.
\tag{13}
\]

Its facet $\langle H,B\rangle$ is the six-node contraction back toward $S$, and $\langle B,\zeta\rangle$ is the Weierstrass small contraction. The third facet contracts $S_0$ and is divisorial. The edges $H,\zeta$ also contract $S_0$, and $B$ is fiber-type, so no other small face occurs.

The Weierstrass wall is an actual self-flop. Fiber inversion on the elliptic generic fiber induces a birational involution $\sigma$ of $R$, fixing $B$ and $S_0$. The generic-fiber degree of $H$ is four, and inversion gives $\sigma^*H+H=8S_0$ modulo vertical divisors. Absence of codimension-one reducible fibers makes every vertical divisor a base multiple. Restriction to $S_0$ then determines the multiple:

\[
\sigma^*H=8S_0+24B-H=8\zeta-H.
\tag{14}
\]

This class is negative on precisely the Weierstrass exceptional ray among the curves contracted to that target. Consequently the induced map, over the deck involution of the target, is the flop. Its target is the same abstract $R$. No nodal assertion or node count for (12) is needed.

## Exhaustion of the source model

For a fixed sufficiently general coefficient tensor, the preceding constructions give five models $C,S_b,S_c,R_b,R_c$. Their small-wall neighbors are

| Model | Small-wall neighbor |
| --- | --- |
| $C$ | $S_b$, $S_c$, $C$ |
| $S_b$ | $C$, $S_c$, $R_b$ |
| $S_c$ | $C$, $S_b$, $R_c$ |
| $R_b$ | $S_b$, $R_b$ |
| $R_c$ | $S_c$, $R_c$ |

All required generality conditions hold on a common nonempty open subset of the coefficient space. Each model has the nef cone and all its small faces proved above. Crossing a small facet stays in this finite list. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013) therefore exhausts the projective $\mathbf Q$-factorial terminal minimal models birational to this general source. This is a statement about at most five abstract models, not about finitely many marked chambers.

Both split-host models lie in the connected smooth section family (1). Applying the six-curve flop relatively over a connected general coefficient open gives a connected smooth projective family containing both section-phase models. Thus at most three source deformation-class labels are needed. The finite model graph itself does not imply that those three labels coincide.

## Cubic-bundle endpoint

Put $Z=\mathbf P_A(V)$ with $V=\mathcal O\oplus\mathcal O(1)\oplus\mathcal O(2)$, and let $\eta$ be tautological. The $(2,92)$ smoothing is a general anticanonical cubic $Q\in|3\eta|$ with nonzero coefficient of the cube of the $\mathcal O$ coordinate. Write the quotient coordinates as $u_0,u_1,u_2$, of divisor classes $\eta,\eta-A,\eta-2A$ respectively. The class $J=\eta-A$ has the four sections

\[
[u_1:u_2a_0:u_2a_1:u_2a_2].
\tag{15}
\]

Their common base locus on $Z$ is its $\mathcal O$ section, which $Q$ avoids. They therefore define a morphism on $Q$. Its divisor $D=\{u_2=0\}\cap Q$ is a smooth cubic del Pezzo surface, and all of $D$ maps to $[1:0:0:0]$. Outside $D$, (15) reconstructs the base point and $u_1/u_2$; the remaining monic cubic in $u_0/u_2$ has finite fibers. Hence the Stein contraction of $J$ is divisorial. The other nef boundary $A$ is a genus-one fibration. Curves on $D$ and on a general fiber supply the converse inequalities, giving

\[
\operatorname{Nef}(Q)=\langle A,J\rangle_{\geq0}.
\tag{16}
\]

There is no projective small contraction and no initial flop.

This cubic family fills the full deformation space. One has $h^0(Z,\mathcal O(3\eta))=h^0(A,\operatorname{Sym}^3V)=115$, so $h^0(N_{Q/Z})=114$. The ambient automorphism dimension is $8+(15-1)=22$. The relative Euler sequence gives $H^1(T_Z)=0$, because all $H^1(\mathcal O_A(k))$ vanish and the summands of $\operatorname{End}(V)$ have $k\geq-2$. The restriction sequence and Serre duality reduce $H^1(T_Z|_Q)$ to $H^2(\Omega_Z^1)$, which vanishes by the diagonal Hodge decomposition of the projective bundle. The same calculation gives $h^0(T_Z|_Q)=22$. Thus the polynomial Kodaira–Spencer map is surjective, of rank $114-22=92$.

## Flag double-cover endpoint

The smooth double cover (9) has Picard rank two, by its 66-node rank-one transition. Pullback identifies its real divisor space with that of $F$ and preserves and reflects nefness under a finite cover. Both boundaries of $\operatorname{Nef}(F)$ are the plane projections; on $Q_F$ they have genus-one fibers. Thus $Q_F$ has no projective small contraction and no initial flop.

The branch family is locally complete. The cyclic-cover deformation decomposition is [Cynk–van Straten, *Infinitesimal deformations of double covers of smooth algebraic varieties*, Propositions 2.1–2.2](https://arxiv.org/pdf/math/0303329). Its anti-invariant contribution here is

\[
H^1(T_F\otimes K_F)\cong H^2(\Omega_F^1)^*=0.
\tag{17}
\]

The flag variety is rigid, so the invariant deformations come from varying the branch section. Since $h^0(F,\mathcal O_F(4,4))=15^2-10^2=125$, quotienting by scalar multiplication and the eight-dimensional automorphism group gives $125-1-8=116$ parameters, and the Kodaira–Spencer map is surjective.

## Quadratic-tangent endpoint

Write

\[
X=Z(\mathcal O_{\mathbf P^3}(2)\boxtimes T_{\mathbf P^2})
\subset\mathbf P^3\times\mathbf P^2,
\qquad (h^{1,1},h^{2,1})=(2,56).
\tag{18}
\]

Projection to the plane is a genus-one intersection-of-two-quadrics fibration. Projection to $\mathbf P^3$ has Stein target the spectral cubic of a general traceless matrix of quadratic forms. The nonregular-matrix count is $6(2H)^3=48$ nodes; global generation gives transversality and avoids the codimension-four bad stratum. The opposite small resolution is the transposed matrix construction $X^t$, in the same connected smooth family as $X$.

The plane class $B$ and the spectral supporting class $H$ are nef, and the spectral exceptional lines and genus-one fibers prove

\[
\operatorname{Nef}(X)=\langle H,B\rangle_{\geq0}.
\tag{19}
\]

The adjugate formula gives the marked plane class on the other resolution as $4H-B$. Accordingly the second chamber is $\langle H,4H-B\rangle$; crossing its only small wall returns to $X$. The other boundary of either chamber is fiber-type. Kawamata's theorem exhausts the two abstract models, which have the same deformation-class label.

Varying all monic spectral coefficients produces

\[
z^3+f_2z^2+f_4z+f_6=0
\subset\mathbf P(1,1,1,1,2).
\tag{20}
\]

The coefficient of $z^3$ makes this sextic avoid the weighted-projective vertex, and a general member is smooth. The 48-node rank-one transition gives its Hodge pair $(1,103)$. It is the sole small-successor class of (18) after arbitrary flops. Its Picard rank one excludes any further nontrivial projective small contraction or flop, on every smooth deformation.

The family (18) is locally complete. Let $M=\mathbf P^3\times\mathbf P^2$ and $\mathcal E=\mathcal O(2)\boxtimes T_{\mathbf P^2}$. Then $h^0(\mathcal E)=10\cdot8=80$. In the Koszul resolution of $\mathcal E|_X$, the last term is $\mathcal O_{\mathbf P^3}(-2)\boxtimes T_{\mathbf P^2}(-3)$ and is acyclic. The other ideal term is $\operatorname{End}(T_{\mathbf P^2})$, whose only cohomology is a one-dimensional $H^0$; this follows by tensoring the Euler sequence with $\Omega^1$ and using $H^1(\Omega^1)=\mathbf C$ and acyclicity of $\Omega^1(1)$. Consequently $h^0(N_{X/M})=79$, and ambient sections surject onto it.

For tangent restriction, the term $T_M\otimes\mathcal E^*$ is the sum of $T_{\mathbf P^3}(-2)\boxtimes\Omega^1_{\mathbf P^2}$ and $\mathcal O_{\mathbf P^3}(-2)\boxtimes\operatorname{End}(T_{\mathbf P^2})$, both acyclic. The remaining negative Koszul term is $T_M\otimes K_M$, whose cohomology occurs only in degree four. Hence $H^1(T_M|_X)=0$ and $h^0(T_M|_X)=15+8=23$. The polynomial Kodaira–Spencer map is surjective of rank $79-23=56$.

## Full deformation scope

The source family (1) is locally complete, as can also be checked directly. On $M=P\times B$, its bundle $\mathcal E=\mathcal O_P(\xi)\boxtimes T_B$ has $h^0(\mathcal E)=9\cdot8=72$. The last normal-Koszul term is $\mathcal O_P(-\xi)\boxtimes T_B(-3)$ and is acyclic: on the $\mathbf P^1$ fibers of $P\to A$, $\mathcal O_P(-\xi)$ has degree $-1$. The other term is $\operatorname{End}(T_B)$, with only scalar global sections and no higher cohomology. Thus $h^0(N_{S/M})=71$, generated by ambient sections.

The relative tangent and Euler sequences for $P\to A$ give acyclicity of $T_P(-\xi)$. Indeed, the relative Euler terms after twisting are $\mathcal O_P(-\xi)$ and the pullbacks of $\mathcal O_A(-1)\oplus\mathcal O_A(-2)$, all acyclic, and the base tangent term is fiberwise $\mathcal O_{\mathbf P^1}(-1)$. Therefore $T_M\otimes\mathcal E^*$ is acyclic. As above, $T_M\otimes K_M$ has cohomology only in degree four. It follows that $H^1(T_M|_S)=0$ and $h^0(T_M|_S)=12+8=20$, where 12 is the dimension of the stabilizer of $p$ in $\operatorname{PGL}_4$. The Kodaira–Spencer map is surjective of rank $71-20=51$.

The complete-intersection family (2) also fills its full deformation space. Its three normal summands have respectively $8,23,44$ global sections, obtained by subtracting equation multiples from $9,27,54$. Koszul restriction of the ambient tangent bundle gives $H^1(T_{(\mathbf P^2)^3}|_C)=0$ and 24 global vector fields. All negative terms are acyclic except the final term, whose cohomology is in degree five and does not affect these groups. Hence the polynomial Kodaira–Spencer map has rank $8+23+44-24=51$ and is surjective.

For the section family $R$, full local completeness follows from the six-curve flop of the locally complete $S$ family. A flop of smooth Calabi–Yau threefolds extends over full Kuranishi germs and identifies those germs; the precise input is [Lutz, Lemma 3.4 and the proof of Proposition 5.4](https://arxiv.org/pdf/2410.05949), as recorded in [birational-deformation-transport.md](birational-deformation-transport.md). Thus the simultaneous $R$ family is full, rather than merely a subfamily with the same Hodge numbers. This local identification of germs is not used to identify the global smooth projective deformation-class labels of $S$ and $R$.

The new rank-two endpoint families (9), (16), and (18) have full Kodaira–Spencer maps as proved above. The bicubic and the plane Weierstrass families have already been closed over their entire smooth deformation classes in [flag-tangent-schoen-closure.md, “Whole-class closure”](flag-tangent-schoen-closure.md#whole-class-closure) and [weierstrass-plane-terminal.md](weierstrass-plane-terminal.md). The rank-one weighted-sextic endpoint needs no full-family hypothesis for its terminality under small transitions.

Apply the birational and small-successor transport statements of [birational-deformation-transport.md](birational-deformation-transport.md), equations (1)–(2), to these full families. Every birational source class and every smooth small-successor class available after arbitrary deformation is already detected by a sufficiently general representative and its enumerated flop models. Each fixed small target has a unique smooth projective smoothing class by [small-smoothing-class.md](small-smoothing-class.md). Thus special members, further marked chambers, and arbitrary interspersed smooth deformations add no new class labels to those listed. At rank two, only (18) has a small wall, yielding (20); all other rank-two endpoints have none even after deformation and flops. This proves (4) and the seven-to-nine deformation-class bound.

The source-class coincidence problem remains deliberately unresolved. The closure statement uses all three labels $\mathcal D(S),\mathcal D(C),\mathcal D(R)$ and is valid whether or not some are equal. No boundedness of the whole Schoen forward closure is claimed.
