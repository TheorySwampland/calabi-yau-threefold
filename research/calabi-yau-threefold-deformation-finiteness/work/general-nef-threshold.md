# General nef threshold and the adjoint obstruction

Date: 2026-10-22. Status: derived general reduction and obstruction, using the accepted numerical-semiampleness theorem. No uniform bound on the minimum ample cube, and no proof or counterexample to the original deformation-finiteness proposition, is obtained.

## Result

The [general semiampleness reduction](general-semiample-reduction.md) leaves the deformation-invariant nonfibered class \(\mathcal N\), in which every nonzero rational nef divisor is big. This note tests whether nef thresholds and birational extraction can produce a rational nef divisor of cube zero outside a bounded-volume collection.

Three additional conclusions hold uniformly over the original class \(\mathcal C\):

* Every nonzero real nef cube-zero class on \(X\in\mathcal N\) lies outside the actual effective cone, and outside the class of nef adjoints with a generalized log-canonical NQC presentation. Pseudoeffectivity, which every nef class has, is insufficient.
* An irrational cube-zero endpoint of a pencil of rational ample classes has numerical dimension two and is a simple algebraic root of degree two or three. Ordinary or generalized adjoint threshold rationality cannot reach this endpoint by starting beyond it.
* On a point blowup, the exceptional canonical divisor gives a quantitative obstruction to applying the accepted adjoint theorem at the cube-zero Seshadri boundary. Even an already semiample divisor at that boundary can define a higher-genus fibration which does not descend to the Calabi–Yau threefold.

The last issue is demonstrated by one uniform construction valid on every very ample polarized member, rather than by checking a construction format for Calabi–Yau threefolds.

## A rational ample pencil

Let \(X\in\mathcal C\), let \(A,B\in N^1(X)_{\mathbb Q}\) be ample, and set

\[
\tau=\sup\{t\ge0:A-tB\text{ is nef}\},\qquad D=A-\tau B.
\tag{1}
\]

The threshold is finite and positive, and \(D\) is nef. Exclude the uninformative case \(D=0\), which can occur when \(A,B\) are proportional.

**Proposition.** If \(D^3=0\) and \(\nu(D)=1\), then \(\tau\in\mathbb Q\). Consequently \(X\) admits a fibration onto a curve. If \(\tau\) is irrational and \(D^3=0\), then \(\nu(D)=2\), and \(\tau\) is a simple algebraic root of degree two or three.

**Proof.** Consider

\[
p(t)=(A-tB)^3
=A^3-3tA^2B+3t^2AB^2-t^3B^3\in\mathbb Q[t].
\tag{2}
\]

This is a cubic, since \(B^3>0\). If \(\nu(D)=1\), then

\[
p(\tau)=0,\qquad p'(\tau)=-3B\cdot D^2=0.
\tag{3}
\]

Were \(\tau\) irrational, its irreducible minimal polynomial over \(\mathbb Q\) would have degree at least two. Its square would divide \(p\), contradicting \(\deg p=3\). Hence \(\tau\) is rational. The resulting nonzero rational nef class \(D\) is semiample by the accepted input; its numerical dimension gives a one-dimensional base. Conversely, an irrational root cannot be repeated, and \(D\ne0\) with \(D^3=0\) has numerical dimension one or two. This proves the remaining assertions. \(\square\)

If instead \(D^3>0\), the local rational polyhedrality of the nef cone inside the big cone makes \(\tau\) rational. This is the local cone input used in the [general cone endpoint argument](general-cone-endpoint.md). Thus, on \(X\in\mathcal N\), any nonzero endpoint in (1) is either a rational big contraction class or an irrational numerical-dimension-two class of the precise algebraic type above. The statement concerns rational two-dimensional pencils; an arbitrary real boundary class need not lie in such a pencil.

## Why adjoint rationality does not cross the endpoint

**Lemma.** If the endpoint \(D\) in (1) has \(D^3=0\), then

\[
D-\epsilon B\notin\overline{\operatorname{Eff}}(X)
\qquad\text{for every }\epsilon>0.
\tag{4}
\]

**Proof.** Otherwise \(D=\epsilon B+(D-\epsilon B)\) would be the sum of an ample and a pseudoeffective class, hence big. A nef big class has positive cube, contrary to the assumption. \(\square\)

On a smooth \(K\)-trivial projective variety, an admissible generalized adjoint

\[
T=K_X+\Delta+M_X,
\qquad \Delta\ge0,
\tag{5}
\]

is pseudoeffective when \(M_X\) is the pushforward of a globally nef divisor on a projective birational model. Indeed, a nef divisor is pseudoeffective, pushforward preserves pseudoeffectivity, and \(K_X\equiv0\). It follows that

