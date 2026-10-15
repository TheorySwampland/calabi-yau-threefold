# A movable class of zero cube on the nonbig boundary is nef

Research date: 2026-10-16. Status: new deduction, pending separate independent review. A cubic-volume argument makes the entire residual divisor null face nef. It also extends radical annihilation from actual null curves to the full closed null face of the Mori cone.

## Result

Let $Y$ be a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim_{\mathbf Q}0$. For a rational numerical Cartier divisor class $B$, one has

$$
\boxed{
B\in\overline{\operatorname{Mov}}^1(Y),\qquad
\operatorname{vol}_Y(B)=0,\qquad B^3=0
\quad\Longrightarrow\quad B\text{ is nef}.}
\tag{1}
$$

Here the movable cone is the closed cone of movable **divisor** classes. No effective multiple of $B$ is assumed. The proof runs a program for a big perturbation of $B$ and uses only its first step.

Apply this to the endpoint in [Null-prime wall elimination](null-prime-wall-elimination.md), and keep the notation

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,
\qquad W=\mathbf RD+R,
\qquad
\mathcal F_D=\overline{\operatorname{Eff}}^1(Y)\cap(D^2)^\perp.
$$

The accepted [closed-face theorem](closed-divisor-null-face.md) and [relative-interior theorem](radical-face-relative-interior.md) give

$$
\mathcal F_D
=\overline{\operatorname{Mov}}^1(Y)\cap(D^2)^\perp
\subseteq W,
\qquad W^3=0,
\qquad D\in\operatorname{relint}\mathcal F_D,
\qquad\operatorname{span}\mathcal F_D=W.
\tag{2}
$$

Then

$$
\boxed{
\mathcal F_D=\operatorname{Nef}(Y)\cap(D^2)^\perp,
\qquad D\in\operatorname{relint}\bigl(\operatorname{Nef}(Y)\cap W\bigr).}
\tag{3}
$$

In particular, a full neighborhood of $D$ in $W$ is nef. Neither absence of rational null curves nor invariance of $1$-ampleness under a flop is needed for (1). Cohomological $1$-ampleness has already supplied the relative-interior input in (2).

## Strict cubic increase under a negative small modification

We first give the intersection argument in the canonical category, so no smooth-source movable pullback is required.

Let

$$
f:Y\longrightarrow Z,\qquad f^+:Y^+\longrightarrow Z
$$

be a nontrivial projective one-ray flop of projective $\mathbf Q$-factorial threefolds. Its small loci have finite image in $Z$. Let $B$ be rational Cartier with $-B$ ample over $f$, and let $B^+$ be its strict transform, ample over $f^+$. Then

$$
\boxed{(B^+)^3>B^3.}
\tag{4}
$$

Choose a smooth common projective resolution

$$
Y\xleftarrow{\ p\ }V\xrightarrow{\ q\ }Y^+,
\qquad f\circ p=f^+\circ q,
$$

and put

$$
U=p^*B,\qquad U^+=q^*B^+,
\qquad E=U-U^+.
$$

The divisor $E$ is exceptional for both $p$ and $q$. For every $p$-contracted curve, $U^+$ has nonnegative degree, since its image under $q$ is either a point or an $f^+$-contracted curve. Thus $-E$ is $p$-nef. The negativity lemma gives $E\ge0$.

The divisor $E$ has a component mapping to a curve on $Y$. Here is a direct way to see the strictness needed below. Choose an ample divisor $H_Z$ and $n\gg0$ so that

$$
L^+=B^++n(f^+)^*H_Z
$$

is ample, and choose $m$ so that $mL^+$ is very ample. Its complete strict-transform system on $Y$ has class

$$
mL=mB+mnf^*H_Z.
$$

The system has no fixed prime, because the two models are isomorphic in codimension one. Every member nevertheless contains every $f$-contracted integral curve $C$, since $LC=BC<0$. The rational map given by this complete system is the flop followed by the embedding defined by $|mL^+|$. On $V$ its fixed divisor is exactly $mE$, and its moving system is the basepoint-free system $q^*|mL^+|$. The base ideal is nontrivial at the generic point of $C$, so $E$ has a positive component dominating such a curve.

