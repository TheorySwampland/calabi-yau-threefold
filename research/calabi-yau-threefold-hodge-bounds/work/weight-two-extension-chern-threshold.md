# Weight-two extension and Chern threshold

Date: 2026-10-16. Status: new deduction, complete in the stated scope and pending review. The argument combines a rank-four extension with the finite splitting-locus theorem. It does not exclude the case in which all negative tangent deformation spaces vanish.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $H$ be very ample, and assume $\operatorname{Pic}(X)=\mathbf ZH$. Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H),\qquad
V_m=H^1(X,T_X(-mH)),\qquad v_m=\dim V_m.
\]

Then

\[
\boxed{c\le\frac43d\quad\Longrightarrow\quad V_2=0.}
\tag{1}
\]

If $r\ge6$, one also has

\[
\boxed{v_2\ge2\quad\Longrightarrow\quad c>\frac32d.}
\tag{2}
\]

More precisely, if $r\ge6$, $c\le3d/2$, and $V_2\ne0$, then $v_2=1$, $c>4d/3$, and there is a unique member $S=(f)\in|H|$ such that

\[
fV_2=0\quad\text{in }V_1.
\tag{3}
\]

This member is smooth and its tangent-normal sequence splits. The finite splitting-locus result also gives $v_1\ge r-1$ in this residual case.

The primitive hypothesis is essential to the determinant argument below. No assumption on simple connectedness is used.

## Exterior power of the extension

Fix a nonzero class $\eta\in V_2$ and form its locally free extension

\[
0\longrightarrow L:=\mathcal O_X(-2H)
\longrightarrow U_\eta\longrightarrow\Omega_X^1\longrightarrow0.
\tag{4}
\]

Its numerical data are

\[
\operatorname{rk}U_\eta=4,\qquad
c_1(U_\eta)=-2H,\qquad c_2(U_\eta)H=c,\qquad
\mu_H(U_\eta)=-d/2.
\tag{5}
\]

For $j=1,2,3$, the exterior-power sequence is

\[
0\longrightarrow L\otimes\bigwedge^{j-1}\Omega_X^1
\longrightarrow\bigwedge^jU_\eta
\longrightarrow\bigwedge^j\Omega_X^1\longrightarrow0.
\tag{6}
\]

Strictness and negative Kodaira–Akizuki–Nakano vanishing immediately give $H^0(X,U_\eta)=H^0(X,\bigwedge^2U_\eta)=0$. For $j=3$, the right-hand term is $\mathcal O_X$ and the left-hand term is $T_X(-2H)$. The connecting map sends $1$ to $\eta$, up to the nonzero sign fixed by the volume-form identification. This follows directly by taking the third exterior power of local splittings of (4): their differences contract the volume form with the extension cocycle. Since $\eta\ne0$, one obtains

\[
\boxed{H^0(X,\bigwedge^jU_\eta)=0\qquad(j=1,2,3).}
\tag{7}
\]

If a rank-$j$ subsheaf has determinant $aH$ with $a\ge0$, its determinant map and multiplication by a nonzero section of $aH$ contradict (7). Hence every proper subsheaf of $U_\eta$ has determinant at most $-H$.

## Destabilizer and linear annihilator

Suppose $U_\eta$ is not semistable, and let $F\subset U_\eta$ be a saturated subsheaf with slope strictly greater than $-d/2$. The integral determinant bound from (7) forces

\[
\operatorname{rk}F=3,\qquad c_1(F)=-H.
\tag{8}
\]

Indeed, rank one would require nonnegative determinant; rank two with determinant $-H$ has exactly the slope $-d/2$; and in rank three only determinant $-H$ can have larger slope.

The rank-one torsion-free quotient $Q=U_\eta/F$ has double dual $Q^{**}=\mathcal O_X(-H)$. Composing the quotient map with $Q\hookrightarrow Q^{**}$ gives a nonzero morphism

\[
\phi:U_\eta\longrightarrow\mathcal O_X(-H).
\]

Its restriction to $L$ is multiplication by a nonzero $f\in H^0(X,H)$. If the restriction were zero, $\phi$ would factor through $\Omega_X^1$, contrary to

\[
\operatorname{Hom}(\Omega_X^1,\mathcal O_X(-H))
=H^0(X,T_X(-H))=0.
\]

Applying $\operatorname{Hom}(-,\mathcal O_X(-H))$ to (4) shows that the obstruction to extending this multiplication $f:L\to\mathcal O_X(-H)$ over $U_\eta$ is exactly $f\eta$. Therefore

\[
\boxed{U_\eta\text{ unstable}\quad\Longrightarrow\quad
f\eta=0\text{ for some }0\ne f\in H^0(X,H).}
\tag{9}
\]

In particular, a class with no linear annihilator has a semistable rank-four extension.

## Strict inequality in the semistable case

If $U_\eta$ is semistable, Bogomolov–Gieseker gives

\[
0\le\Delta(U_\eta)H
=\bigl(8c_2(U_\eta)-3c_1(U_\eta)^2\bigr)H
=8c-12d.
\tag{10}
\]