\[
T+\lambda H\text{ is big whenever }H\text{ is ample and }\lambda>0.
\tag{6}
\]

The generalized scaling theorem does supply rationality of a positive ample threshold for rational data: under its NQC generalized log-canonical hypotheses, a non-nef adjoint has a negative extremal ray on which the threshold vanishes, giving \(\lambda=-T\cdot C/(H\cdot C)\). The relevant statement is [Han–Li, Weak Zariski decompositions and log terminal models for generalized polarized pairs, version 2, Lemma 3.19, printed p. 18](https://arxiv.org/pdf/1806.01234v2).

But (4) prevents any class beyond the non-big endpoint from having representation (5), and (6) makes every positive ample-scaling endpoint arising from (5) big. The obstruction is an incompatible hypothesis, not a missing termination theorem. Taking rational ample approximations from inside the nef cone also does not create a contraction: those approximations are already ample.

These statements are absolute over a point. A divisor which is only relatively nef over another base need not be globally pseudoeffective; replacing global nefness by relative nefness would change the hypotheses and would require a separate argument returning to the original projective threefold.

## Effective real boundary is already enough

Write \(\operatorname{Eff}_{\mathbb R}(X)\) for classes of finite effective real divisors; no closure is taken.

**Proposition.** If \(X\in\mathcal C\) has a nonzero real nef class \(D\) with \(D^3=0\) and \(D\in\operatorname{Eff}_{\mathbb R}(X)\), then \(X\) is fibered. More generally, the same conclusion holds if a positive multiple of \(D\) is numerically an adjoint of an NQC generalized log-canonical pair on \(X\).

**Proof.** The rational-polytope theorem [Han–Li, Proposition 3.16, printed p. 16](https://arxiv.org/pdf/1806.01234v2) expresses a nef adjoint of an NQC generalized log-canonical pair on a \(\mathbb Q\)-factorial klt variety as a positive convex combination of nef rational Cartier adjoints. Applied to the assumed presentation, it yields

\[
cD\equiv\sum_{i=1}^m a_iL_i,
\qquad c>0,\quad a_i>0,\quad L_i\in\operatorname{Nef}(X)\cap N^1(X)_{\mathbb Q}.
\tag{7}
\]

Every mixed intersection of nef classes is nonnegative. Thus \(0=(cD)^3\ge a_i^3L_i^3\), so each \(L_i^3=0\). At least one \(L_i\) is nonzero, since \(D\ne0\). The accepted numerical-semiampleness result on the original \(K\)-trivial \(X\), together with \(\operatorname{Pic}^0(X)=0\), makes that \(L_i\) semiample and gives the required fibration.

For the effective-real assertion, choose \(E\ge0\) with \(E\equiv D\). Its support is finite. For sufficiently small \(\epsilon>0\), \((X,\epsilon E)\) is klt, and its adjoint \(K_X+\epsilon E\equiv\epsilon D\) is nef. Apply the same polytope theorem with zero nef part. \(\square\)

In particular,

\[
X\in\mathcal N\quad\Longrightarrow\quad
\bigl(\operatorname{Nef}(X)\cap\{D^3=0\}\bigr)\setminus\{0\}
\ \cap\ \operatorname{Eff}_{\mathbb R}(X)=\varnothing.
\tag{8}
\]

All these classes are nevertheless pseudoeffective. The substantive missing step is therefore finite effective representation, not merely obtaining a closed positive current or a limit of effective classes. Likewise, replacing rational nef data by an NQC real presentation does not enlarge the residual non-big sector: a nef adjoint with that presentation would already yield a rational fibration class by (7).

## Canonical discrepancy on a blowup

The Seshadri threshold of an ample divisor \(A\) at a point is the maximal \(t\) for which \(\pi^*A-tE\) is nef on the point blowup; see [Cascini–Nakamaye, Seshadri constants on smooth threefolds, Definition 1.1](https://wwwf.imperial.ac.uk/~pcascini/Papers/seshadri.pdf). Its cube-zero endpoint occurs only when this threshold attains the volume bound. The following obstruction also covers weighted multipoint versions.

Let \(\pi:Y\to X\) blow up distinct points \(x_1,\ldots,x_r\) on \(X\in\mathcal C\), with exceptional divisors \(E_i\simeq\mathbb P^2\). For positive real numbers \(t_i\), suppose

\[
D=\pi^*A-\sum_{i=1}^rt_iE_i
\quad\text{is nef and }D^3=0.
\tag{9}
\]

The blowup formula and intersection ring give

\[
K_Y=2\sum_iE_i,
\quad E_i^3=1,
\quad (\pi^*A)^2E_i=\pi^*A\,E_i^2=0,
\tag{10}
\]

and intersections between different exceptional divisors vanish. Consequently

\[
D^3=A^3-\sum_it_i^3=0,
\qquad D^2E_i=t_i^2,
\qquad D^2K_Y=2\sum_it_i^2>0.
\tag{11}
\]

**Proposition.** No positive multiple of \(D\) in (9) is numerically equivalent to

\[
K_Y+\Delta+M_Y,
\qquad\Delta\ge0,
\tag{12}
\]

where \(M_Y\) is the pushforward of a globally nef real divisor from any projective birational model of \(Y\). In particular, the accepted numerical-semiampleness theorem cannot be applied to this endpoint by choosing an effective boundary or by rescaling \(D\).

**Proof.** A nef class has nonnegative square-intersection with every effective divisor, so \(D^2\Delta\ge0\). If \(q:Z\to Y\) carries a globally nef representative \(M_Z\) of the nef data, then the projection formula gives

\[
D^2M_Y=(q^*D)^2M_Z\ge0.
\]

Intersecting (12) with \(D^2\) would give \(0\ge D^2K_Y>0\) by (11), a contradiction. \(\square\)

There is a quantitative form. Fix an ample real divisor \(P\) on \(Y\). If

\[
cD+\epsilon P\equiv K_Y+\Delta+M_Y,
\qquad c>0,\quad\epsilon\ge0,
\tag{13}
\]

with the same positivity assumptions, then

\[
\epsilon\ge\frac{2\sum_it_i^2}{D^2P}>0.
\tag{14}
\]

The denominator is positive since (11) forces \(\nu(D)=2\). Thus increasing the coefficient \(c\) does not allow an arbitrarily small transverse ample perturbation to enter this adjoint class. The same proof applies to any smooth birational extraction from a smooth \(K\)-trivial threefold whenever \(D^3=0\) and \(D^2K_Y>0\).

## A universal non-descending fibration

Even rationality and actual semiampleness of the blowup endpoint would not solve the original problem.

**Construction.** For every \(X\in\mathcal C\) and every very ample integral divisor \(A\), choose three general sections of \(A\). Their common zero scheme \(Z\) consists of

\[
r=A^3
\tag{15}
\]

distinct transverse points. Blow up \(Z\). The three sections generate the ideal of \(Z\) after twisting by \(A\), so the resulting divisor

\[
D=\pi^*A-\sum_{i=1}^rE_i
\tag{16}
\]

is generated by these sections and defines a morphism \(f:Y\to\mathbb P^2\). Equation (11) gives \(D^3=A^3-r=0\) and \(D^2E_i=1\). In particular, the multipoint nef threshold for \(\pi^*A-t\sum E_i\) is exactly one: the divisor at one is nef, while its cube is negative for \(t>1\).

At each base point the three sections are local parameters. Their first-order values on the exceptional plane identify

\[
f|_{E_i}:E_i\xrightarrow{\sim}\mathbb P^2.
\tag{17}
\]

The general fiber is the strict transform of a smooth complete intersection of two members of \(|A|\), and is connected. Adjunction gives

\[
2g(F)-2=2A^3,
\qquad g(F)=1+A^3.
\tag{18}
\]

The same value follows from \(K_Y\cdot D^2=2r\). This is a fibration by curves of genus greater than one, not a genus-one fibration of a \(K\)-trivial threefold. Moreover, \(f\) cannot descend through \(\pi\), because any morphism factoring through \(\pi\) would be constant on each exceptional plane, contradicting (17).

This construction applies in particular to a smooth Picard-number-one quintic, which has no nonzero rational nef cube-zero class. Replacing \(A\) by a large multiple on that same threefold makes (15) and (18) arbitrarily large, while the blowup threshold stays rational, maximal, and semiample. This does not give unbounded *minimum* ample degree or new deformation classes. It proves that the unqualified existence of such a blowup threshold is universal and therefore does not distinguish the nonfibered residual class or provide a degree bound.

## Missing bridge

A useful threshold theorem must supply information on the original \(K\)-trivial threefold, rather than merely a rational null class on a noncrepant extraction. The present argument gives one exact sufficient bridge: a nonzero **effective real nef** cube-zero class on \(X\) already yields a rational nef cube-zero class and places \(X\) in the bounded fibered collection. Producing that real effective class would eliminate the irrational boundary case in its full stated scope.

Neither this bridge nor all the threshold results address members with no nonzero real nef cube-zero class, including every Picard-number-one member. A proof of the original proposition still needs a uniform minimum-polarization bound for that sector. No assertion that large primitive degree forces the effective real null class has been established here.