Projection formula gives

$$
U^2E=(U^+)^2E=0.
$$

Expanding the second equality yields $E^3=2UE^2$, and consequently

$$
(B^+)^3-B^3
=(U-E)^3-U^3
=UE^2.
\tag{5}
$$

Choose $n'\gg0$ so that

$$
A=-B+n'f^*H_Z
$$

is ample on $Y$. Take a general smooth surface $T\in|kp^*A|$, for sufficiently divisible $k$. The effective divisor $E|_T$ is nonzero, since $E$ has a component over a curve and $A$ is ample. It is exceptional for the induced morphism to a surface on $Y$. In particular,

$$
(p^*A|_T)(E|_T)=0,
\qquad (p^*A|_T)^2=kA^3>0.
$$

The surface Hodge index theorem gives $(E|_T)^2<0$, or equivalently

$$
(p^*A)E^2<0.
$$

Every component of $E$ maps to one of the finitely many flop points on $Z$, so $(p^*f^*H_Z)E^2=0$. Therefore (5) becomes

$$
(B^+)^3-B^3
=-(p^*A)E^2>0,
$$

proving (4). This proof uses the negativity lemma and ordinary surface Hodge index on a common resolution; it does not require a simple-flop formula or smoothness of either threefold model.

## Volume dominates the cubic on the closed movable cone

For every real class $A\in\overline{\operatorname{Mov}}^1(Y)$,

$$
\boxed{\operatorname{vol}_Y(A)\ge A^3.}
\tag{6}
$$

