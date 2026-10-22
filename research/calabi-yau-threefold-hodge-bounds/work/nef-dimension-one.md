# Nef divisor of numerical dimension one

Date: 2026-10-12.

Status: derived restrictions and an explicit remaining obstruction. This note does not prove semiampleness from negative topological Euler characteristic in numerical dimension one. The unrestricted Hodge bound remains unresolved.

Update, 2026-10-22: [the newly accepted numerical-semiampleness input](accepted-semiampleness-branch-closure.md) makes every rational nef divisor in the target q=0 Calabi–Yau setting semiample. Nonsemiample residual cases discussed here are now excluded under that input; the earlier derivations are retained as historical conditional results. Cover, Hodge-transfer and other deductions that do not assume nonabundance remain in force.

## Result

Let $X$ be a smooth simply connected complex projective threefold with $K_X\simeq\mathcal O_X$. Let $D$ be a rational nef divisor with $\nu(D)=1$, and replace it by a Cartier multiple when necessary. Write $\rho=h^{1,1}(X)$ and $e=e(X)=2(\rho-h^{2,1}(X))$.

If $D$ is not semiample, the following restrictions hold simultaneously.

* Its nef dimension is $n(D)=3$, despite its numerical dimension being $\nu(D)=1$.
* Its orthogonal prime divisors $S$, defined by $D|_S\equiv0$, are finite in number, with $r\leq\rho-2$. Their numerical classes are independent modulo $\mathbb R D$.
* On a suitable very general smooth deformation retaining nonsemiampleness and nefness of $D$, every such surface has resolution irregularity at most one.
* Every closed positive current representing $c_1(D)$ has all Lelong numbers zero. The corresponding statement holds for pullbacks to resolutions.
* For every nonzero integer $m$, every cohomology group of $\mathcal O_X(mD)$ vanishes. For sufficiently large $|m|$, the remaining twisted-cotangent equation is

$$
\frac e2
=h^1\bigl(X,\Omega_X^1(mD)\bigr)
-h^2\bigl(X,\Omega_X^1(mD)\bigr).
$$

Thus $e<0$ forces persistent higher cohomology,

$$
h^2\bigl(X,\Omega_X^1(mD)\bigr)\geq-\frac e2>0
\qquad (|m|\gg0),
$$

without producing the sections needed for semiampleness. The orthogonal-surface geometry from [exceptional-surface.md](exceptional-surface.md) largely survives in this case; the Euler identity used there does not.

The obstruction has therefore become more specific: a hypothetical nonsemiample divisor has full nef dimension, no current with positive Lelong number, and potentially large twisted-cotangent $H^2$. No bound on this last group is obtained here.

## Nef reduction

The numerical dimension $\nu(D)$ is the largest $j$ with $D^j\not\equiv0$. The nef dimension $n(D)$ is the dimension of the target of the nef reduction: an almost holomorphic map whose general compact fibers are numerically trivial for $D$, while curves through a very general point that are not contracted have positive $D$-degree. Always $\nu(D)\leq n(D)$.

Two primary inputs settle the lower nef dimensions.

