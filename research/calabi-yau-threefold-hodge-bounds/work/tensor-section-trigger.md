# Differential tensor section trigger

Date: 2026-10-12.

Status: derived section criteria and restrictions, with complete arguments below. They do not prove the existence of the required sections and do not resolve nef semiampleness or unrestricted Hodge boundedness. Independent review remains pending.

## Result

Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=0$. Let $D$ be a nef Cartier divisor with $\nu(D)=1$. An effective tensor representation $E$ of $\Omega_X^1$ means a vector bundle obtained by tensor, symmetric and exterior powers and direct summands; the examples needed here are $\operatorname{Sym}^m\Omega_X^p$. Write $R=\operatorname{rank}E$.

For every positive integer $k$, the following is a semiampleness criterion:

$$
h^0(X,E\otimes\mathcal O_X(kD))\geq R
\quad\Longrightarrow\quad D\text{ is semiample}.
$$

More precisely, having more sections than the generic rank of their evaluation map is already sufficient. Consequently a nonsemiample $D$ satisfies, simultaneously for every $m,k\geq1$,

$$
h^0\bigl(X,\operatorname{Sym}^m\Omega_X^1\otimes\mathcal O_X(kD)\bigr)
\leq\binom{m+2}{2}-1.
$$

There is also a criterion using one section, without assuming $\nu(D)=1$. For any nef Cartier $D$ and $k>0$, if

$$
s\in H^0(X,\operatorname{Sym}^m\Omega_X^1\otimes\mathcal O_X(kD))
$$

has generic value outside the $\operatorname{SL}_3$ nullcone, then $D$ is semiample. In particular this holds if $m\geq2$ and its generic ternary form defines a smooth plane curve. For $m=2$, a generically nondegenerate twisted quadratic differential suffices.

The first criterion controls the number of sections. The second controls the invariant polynomials of an individual tensor. Neither follows from the residual higher cohomology in [nef-dimension-one.md](nef-dimension-one.md).

## Numerical dimension one bridge