The smooth Calabi–Yau version is explicitly used by [Wilson, second proof of Theorem 0.1, p.21](https://arxiv.org/pdf/1706.01268#page=21). We give the canonical argument needed here.

First take a rational class $A$ in the interior of the movable cone. It is big and has an effective rational representative whose numerical class is movable. One way to choose this representative is to express $A$ as a positive rational combination of movable Cartier classes; interior points of the closure of a convex cone belong to the cone itself. Choose a sufficiently small positive rational multiple of an effective representative as a klt boundary $\Delta$, with

$$
K_Y+\Delta\equiv\delta A,
\qquad\delta>0.
$$

The boundary is big. The minimal model program with scaling terminates by [BCHM, Corollary 1.4.2](https://arxiv.org/pdf/math/0610203#page=10). Its negative steps cannot be divisorial: a contracted prime would be swept out by negative curves, whereas every movable divisor class has nonnegative intersection with a general member of such a sweeping family. This remains true for a closed movable class by approximation. A Mori fibre space is also impossible because the direction is big and hence pseudoeffective.

All steps are therefore small. Since $K_Y\sim_{\mathbf Q}0$, their underlying transformations are flops, and every model remains $\mathbf Q$-factorial canonical with rationally trivial canonical class. Strict transform preserves the closed movable cone. The final transform $A_N$ is nef and big.

At every nontrivial step, (4) strictly increases the cubic of the transform of $A$. Sections, and therefore volumes, are unchanged across a small birational map. Nefness at the endpoint gives

$$
\operatorname{vol}_Y(A)
=\operatorname{vol}_{Y_N}(A_N)
=A_N^3\ge A^3.
\tag{7}
$$

Rational interior classes are dense in the closed movable cone. Continuity of volume and of the cubic extends (7) to (6). The required continuity includes convergence to zero at the boundary of the big cone; see [Lazarsfeld–Mustaţă, Remark 4.13](https://arxiv.org/pdf/0805.4559#page=32). For a singular model it also follows by pulling numerical classes to a fixed resolution and using birational invariance of volume. This use of a resolution concerns volume alone and makes no assertion that pullback preserves movability.

In particular, every nonbig closed movable class satisfies $A^3\le0$.

## One negative flop proves nefness

Let $B$ satisfy the hypotheses of (1), and suppose that it is not nef. Choose an integral curve $C$ with $BC<0$, an ample rational divisor $H$, and a sufficiently small positive rational $\epsilon$ so that

$$
A=B+\epsilon H,
\qquad AC<0.
$$

The class $A$ lies in the interior of the movable cone and is big. Start the finite program described above. Since $A$ is not nef, it has a first negative step, which is a small flop. If $\ell$ is a positive generator of its contracted ray, then

$$
B\ell=A\ell-\epsilon H\ell<0.
$$

Thus this first step is also $B$-negative. The strict transform $B^+$ remains closed movable, and its volume is unchanged, hence zero. But (4) gives

$$
(B^+)^3>B^3=0,
$$

contradicting (6) on the new canonical model:

$$
(B^+)^3\le\operatorname{vol}_{Y^+}(B^+)=0.
$$

This proves (1). No minimal model or termination statement for the possibly noneffective class $B$ has been used. The first step of a big perturbation suffices.

## The entire radical face is nef

Every class of $\mathcal F_D$ is nonbig: $D^2$ is nonnegative on the pseudoeffective cone, vanishes on this face, and has strictly positive pairing with an ample divisor. Equation (2) also gives closed movability and zero cube. Consequently every rational point of $\mathcal F_D$ is nef by (1).

Rational points are dense in the entire face. Indeed, $W$ is rational and $D$ is a rational relative-interior point. For any $B\in\mathcal F_D$, the classes

$$
B_t=(1-t)B+tD,\qquad 0<t\le1,
$$

lie in the relative interior and can be approximated by rational points of the face inside $W$. Letting $t\to0$ and using closedness of the nef cone gives $B$ nef.

Conversely, every nef class is pseudoeffective. This proves the first equality in (3). Since $W\subseteq(D^2)^\perp$, it also gives

$$
\mathcal F_D=\operatorname{Nef}(Y)\cap W.
$$

The accepted relative-interior statement in (2) now gives the second part of (3).

## All closed null curve classes annihilate the radical

Define the closed Mori null face

$$
\mathcal N_D=\overline{\operatorname{NE}}(Y)\cap D^\perp.
$$

For every fixed $M\in R$, equation (3) supplies $\epsilon_M>0$ for which both $D+\epsilon_M M$ and $D-\epsilon_M M$ are nef. Therefore every $\gamma\in\overline{\operatorname{NE}}(Y)$ satisfies the uniform inequality

$$
\boxed{|M\gamma|\le\epsilon_M^{-1}D\gamma.}
\tag{8}
$$

In particular,

$$
\boxed{\mathcal N_D\subseteq W^\perp,\qquad
\dim\operatorname{span}\mathcal N_D
\le\rho(Y)-1-\dim R
=\operatorname{rank}q_D-1.}
\tag{9}
$$

This applies to limits of positive-$D$-degree curves as well as to actual null curves. It is the uniform control that the actual-curve argument alone did not provide.

If $\operatorname{rank}q_D=2$, the nonzero class $D^2$ lies in $\mathcal N_D$, and (9) gives the exact ray

$$
\boxed{\mathcal N_D=\mathbf R_{\ge0}D^2.}
\tag{10}
$$

Here $D^2$ belongs to the closed curve cone by approximation with squares of ample classes. Formula (10) does not assert that this ray contains an actual integral curve.

More generally, every class in $\operatorname{relint}\mathcal F_D$ has exactly the same closed null curve face as $D$. One inclusion follows from (9). For the other, relative interior allows subtracting a small positive multiple of $D$ while staying in the nef face, so a class annihilated by the interior divisor must also be annihilated by $D$.

## Scope after the nefness step

The earlier obstacle of limiting curve classes with a nonzero radical pairing is removed. No flop wall cuts the resulting neighborhood of $D$ inside $W$. This does not establish local finiteness of flop walls in directions transverse to $W$, effective nonvanishing of a nonzero class in the face, semiampleness, or an absolute bound for $\dim R$. The remaining problem can now be formulated using an actual nef face of dimension $1+\dim R$, whose relative interior has a common closed Mori null face.
