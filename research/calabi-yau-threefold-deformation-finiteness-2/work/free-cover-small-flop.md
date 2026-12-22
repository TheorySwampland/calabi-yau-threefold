# A free cover through a small flop

Date: 2026-10-28. Status: deductions with complete arguments, awaiting independent review; the rank-two selector uses the retained theorem in [rank-two flop arithmetic](rank-two-flop-arithmetic.md).

## Result

Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds, presented by finitely many smooth projective families with relatively ample line bundles \(H\). Consider free finite quotients \(p:Y\to X=Y/G\), with \(Y\in\mathcal B\), and projective small contractions \(f:X\to Z\) admitting smooth flops \(X\dashrightarrow X^+\).

**Theorem.** The following statements hold.

* The cover descends to a finite étale \(G\)-cover \(W\to Z\), and the contraction and flop lift by base change. In particular \(Y^+\to X^+\) is again free and étale. Each local contraction germ on \(X\) occurs exactly \(|G|\) times on \(Y\), with identical local scheme structure and flop multiplicity.
* Suppose every nontrivial reduced fiber is one smooth rational curve: the local contractions are simple, with any of the possible lengths \(1,\ldots,6\). For every integer \(d\), the subcollection for which every lifted exceptional curve has \(H\)-degree at most \(d\) has only finitely many simultaneous integral tensor types

    \[
    (\Lambda_Y,F_Y,c_Y,F_{Y^+},c_{Y^+}),
    \qquad
    (\Lambda_X,F_X,c_X,F_{X^+},c_{X^+}),
    \tag{1}
    \]

    where each pair uses its natural strict-transform marking, \(\Lambda=\operatorname{Pic}/\operatorname{torsion}\), \(F(D)=D^3\), and \(c(D)=c_2D\).
* In quotient Picard rank two, this subcollection has a uniformly bounded primitive small-wall cube. Consequently it is algebraically bounded and meets finitely many smooth projective deformation classes in the sense of the problem.

