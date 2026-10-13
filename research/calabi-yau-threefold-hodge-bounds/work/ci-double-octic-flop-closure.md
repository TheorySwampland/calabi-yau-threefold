# Flop closure of the double-octic complete intersection

Research date: 2026-10-14. The new deduction in this note is pending independent review. It classifies the projective minimal models and small contractions of a general complete intersection of bidegrees $(2,1),(2,2)$ in $\mathbf P^3\times\mathbf P^2$, then applies the existing deformation transport results to determine its entire forward closure under smooth projective deformation, flops, and small-transition smoothings. The actual reachability of this class from Schoen is an input from [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) and [ci-double-octic-transition.md](ci-double-octic-transition.md).

## Result

Let

\[
X=\left[\begin{array}{c|cc}
\mathbf P^3&2&2\\
\mathbf P^2&1&2
\end{array}\right]
\]

be general, and let $H,V$ be the two hyperplane classes. Then $h^{1,1}(X)=2$, $h^{2,1}(X)=62$, and there is a birational involution $\iota$ which is the projective flop of all 88 exceptional curves of the double-cover contraction. Its action is

\[
\boxed{\iota^*H=H,\qquad \iota^*V=6H-V.}
\tag{1}
\]

There are exactly two marked nef chambers,

\[
\boxed{
\langle H,V\rangle_{\geq0},\qquad
\langle H,6H-V\rangle_{\geq0},
}
\tag{2}
\]

and only one isomorphism class of projective $\mathbf Q$-factorial terminal minimal models birational to this fixed general $X$. In particular, every smooth projective Calabi–Yau threefold birational to $X$ is isomorphic to $X$.

The common wall $\mathbf R_{\geq0}H$ gives the unique nontrivial projective small contraction on either model, up to target isomorphism. Its target is the 88-node double octic $W$, whose unique smoothing deformation class is that of a smooth double octic $Y$ with Hodge pair $(1,149)$. Both outer walls in (2) give genus-one fibrations.

Consequently, writing $\mathcal D$ for smooth projective deformation class, the full forward closure of $\mathcal D(X)$ under the three operations in the opening paragraph is

\[
\boxed{\{\mathcal D(X^{2,62}),\ \mathcal D(Y^{1,149})\}.}
\tag{3}
\]

The statement about two marked chambers applies to a fixed general complete intersection. The whole-class statement (3) concerns deformation-class labels; it does not assert that every special member has the same marked cone or that its birational models are individually isomorphic.

## Geometric input

The calculations in [ci-double-octic-transition.md](ci-double-octic-transition.md) give

\[
\operatorname{Pic}(X)=\mathbf ZH\oplus\mathbf ZV,
\qquad
H^3=2,\quad H^2V=6,\quad HV^2=4,\quad V^3=0.
\tag{4}
\]

The projection to $\mathbf P^3$ factors as

\[
X\xrightarrow{f}W\xrightarrow{q}\mathbf P^3,
\qquad
W=\operatorname{Spec}_{\mathbf P^3}
\bigl(\mathcal O\oplus\mathcal O(-4)\bigr),
\qquad z^2=\Delta_8.
\tag{5}
\]

Here $q$ is finite flat of degree two and $f$ is projective and small. There are 80 exceptional lines of numerical class $\eta$, with $(H\cdot\eta,V\cdot\eta)=(0,1)$, and eight exceptional conics of class $2\eta$. All 88 target singularities are ordinary double points. The morphism defined by the complete section ring of $H$ is $f$; its first-degree linear system alone gives the generically two-to-one projection to $\mathbf P^3$.

The second projection $p:X\to\mathbf P^2$ has general fiber $F$ a smooth intersection of two quadrics in $\mathbf P^3$. Thus $F$ is a genus-one curve and

\[
(H\cdot F,V\cdot F)=(4,0).
\tag{6}
\]

The classes $H,V$ are nef. Conversely, a nef divisor $hH+vV$ has $4h=(hH+vV)\cdot F\geq0$ and $v=(hH+vV)\cdot\eta\geq0$. Hence

\[
\operatorname{Nef}(X)=\langle H,V\rangle_{\geq0},
\qquad
\overline{\operatorname{NE}}(X)=\langle\eta,F\rangle_{\geq0}.
\tag{7}
\]

Interior rational classes are restrictions of ample ambient classes. The boundary $H$ is big and gives (5); the boundary $V$ is not big and gives $p$. Therefore $f$ is the only nontrivial projective birational contraction with connected fibers on $X$. In particular, no proper subset of the 88 exceptional curves can be contracted projectively by a separate supporting divisor: every divisor vanishing on one vanishes on the ray containing all of them.