The input is [Lazić–Peternell, Theorem 6.1](https://epiga.episciences.org/4276/pdf): if a nef rational divisor $L$ has numerical dimension one and

$$
L\sim_{\mathbb Q}N+P,
\qquad
0\neq N\geq0,
\qquad
P\text{ pseudoeffective},
$$

then $L$ has an effective rational numerical representative.

Here $H^1(X,\mathcal O_X)=0$ makes numerical equivalence of rational divisors imply rational linear equivalence: numerically trivial line bundles are torsion modulo $\operatorname{Pic}^0(X)$, which vanishes. Thus the displayed decomposition, for a positive multiple of $D$, forces $\kappa(D)\geq0$.

On a smooth threefold with $K_X\sim0$, nef effectivity implies semiampleness by threefold log abundance. Explicitly, choose $0\neq A\in|aD|$ and a sufficiently small positive rational $\epsilon$ for which $(X,\epsilon A)$ is klt. Its nef adjoint $K_X+\epsilon A\sim_{\mathbb Q}\epsilon aD$ is semiample.

In particular a nonsemiample $D$ cannot admit such a decomposition with a nonzero effective summand.

## Evaluation determinant

The relevant generic semipositivity statement is [Lazić–Peternell, Theorem 2.10](https://epiga.episciences.org/4276/pdf): every torsion-free quotient of a tensor power of $\Omega_X^1$ has pseudoeffective first Chern class when $K_X$ is pseudoeffective. It applies to quotients of effective tensor representations, since these are direct summands of the corresponding tensor constructions in characteristic zero.

Fix $k>0$ and put

$$
V=H^0(X,E(kD)),
\qquad
M=\operatorname{im}(V\otimes\mathcal O_X\longrightarrow E(kD)),
\qquad
r=\operatorname{rank}M.
$$

Assume $V\neq0$. The torsion-free sheaf $M$ is globally generated, and $H^0(X,M)=V$.

Suppose $\dim V>r$. The determinant statement [Lazić–Peternell, Proposition 2.9](https://epiga.episciences.org/4276/pdf) gives

$$
h^0(X,\det M)\geq2.
$$

Write $\det M\simeq\mathcal O_X(N)$ with $N$ a nonzero effective divisor. Let $\overline M$ be the saturation of $M$ in $E(kD)$. Then

$$
\det\overline M\simeq\mathcal O_X(N+A)
$$

for an effective divisor $A$. Taking the determinant of $\overline M(-kD)\subset E$ gives the saturated line inclusion

$$
\mathcal O_X(N+A-rkD)\longrightarrow\bigwedge^rE.
$$

It is saturated in codimension one because $\overline M(-kD)$ is saturated in $E$; saturation across higher codimension does not alter the determinant line. The quotient is therefore taken torsion-free.

The trivialization of $K_X=\det\Omega_X^1$ reduces its structure group to $\operatorname{SL}_3$. The determinant of every tensor representation of this group is trivial, so $\det E$ and $\det(\bigwedge^rE)$ are trivial. Taking the quotient determinant and applying generic semipositivity shows that

$$
P:=rkD-N-A
$$

is pseudoeffective. Consequently

$$
rkD=N+(A+P)
$$

is a decomposition to which the numerical-dimension-one bridge applies. This proves semiampleness whenever $\dim V>r$.

Now suppose $\dim V\geq R$. If $r<R$, the preceding argument applies. If $r=R$, choose $R$ sections independent at the generic point. Their determinant is a nonzero section of

$$
\det(E(kD))\simeq\mathcal O_X(RkD),
$$

which again makes $D$ semiample. This proves the stated threshold $h^0\geq R$.

In the nonsemiample case the same proof gives a slightly more geometric statement: the global sections are linearly independent at the generic point and their number is at most $R-1$. Applied to symmetric powers of the rank-three cotangent bundle, it gives the simultaneous quadratic bound in the opening statement.

## Divisorial zero

Under the same numerical-dimension-one and nonsemiampleness assumptions, an individual nonzero section of $E(kD)$ has no divisorial zero.

Indeed, if its divisorial zero is $0\neq A\geq0$, saturation gives

$$
\mathcal O_X(A-kD)\longrightarrow E.
$$

The quotient determinant shows that $kD-A$ is pseudoeffective, since $\det E$ is trivial. Thus $kD=A+(kD-A)$ is a prohibited decomposition.

This assertion concerns divisorial zeros on $X$. It does not exclude a zero scheme of codimension at least two. Pulling the section to a blowup and replacing the pulled-back cotangent bundle by the new cotangent bundle introduces canonical exceptional terms, so the same proof does not automatically eliminate point zeros.

## Projectivized cotangent

Let

$$
\pi:Y=\mathbb P(\Omega_X^1)\longrightarrow X,
\qquad
\xi=c_1(\mathcal O_Y(1)),
$$

with the convention $\pi_*\mathcal O_Y(a)=\operatorname{Sym}^a\Omega_X^1$ for $a\geq0$. For a fixed positive rational $t$, take positive integers $a$ divisible enough that $at$ is integral. The simultaneous bound yields

$$
h^0\bigl(Y,\mathcal O_Y(a\xi+at\pi^*D)\bigr)
\leq\binom{a+2}{2}-1.
$$

Therefore, in the nonsemiample numerical-dimension-one case,

$$
\kappa(Y,\xi+t\pi^*D)\leq2.
$$

In particular $\xi+t\pi^*D$ is not big on the fivefold $Y$. This conclusion allows the tensor exponent and the divisor twist to grow together. It is stronger than applying eventual vanishing separately to each fixed tensor exponent.

The latter fixed-exponent statement is already [Lazić–Peternell, Theorem 8.1](https://epiga.episciences.org/4276/pdf): infinitely many nonzero twists of one fixed cotangent tensor power force nonvanishing for $D$ in this threefold setting. It does not by itself give the simultaneous estimate above.

## Invariant of one tensor

Fix a nowhere-zero holomorphic three-form. Local cotangent frames preserving it have transition functions in $\operatorname{SL}_3$. Let $W$ be a tensor representation and let

$$
P:W\longrightarrow\mathbb C
$$

be a homogeneous $\operatorname{SL}_3$-invariant polynomial of positive degree $d$. For a section $s\in H^0(X,W(\Omega_X^1)\otimes\mathcal O_X(kD))$, evaluation gives a globally defined section

$$
P(s)\in H^0(X,\mathcal O_X(dkD)).
$$

The reason is explicit: the invariant removes the cotangent transition matrix, while homogeneity raises the line-bundle transition to its $d$th power. If $P(s)$ is nonzero, nef effectivity makes $D$ semiample. This argument needs no numerical-dimension assumption.

The nullcone is the common zero locus of all homogeneous invariant polynomials of positive degree. Thus every twisted tensor of a nonsemiample $D$ must take its generic value in this nullcone.

For ternary forms of degree $m\geq2$, the discriminant is such an invariant and has degree $3(m-1)^2$. It vanishes exactly on singular plane curves; see [Lachaud–Ritzenthaler–Zykin, Proposition 3.1.1](https://citeseerx.ist.psu.edu/document?doi=e6a97ea40c21c5447c3addf06a9d8a6f76426827&repid=rep1&type=pdf). Consequently a generically smooth twisted ternary form gives

$$
0\neq\operatorname{Disc}(s)\in
H^0\bigl(X,\mathcal O_X(3k(m-1)^2D)\bigr).
$$

For $m=2$ this is just the determinant of a symmetric matrix, a section of $\mathcal O_X(3kD)$. Nonsemiampleness forces its rank to be at most two at the generic point. The kernel defines a rational distribution, but no algebraicity or integrability statement follows from that observation alone.

## Pseudoeffectivity gap

The projectivized estimate does not prove that $\xi+t\pi^*D$ is outside the pseudoeffective cone. A pseudoeffective divisor can have Iitaka dimension below its numerical dimension, or no sections at all.

[Höring–Peternell, Theorem 1.1](https://arxiv.org/pdf/1710.06183) gives a flatness conclusion for a pseudoeffective sheaf whose symmetric powers satisfy stability hypotheses and whose slope is zero with respect to an ample polarization. Their Theorem 1.6 excludes pseudoeffectivity of the untwisted cotangent bundle of a simply connected Calabi–Yau manifold.

For the twist $E_t=\Omega_X^1(tD)$, however, every ample $H$ satisfies

$$
c_1(E_t)H^2=3tDH^2>0.
$$

The required zero slope fails. Although $D^2\equiv0$ gives $c_2(E_t)=c_2(X)$ and $c_1(E_t)^2=0$, these identities do not restore that hypothesis.

The same issue appears inside their proof. On the general restriction curve, zero degree makes a nonnegative intersection term vanish and contradicts symmetric-power stability. For $E_t$ the corresponding top tautological intersection is the positive number $3tD\cdot C$, so the vanishing step is unavailable. Sending ample polarizations toward $D$ would additionally require estimates uniform in the varying restriction construction and restricted base locus; the theorem supplies no such estimate.

Thus two concrete targets remain: produce a tensor meeting the section-count or invariant criterion, or prove a new nonvanishing statement for the boundary pseudoeffective class $\xi+t\pi^*D$. The existing higher-cotangent cohomology and the cited stability theorem establish neither.


## Foliation from a one-form

The preceding restrictions sharpen the actual one-form route. Suppose $D$ has numerical dimension one and is nonsemiample, and suppose

$$
0\neq\omega\in H^0(X,\Omega_X^1(kD))
\qquad(k>0).
$$

Then $\omega$ defines a rank-two foliation $\mathcal F$ with

$$
K_{\mathcal F}\simeq\mathcal O_X(kD).
$$

Moreover, $\mathcal F$ is canonical, has nondicritical singularities, and is not algebraically integrable. Thus canonical foliation singularities are a consequence of nonabundance here; algebraicity remains the missing implication.

First, $\omega$ has no divisorial zero by the earlier argument. Its kernel in $T_X$ is saturated and its normal determinant is $\mathcal O_X(kD)$. Locally the Frobenius obstruction transforms quadratically under a change of trivialization, so

$$
\omega\wedge d\omega\in
H^0(X,K_X\otimes\mathcal O_X(2kD))
=H^0(X,\mathcal O_X(2kD)).
$$

This space is zero. Hence the kernel is integrable, and $K_X\sim0$ gives the displayed canonical bundle formula.

For the singularity statement, use [Cascini–Spicer, Theorem 11.1](https://spiral.imperial.ac.uk/server/api/core/bitstreams/a1eed22a-9502-4d85-8d98-bffa7c3e3fb1/content), also stated as Theorem 1.5: there is a projective birational morphism $\pi:Y\to X$ with $Y$ $\mathbb Q$-factorial and klt, transformed foliation $\mathcal G$ canonical, and

$$
K_{\mathcal G}+E=\pi^*K_{\mathcal F},
\qquad E\geq0.
$$

Since $Y$ is birational to $X$, it is not uniruled. Their Lemma 2.21 therefore makes $K_{\mathcal G}$ pseudoeffective.

Choose a smooth projective resolution $\rho:W\to Y$ and write $p=\pi\rho$. If $E\neq0$, then

$$
p^*(kD)=\rho^*E+\rho^*K_{\mathcal G}
$$

decomposes the nef numerical-dimension-one divisor $p^*(kD)$ into a nonzero effective rational divisor and a pseudoeffective rational divisor. The numerical-dimension-one bridge applies on $W$ as well: $H^1(W,\mathcal O_W)=0$ by birational invariance, and $\kappa(W,p^*D)=\kappa(X,D)=-\infty$. This is a contradiction, so $E=0$.

The terminalization is consequently crepant for the foliation. Computing discrepancies on any common higher resolution now shows that $\mathcal F$ is canonical. [Cascini–Spicer, Theorem 11.3](https://spiral.imperial.ac.uk/server/api/core/bitstreams/a1eed22a-9502-4d85-8d98-bffa7c3e3fb1/content), also Theorem 1.6, then gives nondicriticality.

Finally, suppose $\mathcal F$ were algebraically integrable. Its rational first integral $f:X\dashrightarrow C$ to a smooth projective curve descends to a morphism by nondicriticality. More explicitly, after resolving indeterminacy, each exceptional fiber is tangent to the pulled-back foliation and is contracted by the first integral; rigidity descends the morphism. This is exactly the first part of the proof of Cascini–Spicer, Lemma 12.3, and this descent argument does not use the numerically trivial canonical-class hypothesis of that lemma.

After Stein factorization, let $S$ be a smooth general fiber. Then

$$
(kD)|_S=K_{\mathcal F}|_S=K_S\simeq\mathcal O_S.
$$

For an ample $H$,

$$
D^2H=S^2H=DSH=0.
$$

The Hodge index theorem for the form $A B H$ makes the nonzero nef classes $D$ and $S$ proportional. They are rational, so $D\equiv aS$ for a positive rational $a$. Vanishing of $\operatorname{Pic}^0(X)$ upgrades this to $D\sim_{\mathbb Q}aS$, proving semiampleness and contradicting the assumption.

This argument establishes canonical nondicritical singularities for a hypothetical one-form, but does not establish simple singularities, supply such a form, or prove algebraic integrability. It does not apply the classification of foliations with numerically trivial canonical class: here $K_{\mathcal F}=kD$ has numerical dimension one.

Subsequent deductions narrow the residual case. Under $c_2(X)D=0$, [Foliation Chern defect](foliation-chern-defect.md) expresses the Euler number through the pure singular curve and an even point defect, and bounds the curve's ample degree by $c_2H$. If every singularity is additionally simple, [Simple foliation multiple curve](simple-foliation-multiple-curve.md) proves $\lambda=0$ and $\chi(\mathcal O_C)\le c_2H$, including nonreduced curves. [Kupka scheme adjunction](kupka-scheme-adjunction.md) gives zero Euler contribution for the full scheme of a compact everywhere-Kupka component. These statements do not control nonsimple canonical points. The local terminal examples and fixed-quintic global examples in [Isolated foliation defect](isolated-foliation-defect.md) show that canonicity alone cannot bound defect; the global examples have normal numerical dimension three and do not resolve the residual dimension-one case.

If $X$ is additionally simply connected, [Negative twist and Bott obstruction](nef-extension-bott.md) proves $H^q(X,\mathcal O_X(mD))=0$ for every $q$ and every $m\ne0$ in the $c_2(X)D=0$ branch. The Bott class forces a nonempty singular curve with at least one connected component that cannot be analytically contracted as a whole exceptional set. [Persistent Kupka curve](persistent-kupka-curve.md) identifies its pure-curve Koszul class and forces at least one generically Kupka component. Independently, [Singular invariant surface](singular-invariant-surface.md) shows that every invariant prime divisor has uniruled normalization, including arbitrary singular divisors. These restrictions do not yet bound the combined curve and point defect.

[Foliation pullback exclusion](foliation-pullback-exclusion.md), [Closed form cover exclusion](closed-form-cover-exclusion.md), and [Foliation modular exclusion](foliation-modular-exclusion.md) together exclude every singular transversely projective structure, including structures with a polar divisor. The missing step is to produce such a structure for an arbitrary residual foliation, or otherwise control its nonsimple singularities. Neither follows merely from the line-bundle cohomology vanishing.

A local residue argument does not close that gap either. The simple logarithmic forms $y\,dx+x\,dy$ and $2y\,dx+x\,dy$ on a transverse surface, pulled back to its product with a curve, give canonical nondicritical threefold foliations by Cascini–Spicer, Definition 2.8, Lemma 2.9, Remark 2.13, and Lemma 2.14. Their transverse vector fields are respectively $x\partial_x-y\partial_y$ and $x\partial_x-2y\partial_y$. The Baum–Bott residue $(\operatorname{tr}Dv)^2/\det Dv$ is respectively zero and $-1/2$. See [Corrêa–Lourenço, Theorem 1.2](https://arxiv.org/abs/1612.05787) and [Fernández-Pérez–Mol, §3.1](https://arxiv.org/abs/1703.01119) for the residue formula and setting. Thus a vanishing square of the normal class cannot remove the singular curve by a claimed positive-residue budget. These local examples are not constructions of a global nonabundant Calabi–Yau foliation.