The tensor assertion does not assert that the flopped sources \(Y^+\) form a bounded family. Its proof uses finite-type Hilbert schemes on the original bounded family, the actual local flop formula, and the arithmetic finite-subgroup input retained in [finite quotient numerical data](quotient-numerical-data.md). The rank-two conclusion then uses [the adjacent-discriminant selector](rank-two-flop-arithmetic.md#result).

Two additional conclusions locate the remaining obstruction. A bounded cover degree changes the primitive support and its polar index by bounded factors, but does not bound either one. Euler characteristic records the number of reduced exceptional components and cannot bound Reid width. Thus a width estimate based solely on free repetition or the topology of the exceptional tree cannot replace control of the exceptional curve degree on the original bounded source.

## Étale descent through the contraction

Put \(n=|G|\). Let

\[
Y\xrightarrow{g}W\xrightarrow{q}Z
\tag{2}
\]

be the Stein factorization of \(f\circ p\). The action on \(Y\) induces an action on \(W\), and

\[
(q_*\mathcal O_W)^G
=(f_*p_*\mathcal O_Y)^G
=f_*\mathcal O_X
=\mathcal O_Z.
\tag{3}
\]

Consequently \(W/G=Z\). Here \(Z\) is normal, and the normality of \(Y\) implies the normality of \(W\).

The reduced nontrivial fiber of a smooth threefold flopping contraction is a connected tree of smooth rational curves. This is the fiber description in [Hua–Keller, *Cluster categories and rational curves*, §2.5](https://arxiv.org/pdf/1810.00749), using Van den Bergh's Lemma 3.4.1. Such a tree has trivial étale fundamental group. Therefore its inverse image under \(p\) is the disjoint union of \(n\) copies, each mapping isomorphically to the reduced fiber. No nonidentity deck transformation stabilizes one copy: a deck transformation preserving a component of this trivial cover acts identically on that component, contradicting freeness on \(Y\).

The same conclusion can be seen directly from the tree. A finite-order automorphism of a finite rational tree has a fixed point: it fixes a node, or preserves one component and then has a fixed point on that \(\mathbf P^1\). Thus a point stabilizer on \(W\) would force a fixed point on its fiber in \(Y\).

Away from these fibers the map \(f\) is an isomorphism, so the action on \(W\) is free there as well. The quotient map \(q\) is therefore a finite étale \(G\)-torsor. The natural morphism

\[
Y\longrightarrow X\times_Z W
\tag{4}
\]

is finite and is an isomorphism over the complement of the exceptional locus. Its target is normal, being étale over the smooth variety \(X\); hence (4) is an isomorphism. In particular the contraction itself is the étale base change of \(f\).

Now define

\[
Y^+=X^+\times_Z W.
\tag{5}
\]

The induced map \(Y\dashrightarrow Y^+\) is the base-changed flop. The variety \(Y^+\) is smooth and projective, and the action of \(G\) on it is free because its action on \(W\) is free. Thus \(p^+:Y^+\to X^+\) is finite étale of degree \(n\). The same construction applies successively along any specified sequence of smooth projective flops.

Since \(q\) is étale, not merely a bijection on reduced fibers, the completed local rings and full formal contraction germs over the \(n\) lifts of a point are isomorphic to the downstairs germs. In particular the local length, Reid width and local curve-counting multiplicities are repeated \(n\) times. This assertion does not identify distinct lifted curve classes in the full divisor lattice of \(Y\). The lifted contraction can have relative Picard number greater than one even when \(f\) is primitive.

## Tensor scaling

For every \(D\in\Lambda_X\), finite étaleness gives

\[
F_Y(p^*D)=nF_X(D),
\qquad
c_Y(p^*D)=nc_X(D).
\tag{6}
\]

The second equality uses \(p^*c_2(X)=c_2(Y)\). Both identities hold after the flop, with the natural strict-transform identifications of the divisor lattices.

For a primitive downstairs contraction, write the retained [flop formula](small-flop-chart.md)

\[
F_{X^+}=F_X-T_X\ell_X^3,
\qquad
c_{X^+}=c_X+2S_X\ell_X,
\tag{7}
\]

where \(\ell_X\) is the primitive positive integral covector of the contracted ray. Equations (6) give exactly

\[
\begin{aligned}
(F_{Y^+}-F_Y)(p^*D)&=-nT_X\ell_X(D)^3,\\
(c_{Y^+}-c_Y)(p^*D)&=2nS_X\ell_X(D).
\end{aligned}
\tag{8}
\]

On the full upstairs lattice the first difference can be a sum of cubes of distinct covectors. It need not be one cube.

For example, if a directed downstairs segment has Chern budget

\[
h-2\sum_j S_j b_j(t-t_j)\ge0,
\tag{9}
\]

then pullback multiplies the entire left side by \(n\). It does not improve the resulting bound \(t-t_0\le h/(2S_0b_0)\). Repeating each local germ \(n\) times supplies no extra Chern budget.

## Primitive support and wall index

Suppose \(\rho(X)=2\). Set

\[
K=\Lambda_Y^G,
\qquad
I=p^*\Lambda_X\subset K.
\]

The invariant lattice \(K\) is saturated in \(\Lambda_Y\), has rank two, and the retained norm argument gives

\[
nK\subset I\subset K.
\tag{10}
\]

Let \(P\) be the primitive nef-big support of \(f\). Write

\[
p^*P=mQ,
\tag{11}
\]

with \(Q\) primitive in \(K\); saturation makes \(Q\) primitive in \(\Lambda_Y\) as well. Since the norm of a representative of \(Q\) pulls back to \(nQ\), equation (11) gives \(m\operatorname{Nm}(Q)=nP\) in the free lattice. Primitivity of \(P\) implies

\[
m\mid n,
\qquad
P^3=\frac{m^3}{n}Q^3,
\qquad
c_X(P)=\frac{m}{n}c_Y(Q).
\tag{12}
\]

Let \(\ell_K\) be the primitive integral covector on \(K\) with kernel \(\mathbf ZQ\), positive on the ample side. There is an integer \(s>0\) such that

\[
\ell_K\circ p^*=s\ell_X.
\tag{13}
\]

In bases beginning with \(P\) and \(Q\), the pullback matrix is upper triangular with diagonal entries \(m,s\). Thus

\[
[K:I]=ms,
\qquad s\mid n.
\tag{14}
\]

Restricting (8) to \(K\) yields

\[
F_{Y^+}|_K-F_Y|_K=-T_K\ell_K^3,
\qquad
c_{Y^+}|_K-c_Y|_K=2S_K\ell_K,
\]

where

\[
T_K=\frac{nT_X}{s^3},
\qquad
S_K=\frac{nS_X}{s}.
\tag{15}
\]

These are integers: each integral curve covector appearing in the local upstairs flop formula restricts to an integral multiple of \(\ell_K\). In particular \(s^3\mid nT_X\). These are divisibility restrictions, not upper bounds on \(T_X\) or \(S_X\).

The polar index has an equally exact comparison. Let \(B_X,B_Y\) denote the trilinear intersection forms, and put

\[
\begin{aligned}
g_X&=\gcd B_X(P,P,\Lambda_X),\\
g_K&=\gcd B_Y(Q,Q,K),\\
g_I&=\gcd B_Y(Q,Q,I).
\end{aligned}
\]

Equation (6) gives \(g_I=(n/m^2)g_X\). Equation (10) implies \(g_I=tg_K\) for some positive integer \(t\mid n\). Therefore

\[
\boxed{
\frac{P^3}{g_X}
=\frac{m}{t}\frac{Q^3}{g_K}.
}
\tag{16}
\]

The left side is the downstairs polar index from [contraction-wall transport](contraction-wall-transport.md); the right side uses the upstairs invariant plane, not the entire higher-rank lattice. A bound on \(n\) makes these two indices comparable by a factor of at most \(n\). Thus an unbounded quotient wall index cannot be hidden in an unbounded primitive descent denominator. It must already be unbounded in the position of the supporting ray inside the invariant plane of the source.

## A degree bound on the original source

Fix one bounded presentation \(\pi:\mathscr Y\to B\) with a relatively ample \(H\), and an integer \(d>0\). Refining a finite collection of presentations makes no difference to the argument. Let

\[
\mathscr H_d=\coprod_{e=1}^{d}
\operatorname{Hilb}^{et+1}(\mathscr Y/B).
\tag{17}
\]

This is a scheme of finite type. Take the open locus \(U_d\subset\mathscr H_d\) where the morphism to \(B\) is quasi-finite. It is quasi-compact because \(\mathscr H_d\) is noetherian. The degrees of all fibers of \(U_d\to B\) are uniformly bounded by some \(W_{\mathcal B}(d)\), by [Stacks, Lemma 29.58.9, Tag 03J3](https://stacks.math.columbia.edu/tag/03J3).

For a length-one flopping curve \(C\cong\mathbf P^1\), its point in the Hilbert scheme is isolated and the length of its local Hilbert ring is its Reid width \(w(C)\). This is the \(n_1\) case of the Hilbert-multiplicity description and deformation count in [Donovan, §3.6, Proposition 3.4](https://arxiv.org/pdf/1511.01656). Its Hilbert polynomial with respect to \(H\) is \((H\cdot C)t+1\). Hence all such curves of degree at most \(d\) on a fiber satisfy

\[
\boxed{
\sum_C w(C)\le W_{\mathcal B}(d).
}
\tag{18}
\]

The sum may run over all length-one flopping curves of that degree on the fiber, and in particular over the exceptional curves of any one contraction. The local Hilbert ring used here is the fiber's Hilbert ring; a curve can deform as the ambient source varies, without affecting (18). Only its isolation inside the fixed source fiber is needed.

For the free quotient, every downstairs exceptional curve \(C_j\) in this sector has \(n\) lifts \(C_{ji}\), all of width \(w_j\). If every lift has \(H\)-degree at most \(d\), then

\[
n\sum_j w_j\le W_{\mathcal B}(d).
\tag{19}
\]

There is also an intrinsic downstairs version using the chosen source polarization. Put \(L=\operatorname{Nm}_p(H)\). The local splitting and the norm formula imply

\[
L\cdot C_j=\sum_{i=1}^{n}H\cdot C_{ji}.
\tag{20}
\]

Thus \(L\cdot C_j\le d\) implies the hypothesis of (19). If \(f\) is primitive, write \((C_j\cdot -)=a_j\ell_X\), with \(a_j\in\mathbf Z_{>0}\). Since \(\ell_X(L)\ge1\), equation (20) gives \(a_j\le d\). In this length-one sector the flop weights are therefore bounded by

\[
S_X=\sum_jw_ja_j\le\frac{dW_{\mathcal B}(d)}{n},
\qquad
T_X=\sum_jw_ja_j^3\le\frac{d^3W_{\mathcal B}(d)}{n}.
\tag{21}
\]

If the hypothesis instead bounds each lift's degree by \(d\), then \(L\cdot C_j\le nd\); substituting \(nd\) in the elementary bound for \(a_j\) gives corresponding bounds depending only on \(\mathcal B,d\), since \(n\) is uniformly bounded by [finite-cover descent](finite-cover-descent.md).

The same bounded-degree conclusion extends to simple fibers of higher length. For a simple flopping curve \(C\), Bryan–Katz–Leung define canonical thickenings \(C^{(j)}\), for \(1\le j\le l(C)\le6\). Their [Definition 1.4, Proposition 2.3 and Lemma 2.8](https://arxiv.org/pdf/math/9911056) identify the local curve count \(n_j(C)\) with the Hilbert multiplicity of \(C^{(j)}\), and exhibit a flat deformation to a smooth rational curve of class \(j[C]\). In particular

\[
\chi(\mathcal O_{C^{(j)}})=1,
\qquad
P_{C^{(j)},H}(t)=j(H\cdot C)t+1.
\tag{22}
\]

For all simple exceptional curves of degree at most \(d\), their canonical thickenings therefore occur in the quasi-finite locus of \(\mathscr H_{6d}\). They are distinct Hilbert points when the support or the multiplicity changes. Consequently

\[
\sum_C\sum_{j=1}^{l(C)}n_j(C)\le W_{\mathcal B}(6d).
\tag{23}
\]

Put \(s(C)=\sum_j jn_j(C)\) and \(t(C)=\sum_j j^3n_j(C)\). Equation (23) gives

\[
\sum_Cs(C)\le6W_{\mathcal B}(6d),
\qquad
\sum_Ct(C)\le216W_{\mathcal B}(6d).
\tag{24}
\]

Thus all local weights needed for a simple flop are bounded. The length-one formulas (18)–(21) are the sharper special case \(l=1\). If the norm degree downstairs is at most \(d\), then the bounds in (21) become \(S_X\le6dW_{\mathcal B}(6d)/n\) and \(T_X\le216d^3W_{\mathcal B}(6d)/n\).

These are actual positive consequences of boundedness of the original source. Boundedness alone does not bound the degree of an arbitrary exceptional curve in that presentation. Nor may these bounds be applied to a later source \(Y^+\) unless a bounded presentation for that source has been supplied.

## Finite adjacent tensor type

The same Hilbert argument controls the full integral cubic after one flop, not only the scalar weights in (21).

The number of exceptional curves upstairs is at most \(W_{\mathcal B}(6d)\). For every possible number \(r\) and tuple of degrees \((e_1,\ldots,e_r)\), with \(r\le W_{\mathcal B}(6d)\) and \(1\le e_i\le d\), form the relative product of the corresponding Hilbert schemes over \(B\). Restrict to the locus of smooth rational curves, and then stratify its reduced base into finitely many smooth connected locally closed pieces. The pulled-back source family remains smooth and projective, and each universal curve is smooth and proper over a stratum. Its fundamental class defines a section of the corresponding integral cohomology local system. Parallel transport along the stratum therefore preserves the simultaneous data

\[
(\Lambda_Y,F_Y,c_Y;\alpha_1,\ldots,\alpha_r),
\qquad
\alpha_i(D)=D\cdot C_i.
\tag{25}
\]

Choose a reference point on each stratum. This produces a finite list of isomorphism types (25). Monodromy can change a marking, but it preserves the joint tensor-and-covector tuple; no globally constant marking is being assumed.

By (24), the positive integers \(s_i=s(C_i)\), \(t_i=t(C_i)\) range through a finite set. The actual local flop formula gives

\[
F_{Y^+}=F_Y-\sum_{i=1}^{r}t_i\alpha_i^3,
\qquad
c_{Y^+}=c_Y+2\sum_{i=1}^{r}s_i\alpha_i.
\tag{26}
\]

The higher curve-class terms of a simple fiber have already been collected in \(s_i,t_i\). Formula (26) is the local form of the retained Wilson formula, [Proposition 2.1 and equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4), also recorded in [the small-flop chart](small-flop-chart.md). Equations (25) and (26) prove finiteness of the first list in (1).

For completeness, simultaneous quotient finiteness requires preserving both sides of the wall, not separately changing their markings. Fix one ambient tensor tuple in that finite list and let

\[
\mathbf A=\operatorname{Stab}_{\operatorname{GL}(\Lambda_{Y,\mathbf Q})}
(F_Y,c_Y,F_{Y^+},c_{Y^+}).
\tag{27}
\]

This is a linear algebraic group over \(\mathbf Q\). Its integral subgroup has finitely many conjugacy classes of finite subgroups by the Borel theorem used, with its exact source, in [finite quotient numerical data](quotient-numerical-data.md#arithmetic-finite-subgroup-input). The numerical image of the actual lifted \(G\)-action belongs to this joint stabilizer, since the flop is equivariant.

Choose one of the finitely many arithmetic conjugacy representatives \(P\). The cover degree \(n\) is uniformly bounded by the original bounded source family, and the pullback lattice satisfies

\[
n\Lambda_Y^P\subset M=p^*\Lambda_X\subset\Lambda_Y^P.
\tag{28}
\]

There are only finitely many such \(M\). Under strict transform, \(p^{+*}\Lambda_{X^+}=M\) as well: pullback of divisors commutes with the isomorphisms away from codimension two. The simultaneous quotient tensors are exactly

\[
\left(
M,
\frac1nF_Y|_M,
\frac1nc_Y|_M,
\frac1nF_{Y^+}|_M,
\frac1nc_{Y^+}|_M
\right).
\tag{29}
\]

This is a finite list. It proves the second assertion of the theorem. Arithmetic conjugacy is used only to classify tensors; it is not promoted to conjugacy of actual automorphisms or to identification of nef cones.

No simultaneous family of flops was needed. The finite-type parameter space carries the original sources and the exceptional curve tuples; the tensors of the individual actual flops are then computed by (26).

## Euler characteristic and local width

Let the reduced fiber over \(z\in Z\) have \(r_z\) rational components. The Euler characteristic of its tree is \(r_z+1\), so additivity gives

\[
e(X)-e(Z)=\sum_z r_z,
\qquad
e(Y)-e(W)=n\sum_z r_z.
\tag{30}
\]

Smooth threefold flops preserve Euler characteristic. Neither side of (30) records the Hilbert multiplicity in (18).

The local family

\[
x^2+y^2=z^2-w^{2a},\qquad a\ge1,
\tag{31}
\]

has a smooth small resolution with one reduced exceptional \(\mathbf P^1\). Its Reid width is \(a\), and a generic local deformation produces \(a\) ordinary flopping curves; see [Donovan, §3.4–§3.6](https://arxiv.org/pdf/1511.01656). Consequently its local flop weights, measured against a degree-one local divisor covector, are \(S=T=a\). Its contraction Euler loss is always one. After a free étale repetition the loss is \(n\), independent of \(a\).

This proves a precise local limitation: reduced-tree topology, cover degree and the Euler change of contraction versus flop cannot bound width. It does not assert that the germs (31) for arbitrarily large \(a\) occur in one bounded family of compact Calabi–Yau threefolds. Equation (18) shows exactly why a compact realization with bounded exceptional curve degree would forbid that behavior.

## Primitive support on a fixed compact source

Even constant local width does not bound the primitive global support of a small contraction when the source has higher Picard rank. Suppose an actual smooth projective Calabi–Yau threefold has a small contraction \(g:Y\to W\) with \(\rho(W)\ge2\). Choose linearly independent integral ample classes \(A,B\) on \(W\). Write

\[
g^*(A+jB)=d_jQ_j,
\qquad j\ge1,
\tag{32}
\]

with \(Q_j\) primitive in \(\Lambda_Y\). Every \(Q_j\) is nef and big and defines the same contraction \(g\).

The integers \(d_j\) are uniformly bounded. Indeed, write \(v=g^*A\) and \(w=g^*B\) in an integral basis. Every common divisor of the coordinates of \(v+jw\) divides each fixed minor \(v_aw_b-v_bw_a\); at least one such minor is nonzero. Thus

\[
Q_j^3=\frac{(A+jB)^3}{d_j^3}\longrightarrow\infty.
\tag{33}
\]

The corresponding full-lattice polar ratio also tends to infinity. Its numerator is bounded below by a positive constant times \(j^3\), whereas every coefficient of \(B_Y(Q_j,Q_j,-)\), and hence its positive content, is \(O(j^2)\). All of these classes support one fixed contraction, with unchanged exceptional curves and unchanged widths.

There is an actual compact example in the pinned [Schoen ordinary-flop construction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/flop-schoen-obstruction.md). It gives a smooth projective strict Schoen threefold with a projective elementary contraction of one \((-1,-1)\)-curve to an ordinary node. Its Picard rank exceeds two, so the target has Picard rank at least two. Applying (32) changes the primitive support without changing this width-one local contraction.

This is not a sequence of rank-two free quotients: in a rank-two invariant plane the supporting ray is unique. The example instead rules out an inference from boundedness of \(Y\) and bounded local width to boundedness of arbitrary primitive supports on \(Y\). The required additional control concerns how an actual finite action positions its invariant plane, or how a chosen curve degree restricts the possible adjacent tensors as in (25)–(29).

## Selector consequence and remaining scope

For rank-two quotients, (29) provides finitely many simultaneous adjacent binary cubics, hence finitely many values of both adjacent discriminants. An ample class makes the source polar form nondegenerate by the Hodge index theorem. The hypotheses of [Theorem A in rank-two flop arithmetic](rank-two-flop-arithmetic.md#result) therefore hold: there are finitely many source integral cubic types, the absolute normalized discriminants of the adjacent flops are bounded, and the primitive small-wall support \(P\) is nef and big with \(P^3>0\). That theorem gives a uniform bound on \(P^3\), and hence on \(\eta(X)\). The retained Martinelli–Schreieder–Tasin bounded-volume implication then gives algebraic boundedness and finite smooth projective deformation classes. This proves the final assertion of the theorem.

More precisely, consider any sequence of rank-two quotients with \(\eta(X_i)\to\infty\), and choose on each \(X_i\) a primitive small contraction all of whose nontrivial reduced fibers are irreducible. The maximum \(H_i\)-degree among the exceptional curves of its lift tends to infinity. For each fixed \(d\), otherwise a subsequence would satisfy the theorem and have bounded \(\eta\). Equivalently, the maximum norm-polarization degree in (20) tends to infinity, since each such norm degree lies between the largest lift degree and \(n\) times that degree. This quantifies over every choice of such a wall on the original quotient.

The argument does not yet treat general reducible fibers. Nor does it transport the original bounded presentation through an arbitrary flop corridor. Bounded original \(Y\), bounded local width and bounded primitive support are three distinct statements; none is silently substituted for another.

## Reducible fiber boundary

There is a further reduction for arbitrary reduced exceptional trees. Every reduced component is an isolated Hilbert point on the fixed source: a nearby flat deformation has the same numerical curve class, hence intersection zero with the nef-big supporting divisor, so it remains inside the finite exceptional curve set. Smoothness of the curve is open, leaving only that same component. Therefore a bound \(H\cdot C_i\le d\) bounds the total number of reduced exceptional components by \(r\le W_{\mathcal B}(d)\), even without simplicity of the fibers.

For a general smooth flopping germ, [Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, Theorem 2.6, Corollary 3.1 and Remark 3.2](https://arxiv.org/pdf/2109.13289) identify the nonzero local curve classes with restricted positive ADE roots. Every coefficient in such a root is at most six. Thus each class with nonzero local multiplicity has

\[
\beta=\sum_{i=1}^{r}b_i[C_i],\qquad
0\le b_i\le6,
\qquad
H\cdot\beta\le D:=6dW_{\mathcal B}(d).
\tag{34}
\]

The finite-type curve-tuple argument consequently bounds the possible joint integral covectors \(D'\mapsto D'\cdot\beta\). The outstanding issue is a bound on their multiplicities, rather than a bound on the range of curve classes. The sources used above do not identify every such general restricted-root contribution with the length of an isolated Hilbert point of a bounded Hilbert polynomial.

One precise alternative would use the finite collection of relative Simpson moduli spaces with Hilbert polynomials \(et+1\), \(1\le e\le D\). The Euler characteristic one makes semistability equivalent to stability. To finish the argument by this route, it would suffice to supply both of the following statements in the general reducible setting:

* Each local multiplicity \(n_\beta\) is the Behrend-weighted Euler characteristic of the appropriate exceptional-support union of connected components in the fiber's Simpson moduli space of pure one-dimensional sheaves with \(\chi=1\), using the chosen \(H\)-stability.
* Those weighted Euler characteristics, for all unions of components of all such fibers, are uniformly bounded in the finite-type relative Simpson family. This requires control of the fiberwise intrinsic Behrend functions, or a compatible relative obstruction-theoretic argument.

[Katz, *Genus zero Gopakumar–Vafa invariants of contractible curves*, Proposition 3.3 and Corollary 3.4](https://arxiv.org/pdf/math/0601193) establish the local sheaf interpretation in the single-curve situation used there. [Behrend, Theorem 4.18](https://arxiv.org/pdf/math/0507523) identifies a proper scheme's symmetric virtual count with its weighted Euler characteristic. These facts do not by themselves prove the two general-family statements just listed. In particular, the Behrend function of a total relative moduli space cannot simply be restricted to a singular fiber and substituted for that fiber's intrinsic function; Behrend's Proposition 1.5 gives the pullback rule for smooth maps. The Simpson extension is therefore recorded as a conditional route, not used in the proved simple-fiber theorem.