## Deck involution and divisor action

Let $\tau:W\to W$ be the deck involution $z\mapsto-z$. The two projective small resolutions

\[
f:X\to W,
\qquad
f^+:=\tau\circ f:X\to W
\]

have the same abstract smooth source. They induce

\[
\iota=(f^+)^{-1}\circ f=f^{-1}\circ\tau\circ f:X\dashrightarrow X,
\qquad \iota^2=1.
\tag{8}
\]

At each node the branch surface has a nondegenerate quadratic singularity. The holomorphic Morse lemma, applied in the three base coordinates, writes the double cover as a nondegenerate quadratic equation in those coordinates and $z$, without changing $\tau(z)=-z$. This reflection interchanges the two rulings of the exceptional quadric in the blow-up of the node, and hence interchanges its two small resolutions. For example, write the node as $\det M=0$ for

\[
M=\begin{pmatrix}z+t_3&t_1\\t_2&z-t_3\end{pmatrix}.
\]

Then $\tau$ sends $M$ to $-\operatorname{adj}(M)$, which exchanges the two rulings. Thus (8) flops every one of the 88 curves. Projectivity is immediate from the two displayed morphisms with source $X$.

There is also a direct global calculation of its divisor action. Write the defining equations as

\[
a_0(v)u_0+a_1(v)u_1+a_2(v)u_2=0,
\qquad u^{\mathsf T}Q(v)u=0,
\tag{9}
\]

where the $a_i$ and the entries of the symmetric matrix $Q$ are quadrics on $\mathbf P^3$. On the divisor $D=\{u_0=0\}\cap X$, eliminate $(u_1,u_2)$ using $(u_1:u_2)=(a_2:-a_1)$. Its image lies on the sextic

\[
P_6(v)=Q_{11}a_2^2-2Q_{12}a_1a_2+Q_{22}a_1^2=0.
\tag{10}
\]

Over its general point, one sheet of the double cover lies on $D$ and the other lies on $\iota(D)$. The full pullback of this sextic consequently has divisor $D+\iota(D)$. No additional divisor is supported over the exceptional locus, because $f$ is small, or over $a_1=a_2=0$, whose inverse image has codimension at least two. Therefore

\[
6H=V+\iota^*V.
\]

The identity $\iota^*H=H$ follows from the projection to $\mathbf P^3$. This proves (1), equivalently the matrix

\[
\begin{pmatrix}h\\v\end{pmatrix}
\longmapsto
\begin{pmatrix}1&6\\0&-1\end{pmatrix}
\begin{pmatrix}h\\v\end{pmatrix}.
\tag{11}
\]

The formula also checks against (4): intersections with two copies of $H$ are unchanged across the flop, and $H^2(6H-V)=12-6=6$.