* [Bauer–Campana–Eckl–Kebekus–Peternell–Rams–Szemberg–Wotzlaw, §2.4.4, p. 7](https://arxiv.org/pdf/math/0106147): if $n(D)=1$, the nef reduction is a morphism to a curve and $D$ is numerically equivalent to the pullback of an ample rational divisor.
* [Chaudhuri, Corollary 3(1), p. 418](https://www.numdam.org/item/10.5802/crmath.420.pdf): for a projective klt pair $(X,B)$ with an effective representative $K_X+B\geq0$, a nef Cartier divisor $L$ such that $K_X+B+L$ is nef of nef dimension two is numerically equivalent to a semiample divisor. Apply this with $K_X=B=0$ and $L$ a Cartier multiple of $D$.

Because $H^1(X,\mathcal O_X)=0$, numerical equivalence of rational divisors implies rational linear equivalence. Indeed, a numerically trivial line bundle belongs to the torsion extension of $\operatorname{Pic}^0(X)$, and a multiple is trivial. Consequently numerical semiampleness gives semiampleness here.

If $n(D)=2$, numerical semiampleness would imply $\nu(D)=n(D)=2$, contradicting $\nu(D)=1$. Thus this combination cannot occur, even before using $H^1(\mathcal O_X)=0$. If $n(D)=1$, the first input makes $D$ semiample. We conclude

$$
D\text{ nonsemiample},\quad\nu(D)=1
\quad\Longrightarrow\quad n(D)=3.
$$

This conclusion does not mean that $D$ is strictly nef. Curves of degree zero may still occur on proper subvarieties; what is excluded is a degree-zero curve through a very general point. In particular, the almost holomorphic nef reduction provides no lower-dimensional target in the remaining case.

## Orthogonal surface

The next argument is a deduction specific to the nonsemiample case. It does not assume any Euler sign.

Fix a very ample divisor $H$. The bilinear form

$$
Q_H(A,B)=A\cdot B\cdot H
$$

on $N^1(X)_{\mathbb R}$ has signature $(1,\rho-1)$. Since $D^2H=0$ and $DH^2>0$, $D$ is a nonzero isotropic vector. Hence $Q_H$ is negative semidefinite on $D^\perp$, with kernel exactly $\mathbb RD$.

An effective nonzero rational divisor cannot be numerically proportional to $D$. Such proportionality has positive rational coefficient, as seen by intersecting with $H^2$; numerical equivalence would then give an effective positive multiple of $D$. This contradicts [Lazić–Oguiso–Peternell, Proposition 2.2(i)](https://arxiv.org/html/1601.01273#S2), or directly threefold log abundance.

For a prime $S$ with $D|_S\equiv0$, we have $Q_H(D,S)=0$. The equality case $S^2H=0$ would imply $S\equiv aD$ and is therefore excluded. Thus

$$
S^2H<0.
$$

In fact $|mS|=\{mS\}$ for every positive integer $m$: any effective member must contain $S$, since otherwise its intersection with $S\cdot H$ would be nonnegative, contradicting $mS^2H<0$. Subtract $S$ and repeat. In particular $S$ is nonmovable.

To bound the number of such surfaces, suppose that finitely many distinct orthogonal primes have a nontrivial relation modulo $\mathbb RD$. Since all classes are rational, one can choose a rational relation and split it as

$$
A-B\equiv\lambda D,
$$

where $A,B$ are effective rational combinations of the primes with no common component. If one side is zero, this gives an effective divisor proportional to $D$, already excluded. Otherwise

$$
A^2H=ABH\geq0,
\qquad
ADH=0.
$$

Negative semidefiniteness gives $A^2H\leq0$, so equality holds. The equality case forces $A\equiv aD$, giving the same contradiction. Thus every finite collection of orthogonal primes is independent modulo $\mathbb RD$. Since

$$
\dim\bigl(D^\perp/\mathbb RD\bigr)=\rho-2,
$$

there are at most $\rho-2$ such primes in total. This proves both finiteness and the claimed bound without constructing a good model.

The deformation argument in [exceptional-surface.md](exceptional-surface.md) applies with $\nu(D)=1$ as well: extend $D,H$ on the full Kuranishi germ, exclude the countably many loci where a positive multiple of $D$ becomes effective, exclude negative-degree relative Hilbert components, and choose Wilson-general moduli. The identities $D_t^2=0$ and $D_tH_t^2>0$ persist. Hence $D_t$ remains nef of numerical dimension one and nonsemiample.

On that fiber, every orthogonal prime is a persistent nonmovable surface. [Wilson, §2 and Definition 2.1](https://arxiv.org/html/1706.01268v8#S2), together with the surface classification used in the preceding note, gives

$$
q(\widetilde S_j)\leq1.
$$

The missing implication is not this irregularity bound. [Liu–Svaldi, Theorem 1.3](https://arxiv.org/html/2010.12233) explicitly assumes numerical dimension two, so its formula $e/2=\sum_j(1-q(\widetilde S_j))$ cannot be substituted here. Even when $\rho=2$ and the argument above gives no orthogonal primes at all, it supplies no equation $e=0$ in numerical dimension one.

## Current and cohomology

[Lazić–Oguiso–Peternell, Theorem 3.8](https://arxiv.org/html/1601.01273#S3) gives a useful equivalent formulation in this setting:

$$
D\text{ semiample}
\quad\Longleftrightarrow\quad
\text{some positive current in }c_1(D)\text{ has a positive Lelong number}.
$$

For the forward direction, divide the integration current of an effective member of $|mD|$ by $m$. Such a member is nonzero because $\nu(D)=1$. For the reverse direction, a sufficiently large positive integer multiple of the current has a nontrivial multiplier ideal by the local integrability criterion. The cited theorem applied to the corresponding multiple of $D$ makes it semiample.

Thus a nonsemiample $D$ has zero Lelong numbers for every positive representative, not merely for a current with minimal singularities. [Höring–Lazić–Lehn, Theorem 7.5 and Remark 7.6](https://arxiv.org/html/2508.14634v2#S7) extend this restriction to every positive representative of the pullback class on every resolution. Their relevant hypotheses hold because $X$ is projective, smooth, non-uniruled, and $D-K_X=D$ is nef of numerical dimension one. Numerical effectivity would imply rational linear effectivity here and then semiampleness.

The same older paper supplies more than the vanishing of sections. [Lazić–Oguiso–Peternell, Proposition 3.4 and Corollary 3.7](https://arxiv.org/html/1601.01273#S3) imply, for sufficiently large positive $m$,

$$
H^q(X,\mathcal O_X(mD))=0\quad\text{for every }q,
$$

and, for sufficiently large $|m|$,

$$
H^0(X,\Omega_X^p(mD))=0\quad(0\leq p\leq3).
$$

Serre duality extends the first vanishing to sufficiently large negative $m$ and gives $H^3(X,\Omega_X^p(mD))=0$ for sufficiently large $|m|$.

The subsequent extension argument in [Negative twist and Bott obstruction](nef-extension-bott.md) strengthens the line-bundle statement to $H^q(X,\mathcal O_X(mD))=0$ for every $q$ and every $m\ne0$. It first proves $H^1(X,\mathcal O_X(-mD))=0$ for every $m>0$, using the nef rank-two extension and the equality filtration theorem on the simply connected variety. Nonabundance, $c_2(X)D=0$, Riemann–Roch, and Serre duality give the remaining groups. The twisted-cotangent vanishings above remain asymptotic.

Nonsemiampleness also gives $c_2(X)D=0$. Hirzebruch–Riemann–Roch therefore reads

$$
\chi\bigl(X,\Omega_X^1(mD)\bigr)=-\frac e2,
\qquad
\chi\bigl(X,\Omega_X^2(mD)\bigr)=\frac e2.
$$

Combining these identities with the degree-zero and degree-three vanishings yields

$$
h^2(\Omega_X^1(mD))-h^1(\Omega_X^1(mD))=-\frac e2,
$$

$$
h^2(\Omega_X^2(mD))-h^1(\Omega_X^2(mD))=\frac e2.
$$

This is the exact place where a negative Euler characteristic remains possible in the argument. The forced group is $H^2(\Omega_X^1(mD))$, whereas known nonvanishing criteria require degree-zero sections of differential tensors.

## Failed bridge

Three tempting substitutions do not resolve the residual cohomology.

* The Euler hypothesis in [Höring–Lazić–Lehn, Theorem C](https://arxiv.org/html/2508.14634v2) is $\chi(X,\mathcal O_X)\neq0$. Here $\chi(X,\mathcal O_X)=1-0+0-1=0$, independently of the topological Euler characteristic. Their Theorem 7.1 instead requires twisted differential-tensor sections for infinitely many powers; the displayed $H^2$ does not meet that hypothesis.
* Hard Lefschetz with multiplier ideals maps differential sections to cohomology of a line bundle, as used in the proof of [LOP, Corollary 3.7](https://arxiv.org/html/1601.01273#S3). Its target is not $H^2(\Omega_X^1(mD))$. Universally trivial multiplier ideals are therefore consistent with line-bundle acyclicity and the nonzero twisted-cotangent group.
* The dimension-two logarithmic-differential method needs positivity of $D$ on an ample surface. Here $(D|_H)^2=D^2H=0$ on every such surface, so the required bigness or ampleness is impossible. Smooth deformation preserves this obstruction.

The foliation route needs additional input as well. [Koike](https://arxiv.org/abs/2110.04864) constructs a holomorphic foliation on a suitable domain under the stronger assumption that a numerical-dimension-one class has at least two smooth semipositive representatives. Nefness and vanishing of Lelong numbers do not provide those smooth representatives in this argument, and a foliation on a domain does not itself supply a projective quotient with algebraic leaves.

## Rational curve and contraction

There is an elementary reason why the familiar rational-curve construction does not lower $n(D)$. Let $H$ be ample, set

$$
t_0=\frac{H^3}{3H^2D},
\qquad
N_t=H-tD,
$$

and let $\tau>0$ be the first nef threshold along this ray. Since $D^2=0$,

$$
N_t^3=H^3-3tH^2D,
$$

so $\tau\leq t_0$.

If $\tau=t_0$, then $N_{t_0}$ is rational nef with

$$
N_{t_0}^3=0,
\qquad
N_{t_0}^2D=H^2D>0,
\qquad
c_2(X)N_{t_0}=c_2(X)H>0.
$$

It has numerical dimension two and is semiample, hence gives a genus-one fibration. This puts $X$ in the bounded fibered class, although it need not make $D$ semiample.

If $\tau<t_0$, the class $N_\tau$ is nef and big. The nef cone is locally rational polyhedral there, so $\tau$ is rational; a Cartier multiple of $N_\tau$ gives a birational contraction by the basepoint-free theorem. The relevant cone statement is recalled in [Wilson, §1](https://arxiv.org/html/1706.01268v8#S1).

In either case, every curve $C$ contracted by this morphism satisfies

$$
D\cdot C=\frac{H\cdot C}{\tau}>0.
$$

Thus these contractions produce positive-degree curves for $D$, not the null curves required to reduce its nef dimension. In particular, if $X$ has no fibration, the first case is excluded for every ample $H$, leaving a birational contraction before reaching the cubic-zero class. This also explains concretely why a rational-curve theorem is insufficient for the desired fibration conclusion.

## Remaining question

For the numerical-dimension-one branch, the present argument establishes neither

$$
e(X)<0\quad\Longrightarrow\quad D\text{ semiample}
$$

nor an upper bound for $h^{2,1}$ at fixed $\rho$. It reduces either objective to a more precise problem: obtain a current with one positive Lelong number, or control the groups $H^2(X,\Omega_X^1(mD))$, for a nef divisor with $\nu(D)=1$, $n(D)=3$, and no effective positive multiple. Passing to general moduli already controls the orthogonal surfaces and does not supply either missing input.
