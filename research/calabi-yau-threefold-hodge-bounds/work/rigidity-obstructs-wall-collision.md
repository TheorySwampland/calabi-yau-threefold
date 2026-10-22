# Rigidity obstructs a wall-collision converse

Date: 2026-10-23. Status: a new general rigidity and arithmetic-orbit deduction applied to a published classified class. It disproves an unrestricted terminal-specific converse from dynamics or marked small-wall accumulation to positive-genus divisorial specialization. No new Calabi–Yau construction, Hodge table, or individual curve-intersection calculation is used.

## Result

Every rigid smooth strict projective Calabi–Yau threefold belongs to the following subclass of the terminal class:

$$
\mathcal R_{\mathrm{none}}
=\left\{X:
\Delta_Z^{\mathrm{big}}=\varnothing
\text{ for every smooth deformation-and-flop representative }Z
\right\}
\subset\mathcal R_0.
\tag{1}
$$

Nevertheless, the published class of Calabi–Yau threefolds with a Type $\mathrm{II}_{0}\mathrm A$ fibration has representatives with primitive regular automorphisms of positive entropy, and its birational class has infinitely many marked nef chambers separated by ordinary small walls. All its members are rigid. Thus both proposed unrestricted implications are false:

$$
\begin{aligned}
&\text{positive-entropy birational dynamics}
\ \Longrightarrow\
\text{a forbidden positive-genus contraction somewhere in the class},\\
&\text{infinitely many marked small-flop chambers}
\ \Longrightarrow\
\text{a forbidden positive-genus contraction somewhere in the class}.
\end{aligned}
\tag{2}
$$

In fact the consequent fails even with the weaker demand for any positive-genus conic root, including quasi-ruled elliptic roots.

This obstruction is already inside the bounded fibred class. It does not refute a converse restricted to the residual class after fibred and birational $c_2$-contraction cases have been removed. It shows why that exclusion is indispensable and why marked wall accumulation alone cannot be treated as a complex-structure collision of curves.

## Rigidity excludes roots throughout the saturation

Suppose $h^{2,1}(X)=0$. Every smooth projective flop model $Z$ has the same Hodge numbers, so its Kuranishi germ is a point. A positive-genus SQM-conic root on $Z$ would force

$$
\overline{\operatorname{Mov}}(Z)
\subsetneq\overline{\operatorname{Mov}}(Z^{\mathrm{gen}})
\tag{3}
$$

by the strict-jump implication recorded in [generic-root-free-representative.md](generic-root-free-representative.md). This is impossible on a zero-dimensional deformation germ. Hence $\Delta_Z^{\mathrm{big}}=\varnothing$.

Smooth projective deformation preserves $h^{2,1}$. A smooth family of rigid fibres is locally trivial, because every local classifying map has point target. Along a connected base it therefore does not reach a new complex structure. Alternating finitely many such deformations with flops still gives rigid threefolds, and the preceding argument applies at every stage. This proves (1).

Allowing a singular degeneration followed by a smoothing would be a different operation. Such a geometric transition can change Hodge numbers and is not part of the smooth deformation-and-flop saturation defining $\mathcal R$.

The conclusion is a statement about the entire rigid class, not just the known quotient constructions used below. In particular, terminality by itself supplies no way to deform a rigid threefold toward a ruled-divisor locus.

## An orbit criterion for infinitely many small walls

The following lemma separates the mechanism from any particular threefold.

**Orbit lemma.** Let $q:V\to Q$ be a projective morphism, equivariant for an integral action of a group $\Gamma\subset\operatorname{Aut}(V)$. Suppose $R\subset\overline{\operatorname{NE}}(V)$ is a rational extremal ray admitting a projective small contraction, and $q_*R\ne0$. If

