# Smooth crepant lifting of a canonical small flop

Date: 2026-10-14. Status: new deduction from the cited threefold flop theorems, pending independent review. This removes the centre-avoidance hypothesis for preservation of a smooth crepant resolution. The exceptional surfaces may change birationally, intersect, or acquire curve images.

## Result

Let $Z$ be a smooth projective threefold with $K_Z\sim0$, and let

$$
h:Z\longrightarrow Y
$$

be a projective crepant birational morphism to a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$. Let $E_1,\ldots,E_p$ be all its exceptional primes. No disjointness, surface-degree, or point-image hypothesis is imposed. Let

$$
q:Y\longrightarrow W
$$

be an actual projective primitive small contraction to a normal projective threefold.

**Lifting theorem.** The contraction $q$ has a projective flop $q^+:Y^+\to W$, with $Y^+$ $\mathbf Q$-factorial canonical and $K_{Y^+}\sim0$. There is a finite sequence of actual projective flops over $W$,

$$
Z=Z_0\dashrightarrow Z_1\dashrightarrow\cdots\dashrightarrow Z_N=Z^+,
\tag{1}
$$

all of whose models are smooth, and a projective crepant morphism $h^+:Z^+\to Y^+$ which makes the following diagram commute over $W$:

$$
\begin{array}{ccc}
Z&\dashrightarrow&Z^+\\
\big\downarrow h&&\big\downarrow h^+\\
Y&\dashrightarrow&Y^+\\
\big\downarrow q&&\big\downarrow q^+\\
W&=&W.
\end{array}
$$

The exceptional primes of $h^+$ are exactly the strict transforms $E_i^+$. In particular,

$$
\boxed{\rho(Z^+)=\rho(Z),\qquad
\rho(Y^+)=\rho(Y),\qquad
\rho(Z^+/Y^+)=\rho(Z/Y)=p.}
\tag{2}
$$

The reduced models remain $Y$ and $Y^+$, of the same Picard number. The construction does not insert a terminalization into their sequence. It does not claim that $E_i^+$ remain del Pezzo, disjoint, or of one-dimensional ambient curve rank, nor that they still map to points.

## Existence of the lower flop

Choose a $q$-ample Cartier divisor $H$ on $Y$ and an ample Cartier divisor $A$ on $W$. For sufficiently large $m$, the coherent rank-one sheaf $q_*\mathcal O_Y(-H)\otimes\mathcal O_W(mA)$ has a nonzero global section. It gives an effective Cartier divisor

$$
B\sim q^*(mA)-H
$$

on $Y$, which is negative on the ray of $q$. A sufficiently small positive rational multiple of $B$ is a klt boundary because $Y$ is canonical.