The exact primary general result is [Brodie–Constantin–Lukas–Ruehle, *Flops for Complete Intersection Calabi–Yau Threefolds*, Theorem 5.6 and Corollary 5.5, equation (5.18), printed p.17](https://arxiv.org/pdf/2112.12106). Their hypotheses are a generic complete intersection with ambient nef cone equal to its nef cone and a row of Type 2. After exchanging the two columns, our $\mathbf P^2$ row is $[2,1]$, with other degrees $2,2$; their formula gives $V\mapsto -V+(2+2\cdot2)H$. Theorem 5.6 explicitly states that the flopped source is isomorphic as a complex manifold, which is an algebraic isomorphism here by projectivity. The explicit construction above proves that assertion directly in this example.

## Exhaustion of the projective model

Under the marking by strict transform, the nef cone of the other resolution is the second cone in (2). Its $H$ wall flops back to the original resolution. Its other wall is the pullback of the original genus-one fibration class, namely $6H-V$, so it has no further birational wall.

For completeness, every automorphism of the abstract $X$ acts trivially on $\operatorname{Pic}(X)$. It preserves the nef cone and must preserve its unique big boundary ray $H$ and its unique non-big boundary ray $V$. Both are primitive integral classes, so each is fixed. Thus automorphisms introduce no additional marked nef chambers.

Now apply [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013): a birational map between projective $\mathbf Q$-factorial terminal minimal models factors into finitely many flops. The theorem applies with zero boundary over a point because the canonical divisors are nef. Starting with $X$, the first flop must use its only small wall $H$ and yields the isomorphic copy constructed above. Inductively every subsequent flop reverses that same wall after identifying the abstract source with $X$. Since $\iota^2=1$ and automorphisms fix the lattice, only the two cones (2) occur. Every intermediate model is smooth, and any terminal minimal model at the end is isomorphic to $X$.

This also explains why independently choosing a small resolution at each of the 88 nodes does not produce additional projective models. If some nodes were resolved on the original side and others on the flopped side, a putative ample class would need positive intersection with both a positive and a negative multiple of the same marked class $\eta$. No such ample class exists.

The closed movable cone is explicitly

\[
\overline{\operatorname{Mov}}(X)
=\langle V,6H-V\rangle_{\geq0}
=\{hH+vV:h\geq0,\ h+6v\geq0\}.
\tag{12}
\]

Indeed, the two nef cones fill the displayed cone and their classes are movable on $X$ by strict transform. Conversely, a movable divisor has nonnegative intersection with the covering genus-one fibers on both models. The fiber on the second model has marked degrees $(H,V)=(4,24)$, because $(6H-V)\cdot F^+=0$ and $H\cdot F^+=4$. These two covering families give exactly the inequalities in (12).

## Unique small successor

Every small contraction on either of the two marked models is the $H$ contraction and has target isomorphic to $W$. The explicit projective smoothing

\[
z^2=\Delta_8+tG_8
\]

from [ci-double-octic-transition.md](ci-double-octic-transition.md) reaches a smooth double octic. All smoothings of this fixed terminal Gorenstein Calabi–Yau target have the same smooth projective deformation class. This is the terminal smoothing uniqueness argument in [small-smoothing-class.md](small-smoothing-class.md), based on unobstructedness and connectedness of the smooth locus of the full deformation germ. Thus no other smoothing class is hidden by restricting to branch-polynomial smoothings.

The successor has Picard rank one. On any smooth projective member of that deformation class, every nonzero nef class is ample, so there is no nontrivial projective small contraction. There is also no first projective flop; Kawamata's theorem rules out a different projective terminal minimal model. Hence this successor class has no further forward small transition, even after deformation and flops.

## Local completeness and whole-class conclusion

The full polynomial family is locally complete, as also independently calculated in [del-pezzo-complete-intersection-deformation.md](del-pezzo-complete-intersection-deformation.md). Here is the cohomological calculation needed to apply the existing transport theorem. Put $A=\mathbf P^3\times\mathbf P^2$, $L_1=\mathcal O_A(2,1)$ and $L_2=\mathcal O_A(2,2)$. Koszul gives

\[
N_{X/A}=L_1|_X\oplus L_2|_X,
\qquad h^0(N_{X/A})=(30-1)+(60-3-1)=85,
\tag{13}
\]

and restriction from the 90-dimensional space of pairs of ambient equations onto $H^0(N_{X/A})$ is surjective. The five-dimensional kernel consists of the two equation rescalings and the three additions of a linear form on $\mathbf P^2$ times the first equation to the second.

For the ambient tangent bundle, the terms $T_A\otimes L_1^{-1}$ and $T_A\otimes L_2^{-1}$ are acyclic by Künneth: each summand has an acyclic line-bundle factor $\mathcal O_{\mathbf P^3}(-2)$ or $\mathcal O_{\mathbf P^2}(-1),\mathcal O_{\mathbf P^2}(-2)$. The remaining negative Koszul term is $T_A\otimes K_A$. By Serre duality its degree-$j$ cohomology is dual to $H^{5-j}(A,\Omega_A^1)$, which is nonzero only for $j=4$. Consequently

\[
H^1(X,T_A|_X)=0,
\qquad h^0(X,T_A|_X)=h^0(A,T_A)=15+8=23.
\tag{14}
\]

The tangent-normal sequence now makes the polynomial Kodaira–Spencer map surjective. Since $H^0(T_X)=H^{2,0}(X)=0$, its image has dimension $85-23=62$. The Calabi–Yau deformation germ is smooth, so this is local completeness, not merely a matching parameter count. These vanishings hold at every smooth complete intersection in this family.

Choose a sufficiently very general complete intersection in this full family. It satisfies the geometric input used above. The birational deformation transport theorem in [birational-deformation-transport.md](birational-deformation-transport.md), equations (1)–(2), says that its birational-model deformation classes and its small-successor classes after flops capture those available anywhere in $\mathcal D(X)$. Since this representative has only one abstract minimal model and one small-successor class, the whole source deformation class has only those same labels. Interleaving additional deformations and flops therefore stays in $\mathcal D(X)$ until a small transition moves to $\mathcal D(Y)$, where rank one prevents any further step. This proves (3).

The closure (3) is the closure of this reached branch. It is not a classification of all successors of the original Schoen class or of the other branches exposed by previous transitions.