Equality is impossible. The required equality argument concerns semistability, so a direct appeal to the stable equality case alone would be insufficient. Here is the reduction.

Let $E$ be a semistable reflexive sheaf on this threefold with $\Delta(E)H=0$. In a stable Jordan–Hölder filtration, all factors have the same slope. Because $\operatorname{Pic}(X)=\mathbf ZH$, their normalized first Chern classes agree numerically. The discriminant identity consequently reads

\[
\frac{\Delta(E)H}{\operatorname{rk}E}
=\sum_i\frac{\Delta(G_i)H}{\operatorname{rk}G_i}.
\tag{11}
\]

Each summand is nonnegative by Bogomolov–Gieseker, so all vanish. Replacing $G_i$ by its reflexive hull decreases its second Chern class by the effective codimension-two defect. Bogomolov–Gieseker for the stable hull therefore forces this defect to vanish. Each hull has zero discriminant and is locally free and projectively flat by [Bando–Siu, Corollary 3, printed p.40](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg).

For completeness, there is no hidden point defect in a filtration of the reflexive $E$. Choose a saturated stable first term $A\subset E$. It is reflexive and hence, by the preceding equality argument, a projectively flat bundle. The quotient $B=E/A$ is torsion free, semistable, and has zero discriminant. Induction on rank makes $B^{**}$ a bundle filtered by stable projectively flat bundles. The difference $B^{**}/B$ has no codimension-two part, so it is supported at finitely many points. At any such point the depth lemma applied to $0\to A\to E\to B\to0$ gives $\operatorname{depth}B\ge2$, whereas a nonzero finite-length quotient of the bundle $B^{**}$ would give $\operatorname{depth}B=1$. Thus $B=B^{**}$. The extension of the two bundles is locally free, and induction produces a filtration of $E$ by subbundles with stable projectively flat quotients.

Apply this to $E=U_\eta$ at equality in (10). Every stable quotient has slope $-d/2$, so the determinant of its dual is ample. Its projectively flat Hermitian metric can be rescaled to have positive scalar curvature using a positive metric on its determinant. The dual quotient is therefore Nakano positive. Since $K_X\simeq\mathcal O_X$, [Nakano vanishing, Demailly (4.9), printed p.30](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/cime1994.pdf#page=30), kills all its positive cohomology. The dual filtration then gives

\[
H^2(X,U_\eta^*)=0.
\]

But dualizing (4) gives

\[
0\longrightarrow T_X\longrightarrow U_\eta^*
\longrightarrow\mathcal O_X(2H)\longrightarrow0.
\tag{12}
\]

Kodaira vanishing kills $H^1(X,\mathcal O_X(2H))$, so (12) injects $H^2(X,T_X)$ into the zero group $H^2(X,U_\eta^*)$. The source has dimension $h^{1,1}(X)=1$, a contradiction. We have proved

\[
\boxed{U_\eta\text{ semistable}\quad\Longrightarrow\quad c>\frac32d.}
\tag{13}
\]

## Consequence of the splitting locus

For a primitive section $f$, put $K_f=\ker(f:V_2\to V_1)$. The [uniform elementary-transform criterion](primitive-elementary-transform-restriction.md), equation (1) with $m=1$, gives

\[
c\le4d/3\quad\Longrightarrow\quad K_f=0
\text{ for every }0\ne f\in H^0(X,H).
\tag{14}
\]

If $V_2$ had a nonzero element under this hypothesis, (9) would make its extension semistable, contradicting (13). This proves (1), without any lower bound on $r$.

Now assume $r\ge6$. The [finite splitting-locus theorem](hyperplane-splitting-locus.md) proves that the union of all $K_f$ is a finite union of one-dimensional vector subspaces of $V_2$, together with the origin. Every nonzero $K_f$ belongs to a smooth member with split tangent-normal sequence. If $v_2\ge2$, choose a class outside that finite union. Equations (9) and (13) prove (2).

Finally suppose $c\le3d/2$ and $V_2\ne0$. By (2), $v_2=1$. Its nonzero class cannot have a semistable extension, by (13), so (9) supplies an annihilating $f$. Equation (14) forces $c>4d/3$. The two-section annihilator statement in the splitting-locus note says that two independent primitive sections cannot annihilate the same nonzero class. Thus $[f]$ is unique. Smoothness and splitting follow from that note, as does $v_1\ge v_2+r-2=r-1$.

## Scope

These conclusions impose a cost on actual negative tangent deformation classes. They strengthen the earlier weight-two vanishing range from the canonical-surface argument, and reduce the range $4d/3<c\le3d/2$ to one possible class supported at one smooth split hyperplane section. They do not prove that such a section exists, that its class integrates, or that the residual class vanishes.

In particular, the vanishing of $V_1$ and $V_2$ is compatible with the current low-$c/d$ argument. A positive universal lower bound for $c/d$ still requires geometric information beyond these extension spaces.