[Kollár, *Flops*, Theorem 6.2, printed p. 31](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=17) gives the required $B$-flop on a $\mathbf Q$-factorial canonical threefold. Equivalently, [BCHM, Corollary 1.4.1](https://arxiv.org/pdf/math/0610203#page=10) gives the flip of the klt pair with this small boundary. Its underlying transformation is crepant for $K_Y$ because $K_Y\sim0$.

The flipped variety is $\mathbf Q$-factorial. Its canonical divisor is the compatible zero divisor under the small birational identification, and discrepancies are unchanged for the boundary-free crepant map. Thus $Y^+$ is canonical with $K_{Y^+}\sim0$. Both small contractions have relative Picard number one. The same argument also makes $W$ canonical with trivial canonical divisor, although it need not be $\mathbf Q$-factorial.

## The movable trace

Put $f=q\circ h$. Choose a sufficiently ample effective Cartier divisor $A^+$ on $Y^+$, and resolve the rational map $Z\dashrightarrow Y^+$ by

$$
Z\xleftarrow{\pi}V\xrightarrow{\tau}Y^+.
$$

Define its trace on $Z$ by

$$
M=\pi_*\tau^*A^+.
\tag{3}
$$

This is an effective Cartier divisor because $Z$ is smooth. The associated complete linear system has no fixed prime component. For a prime on $Z$ corresponding to a prime on $Y^+$, this follows from basepoint-freeness of $A^+$. For an exceptional prime of $h$, choose a general member of $|A^+|$ not containing its valuation centre on $Y^+$; its trace has coefficient zero on that prime. There are only finitely many such exceptional primes. Thus $M$ is movable.

The rational map $Z\dashrightarrow Y^+$ does not extract a prime divisor: every prime on $Y^+$ corresponds to a prime on $Y$, since the lower map is small, and then has a strict transform on $Z$. Normality and the divisorial criterion for regular sections give an equality of graded sheaves on $W$,

$$
\boxed{\bigoplus_{a\ge0}f_*\mathcal O_Z(aM)
=\bigoplus_{a\ge0}q^+_*\mathcal O_{Y^+}(aA^+).}
\tag{4}
$$

More explicitly, a section on $Y^+$ pulls back to an effective divisor on $V$ and pushes forward to a section on $Z$. Conversely, a section on $Z$ satisfies the divisor inequality along the strict transform of every prime of $Y^+$, and therefore extends on the normal $Y^+$. The same argument works over every open subset of $W$. In particular, equality of global sections shows that $M$ is big.

The trace (3) is the relevant divisor. Pulling back the strict transform of $A^+$ on $Y$ without removing its exceptional fixed contribution need not give a movable divisor on $Z$.

## A directed relative program

Choose $0<\epsilon\in\mathbf Q$ sufficiently small that $(Z,\epsilon M)$ is klt. Run the $(K_Z+\epsilon M)$-minimal model program over $W$. At every stage its numerical direction is the strict transform of the same effective divisor $M$.

No step is divisorial. Indeed, strict transform under previous small steps preserves movability. If a negative extremal contraction were to contract a prime $F$, its ray would have curves sweeping $F$. An effective member of the movable system which does not contain $F$ has nonnegative intersection with a general such curve, contradicting negativity of $M$ on that ray. A contraction of fibre type is impossible over $W$: every current model is birational to the three-dimensional $W$.

Every step is consequently a flop of the underlying $K$-trivial threefold. [Kollár, Theorem 2.4, printed p. 17](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3) preserves analytic singularity type under terminal threefold flops. Inductively every $Z_j$ is therefore smooth. The contractions and flops are projective over $W$, hence projective absolutely.

[Kollár, Theorem 3.5, printed p. 20](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=6) terminates a sequence directed by one effective rational Cartier divisor on a proper terminal threefold. It applies to these strict transforms of $M$. Thus the process ends after finitely many steps with $M_N$ nef over $W$.

This is directed termination for the chosen movable trace. It makes no assertion that an arbitrary sequence of $K$-trivial flops, whose directions change independently, terminates.

## Recovery of the prescribed target

Let $f_N:Z_N\to W$ be the resulting morphism. The divisor $M_N$ is Cartier, nef over $W$, and big over $W$. Relative basepoint-freeness makes a sufficiently divisible multiple generated over $W$; for example, apply [Fujino, *Fundamental theorems for semi log canonical pairs*, Theorem 1.16](https://content.algebraicgeometry.nl/2014-2/2014-2-011.pdf) to the smooth klt pair $(Z_N,0)$. Here the required nef and log-big difference is simply a positive multiple of $M_N$, since $K_{Z_N}\sim0$.

Sections of the strict transforms are unchanged across the small birational steps. Consequently (4) identifies the relative ample model as

$$
\operatorname{Proj}_W\bigoplus_{a\ge0}(f_N)_*\mathcal O_{Z_N}(aM_N)
=\operatorname{Proj}_W\bigoplus_{a\ge0}q^+_*\mathcal O_{Y^+}(aA^+)
=Y^+.
\tag{5}
$$

Thus relative semiampleness gives the required projective birational morphism $h^+:Z_N\to Y^+$. It is crepant because the compatible canonical divisors are zero.

No divisor is extracted or contracted during the upper sequence. A prime which is exceptional over $Y$ remains exceptional over $Y^+$, since $Y\dashrightarrow Y^+$ is an isomorphism in codimension one. Every other prime remains nonexceptional. This proves the exceptional-prime assertion.

For a projective birational morphism between $\mathbf Q$-factorial varieties, the exceptional divisor classes are independent modulo pullbacks and span the relative divisor space. Hence the relative Picard number equals their number. Applying this to $h$ and $h^+$ gives $p$ in (2); the other equalities also follow directly from the upper and lower small modifications.

## The exposed relative face

The construction uses actual relative contractions even when the initial face is not simplicial. If $A_W$ is ample, then

$$
F=(f^*A_W)^\perp\cap\overline{\operatorname{NE}}(Z)
=\overline{\operatorname{NE}}(Z/W)
$$

is an exposed face at a big nef class, with

$$
\dim F=\rho(Z/W)=p+1.
\tag{6}
$$

When the lower small locus meets a centre of $h$, this face need not consist of the old exceptional rays together with a single lifted small ray. The directed program selects genuine negative extremal rays in the relative cones of the successive models. No simplicial decomposition of $F$, and no global rational polyhedrality of the Mori cone, is assumed.

## Chern-null divisor transport

Suppose $L$ is a nonzero nef real numerical class on $Y$ which annihilates the ray of $q$. Numerical descent gives a nef real Cartier class $A_W$ with $L=q^*A_W$. Put

$$
D=h^*L=f^*A_W,\qquad
L^+=(q^+)^*A_W,\qquad
D^+=(h^+)^*L^+.
$$

Every upper flop is over $W$, so is trivial for the common pullback of $A_W$. All these transported classes are nef, and

$$
(L^+)^3=L^3,\qquad
q_{D^+}=q_D
\tag{7}
$$

under the strict-transform identification of the smooth divisor spaces. The Hessian equality is the usual form invariance for a divisor-trivial smooth flop, recorded in [chern-null-hessian-transport.md](chern-null-hessian-transport.md#flop-and-a-minimal-radical).

The Chern pairing also agrees:

$$
c_2(Z^+)D^+=c_2(Z)D.
\tag{8}
$$

For rational classes this follows from the equality of Euler polynomials after pulling back a Cartier multiple from $W$: canonical singularities are rational, and both smooth birational morphisms to $W$ push forward the structure sheaf with no higher direct image. Smooth Riemann–Roch and the equality of cubes give (8). Linearity extends it to real numerical classes. For rational line bundles, descent is justified by viewing $q$ as the contraction of the klt boundary used above; [Fujino, Theorem 1.4(iv)](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2) gives Cartier descent for a line bundle numerically trivial on that ray.

If $c_2(Z)D=0$, [automatic Hessian transport](canonical-null-restriction.md#automatic-hessian-transport) applies to both vertical morphisms. Therefore

$$
\boxed{\operatorname{rank}q_{L^+}=\operatorname{rank}q_L,
\qquad \operatorname{nullity}q_{L^+}=\operatorname{nullity}q_L.}
\tag{9}
$$

The nullity here is measured on the reduced canonical models, whose Picard numbers agree. In the original star setting, where every $h$-exceptional prime maps to a point, the same conclusion follows without the Chern-null assumption: each transformed prime still maps to that same point of $W$, so the pulled-back class is trivial on it on both smooth models.

## Iteration and remaining scope

The theorem applies again after the lift, because its hypothesis on $h$ does not require disjoint del Pezzo surfaces or point centres. Hence any finite sequence of actual primitive small contractions and flops of the reduced canonical models admits compatible smooth projective crepant resolutions connected by finite sequences of smooth flops. The relative Picard deficit is retained at each lower flop. A later projective crepant divisorial contraction of a reduced model can be composed with its current smooth resolution, giving the same starting framework again.

Consequently the Chern-localization and canonical Perron–Frobenius statements in [canonical-null-restriction.md](canonical-null-restriction.md) remain available after small flops which pass through the previously marked centres. For the universal nonfibred version of property (P), the working residual must exclude a proper fibration on every smooth model reached birationally; absence of a fibration on only one initial model is insufficient.

What is preserved is a smooth crepant resolution, the smaller canonical Picard number, and the stated divisor data. The cone need not remain rational polyhedral, the exceptional surfaces need not retain the original star geometry, and no bound for the number of arbitrary lower flops is proved. The result supplies the missing lifting mechanism through canonical centres, rather than an unconditional terminating star-reduction algorithm.