$$
N_1(Q)_{\mathbf R}^{\Gamma'}=0
\quad\text{for every finite-index subgroup }\Gamma'\subset\Gamma,
\tag{4}
$$

then the orbit $\Gamma R$ is infinite. Its members give infinitely many small contraction walls and, in the smooth Calabi–Yau threefold setting, infinitely many adjacent marked flop chambers.

To prove this, suppose the orbit were finite. A finite-index subgroup would stabilize $R$. Its primitive positive integral generator is then fixed: an integral lattice automorphism preserving a rational ray cannot rescale that primitive generator. Equivariance makes its nonzero pushforward a fixed vector in $N_1(Q)_{\mathbf R}$, contradicting (4). Conjugating the original contraction by group elements gives the contractions of the orbit rays. Distinct facets of one nef chamber have distinct adjacent marked chambers, since two different full-dimensional nef chambers cannot contain a common open ample region.

The lemma concerns marked chambers. Adjacent targets in the orbit can be abstractly isomorphic. No infinitude modulo automorphisms is asserted.

## The classified rigid fibred class

A Type $\mathrm{II}_{0}\mathrm A$ fibration is an elliptic Calabi–Yau fibration whose base is a log Enriques surface with abelian canonical cover. [Oguiso, *On certain rigid fibered Calabi–Yau threefolds*, Main Theorem and Corollary 3.2](https://archive.mpim-bonn.mpg.de/382/1/preprint_1993_72.pdf#page=9) classify this class: its members are rigid and belong to the birational class of Beauville's resolution

$$
q:X_{\mathrm B}\longrightarrow
Q=E^3/\langle\zeta\rangle,
\tag{5}
$$

where $E$ is the elliptic curve with the scalar order-three automorphism $\zeta$. [Proposition 2.2 and Lemma 2.5](https://archive.mpim-bonn.mpg.de/382/1/preprint_1993_72.pdf#page=7) provide a rational curve $C\subset X_{\mathrm B}$, with normal bundle $\mathcal O(-1)^{\oplus2}$, which admits an individual projective small contraction. Its image in $Q$ is a curve.

The arithmetic group $\Gamma=\mathrm{SL}_3(\mathbf Z)$ acts on $E^3$, commutes with scalar multiplication, and lifts to $X_{\mathrm B}$. This is part of the arithmetic action described by [Oguiso–Truong, the paragraph before Lemma 4.3, printed p. 380](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220112.pdf#page=20). The orbit lemma applies to this published contraction as follows.

Write $V$ for the three-dimensional real coordinate representation. Up to replacing $V$ by its dual,

$$
H^1(E^3,\mathbf R)\simeq V\oplus V,
\qquad
H^2(E^3,\mathbf R)
\simeq\operatorname{Sym}^2V\oplus
\left(\bigwedge^2V\right)^{\oplus3}.
\tag{6}
$$

Neither summand has a trivial constituent under $\mathrm{SL}_3(\mathbf R)$. Pullback under the finite quotient map injects $N^1(Q)_{\mathbf R}$ into $H^2(E^3,\mathbf R)$. Its image is arithmetic-group invariant and therefore invariant under the Zariski closure $\mathrm{SL}_3(\mathbf R)$. The dual numerical curve representation has no invariant vector either. Every finite-index subgroup of $\mathrm{SL}_3(\mathbf Z)$ has the same Zariski closure, so (4) follows. This is a representation argument; it needs no degree computation for individual translates of $C$.

Since $q_*[C]\ne0$, the orbit lemma now gives infinitely many projectively floppable rays on $X_{\mathrm B}$ and infinitely many adjacent marked nef chambers. Every member of the classified birational class has the same full collection of marked minimal-model chambers, after changing the initial marking. By rigidity, no positive-genus conic root occurs anywhere in its smooth deformation-and-flop saturation.

There is genuine wall accumulation. Choose a big nef supporting class in the relative interior of each distinct small facet, and normalize by its intersection with the square of one fixed ample divisor. The resulting nef slice is compact. A subsequence converges, and its limit cannot be big because the nef cone is locally rational polyhedral inside the big cone. Thus infinitely many ordinary small walls accumulate toward a nonbig nef class even though complex deformations supply no ruled-divisor locus.

## Positive entropy does not repair the converse

[Oguiso–Truong, Theorem 1.4(2), printed p. 365](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220112.pdf#page=5) gives a primitive regular automorphism of positive entropy on $X_{\mathrm B}$. Rigidity is stated immediately before that theorem. Birational conjugation transports it to a primitive pseudo-automorphism of positive first dynamical degree on every smooth minimal model in the classified class.

Primitivity is useful here because it rules out the suggestion that the dynamical countermechanism must preserve the displayed elliptic fibration. It does not mean that the threefold has no fibration. The underlying threefold is fibred, while the chosen primitive automorphism is not equivariant for a nontrivial rational fibration.

Consequently, replacing “infinite action” by “primitive positive-entropy action” still does not make the unrestricted converse in (2) valid. The needed refinement is a restriction on the underlying birational/deformation class, not merely a stronger dynamical adjective.

## Why Hilbert-scheme compactness does not force a collision

There is a general boundedness distinction behind this countermechanism.

**Isolated-curve lemma.** Let $H$ be an ample divisor on a fixed projective threefold. An infinite collection of distinct smooth rational curves with normal bundle $\mathcal O(-1)^{\oplus2}$ has unbounded $H$-degree.

For a curve of degree $d$, its Hilbert polynomial is $dt+1$. Its tangent space in the Hilbert scheme is $H^0(C,N_{C/X})=0$, so it is an isolated point. For bounded $d$, only finitely many Hilbert polynomials occur, and each corresponding projective Hilbert scheme has finitely many isolated points. This proves the lemma.

All curves in the arithmetic orbit above retain their normal bundle. Hence their degrees escape every bound for every fixed ample polarization. Properness of a Hilbert scheme with one fixed polynomial therefore cannot turn this infinite orbit into a family whose limit sweeps a divisor. Each bounded-polynomial parameter space sees only finitely many of these curves.

The accumulation takes place after normalizing numerical wall classes in the real nef cone. It does not supply bounded embedded curves, a positive-dimensional component of their Hilbert scheme, or a nontrivial complex deformation. These are different kinds of compactness. A proposed specialization theorem must provide one of the missing geometric controls; cone accumulation by itself provides none of them.

## Remaining scope

The classified class used here is already fibred, and its Beauville representative also belongs to the accepted birational $c_2$-contraction sector. Thus the result supplies no unbounded Hodge sequence and no obstruction to the established boundedness of those subclasses.

What it excludes is a universal strategy of bounding the number of marked chambers, or forcing a non-quasi-ruled positive-genus contraction, from terminality alone. Even the stronger absence of every positive-genus root throughout the entire smooth deformation-and-flop class allows the phenomena above.

A potentially useful residual statement must explicitly work outside the bounded fibred and birational $c_2$-contraction saturation, or yield that bounded branch as an alternative. It must also control curve complexity or the marked chamber action sufficiently to overcome the unbounded-Hilbert-degree escape. No such residual specialization theorem is established here.
