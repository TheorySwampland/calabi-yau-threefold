# Ambient production of a bounded primitive endpoint

Date: 2026-10-28. Status: the propositions below are deductions from the stated established inputs, with complete arguments and pending independent review. They do not produce a bounded endpoint for every Calabi–Yau threefold. The projective-bundle obstruction is a structural consequence of rational connectedness, not a novelty claim. The cone discrepancy obstruction and the proposal to smooth to a uniformly klt Fano ambient variety are already recorded in [global-boundedness.md](global-boundedness.md#projective-cone-and-the-bab-threshold); the cone criterion here makes the resulting volume bound precise.

Throughout, $X$ is a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. The discussion includes Picard number one. A categorical Fano host below means a smooth projective Fano variety whose derived category admits a fully faithful Fourier–Mukai functor from $D^b(X)$; it need not contain $X$ as a subvariety.

## Projective bundle obstruction

Let $\mathcal E$ be a vector bundle of rank $r\ge2$ on $X$, and put $P=\mathbf P_X(\mathcal E)$. The maximal rationally connected quotient of $P$ is birational to $X$.

Indeed, $X$ is not uniruled because it has a nonzero pluricanonical form. The fibres of $P\to X$ are rationally connected, and the base is not uniruled. Thus this morphism is the maximal rationally connected fibration up to birational equivalence. The required quotient properties and their compatibility with rationally connected fibrations are the standard consequences of [Graber–Harris–Starr, Corollaries 1.3 and 1.4](https://arxiv.org/pdf/math/0109220v1).

**Proposition.** Suppose $P\dashrightarrow W$ is birational and $h:(W,B)\to T$ is an ordinary klt Mori fibre space: $B$ is effective, $(W,B)$ is klt, $h$ has connected fibres, $\dim T<\dim W$, and $-(K_W+B)$ is $h$-ample. Then

$$
\operatorname{MRC}(T)\sim_{\mathrm{bir}}X,
\qquad \dim T\ge3.
$$

If $r=2$, then $\dim T=3$ and $T\sim_{\mathrm{bir}}X$. In every rank, $P$ has no birational model which is a klt log Fano variety.

**Proof.** The general fibre of $h$ is klt log Fano, hence rationally connected by [Zhang, Theorem 1](https://arxiv.org/pdf/math/0408301v3). Resolve the relevant rational maps and use the maximal rationally connected quotient. The rationally connected fibres of $h$ imply that $W$ and $T$ have the same maximal rationally connected quotient: a rationally connected fibre of the quotient of $T$ has rationally connected inverse image by Graber–Harris–Starr, and the converse factorization follows from the quotient property. Birational invariance identifies this common quotient with that of $P$, namely $X$. Its dimension is three, proving $\dim T\ge3$. When $r=2$, $\dim W=4$ and the Mori-fibre condition gives $\dim T\le3$; a three-dimensional variety whose maximal rationally connected quotient has dimension three is birational to that quotient.

A klt log Fano variety has a rationally connected resolution, so its maximal rationally connected quotient is a point. This excludes a birational klt log Fano model of $P$. Equivalently, a smooth model of $P$ has $h^{3,0}=1$, whereas a rationally connected smooth variety has no holomorphic three-form. $\square$

This applies to an ordinary klt MMP on any such projective bundle whenever the program ends in a Mori fibre space. The accepted [generalized minimal-model paper, Theorem `thm:main` and Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), version 2026-09-24 at source commit `1581d4c`, supplies existence of a suitable program under its stated hypotheses. Its existence conclusion does not change the birational invariant just used. If a chosen adjoint is pseudo-effective, the theorem instead supplies a minimal model. Neither alternative produces a Fano variety birational to $P$.

For the rank-two bundle resolving a projective cone, this is particularly restrictive: a klt Mori fibre endpoint still has a base birational to the original $X$. Passing from the cone resolution to another klt birational model therefore does not eliminate the Calabi–Yau base. This statement concerns ordinary klt Mori fibre spaces; no rational-connectedness assertion for arbitrary generalized lc fibres is assumed.

## Cone smoothing criterion

Choose a very ample, normally generated Cartier divisor $H$ on $X$, and form its normal projective cone $Z=C(X,H)$. In this strict Calabi–Yau setting the usual cone construction has

$$
-K_Z\simeq\mathcal O_Z(1),
\qquad (-K_Z)^4=H^3.
$$

The second identity is the equality of the degree of a projective cone with the degree of its hyperplane section. The blowup of the vertex is a $\mathbf P^1$ bundle over $X$; its exceptional divisor has log discrepancy zero. The latter calculation, already made in [global-boundedness.md](global-boundedness.md#projective-cone-and-the-bab-threshold), explains why the cone itself is outside the uniformly klt Fano class.

Fix $\epsilon>0$, and let $V_{4,\epsilon}$ be an upper bound for the anticanonical volumes of $\epsilon$-lc Fano fourfolds. Such a bound follows from [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/abs/1609.05543).

**Proposition.** Suppose $Z$ occurs as the central fibre of an actual flat projective $\mathbf Q$-Gorenstein family over a smooth connected pointed curve, with nearby fibres $\epsilon$-lc Fano fourfolds. Then

$$
\boxed{H^3\le V_{4,\epsilon}.}
$$

Consequently the class of smooth strict Calabi–Yau threefolds admitting such a choice of $H$ is bounded. This supplies an algebraically bounded class which can contain primitive varieties of Picard number one.

**Proof.** Relative $\mathbf Q$-Gorensteinness supplies, near the central point, a common Cartier multiple of the relative canonical divisor. Its top self-intersection on fibres is constant in the flat projective family. Dividing by the fourth power of that common index gives

$$
H^3=(-K_Z)^4=(-K_{Z_t})^4\le V_{4,\epsilon}.
$$

Thus every $X$ in the stated class has an ample integral divisor of uniformly bounded cube. The bounded-polarization implication in [global-boundedness.md](global-boundedness.md#qualitative-selection-problem) then gives boundedness. No bound on the family-dependent Cartier index is needed for this intersection comparison. $\square$

Smooth or canonical general fibres satisfy the required singularity condition with a fixed positive $\epsilon$. Merely saying that every general fibre is klt, without a uniform positive lower bound on its log discrepancies, does not supply this application of BAB.

This criterion concerns the smoothing of an actual globally defined cone. It does not assume that formal local smoothings globalize. It also does not assert that an appropriate $H$ or family exists for an arbitrary $X$. In fact, for any fixed $X$ and ample Cartier $A$, sufficiently large very ample multiples $H=mA$ fail the criterion because $m^3A^3>V_{4,\epsilon}$. A universal construction would have to select a suitable integral polarization before producing the smoothing. The projective-bundle proposition shows why replacing this smoothing by a birational MMP cannot do that job.

## Smooth Fano host criterion

There is another sufficient condition which bounds Hodge numbers directly, without constructing a transition endpoint.

For an integer $N$, define

$$
M_N=\max\left\{\sum_k b_k(F):F\text{ smooth projective Fano},\ \dim F\le N\right\}.
$$

This maximum is finite: fixed-dimensional smooth Fano varieties are bounded, by the smooth case of BAB, and finitely many smooth-family strata of a bounded family have finitely many Betti vectors.

**Proposition.** Let $\mathscr C$ be a collection of smooth strict projective Calabi–Yau threefolds. Suppose that there is one integer $N$ such that every $X\in\mathscr C$ admits a smooth Fano host $F_X$ of dimension at most $N$. Then

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le
\left\lfloor\frac{M_N-4}{2}\right\rfloor.}
$$

**Proof.** A fully faithful Fourier–Mukai functor induces an injection on rational cohomology, preserving the sum of Hodge spaces with a fixed value of $p-q$; see [Kiem–Lee, Proposition 4.7](https://arxiv.org/pdf/1504.07810v4). Equivalently, Hochschild homology of the admissible category $D^b(X)$ is a direct summand of that of $D^b(F_X)$. Summing the resulting inequalities gives

$$
\sum_kb_k(X)\le\sum_kb_k(F_X)\le M_N.
$$

The strict Calabi–Yau Hodge diamond gives

$$
\sum_kb_k(X)=4+2h^{1,1}(X)+2h^{2,1}(X),
$$

which proves the displayed estimate. $\square$

The quantifier is $\exists N\,\forall X\,\exists F_X$ with $\dim F_X\le N$. An individual finite-dimensional host for each $X$, with dimensions allowed to grow, does not yield this bound. A host must have dimension at least five because $h^{3,0}(X)=1$; this is [Kiem–Lee, Corollary 4.9](https://arxiv.org/pdf/1504.07810v4). The statement above is for smooth varieties. Orbifold Fano hosts carry additional twisted-sector cohomology, so boundedness of their coarse Fano spaces does not supply the same estimate without further control.

The conclusion is a Hodge bound, not algebraic boundedness of $\mathscr C$. In particular, constructing uniformly dimensional hosts only for primitive transition endpoints would not by itself meet the bounded-algebraic-endpoint hypothesis of the inherited [backward theorem](../../calabi-yau-threefold-hodge-bounds/work/deformation-saturated-backward-bound.md). The host proposition settles the target directly if its uniform hypothesis is established for the entire target collection; otherwise a separate transition estimate remains necessary.

## Scope of the Cayley construction

There is an actual construction behind the host criterion. Suppose $X$ is the smooth zero locus of a regular section of an ample vector bundle $\mathcal E$ of rank $r\ge2$ on a smooth projective variety $S$, and suppose $(K_S\otimes\det\mathcal E)^{-1}$ is nef. The Cayley hypersurface in $\mathbf P_S(\mathcal E^\vee)$ is a smooth Fano host of dimension

$$
\dim S+r-2=2r+1.
$$

The positivity and categorical conclusions are [Kiem–Kim–Lee–Lee, Lemma 3.1 and Theorem 2.4](https://arxiv.org/pdf/1503.00125v2). Thus a uniform bound on the rank of such positive-bundle realizations would give a direct Hodge bound for the varieties they realize. Ordinary projective embeddings do not supply these bundle and positivity hypotheses.

For smooth complete-intersection Calabi–Yau threefolds in one projective space, the same paper's Theorem 3.5 gives a host of dimension $2r+1$ for codimension $r\ge2$, and dimension five for $r=1$. After removing linear equations, every defining degree $d_i$ is at least two and adjunction gives

$$
\sum_{i=1}^r d_i=r+4,
\qquad 2r\le r+4,
\qquad r\le4.
$$

Hence this full construction class has hosts of dimension at most nine. Under the smooth partial-intersection hypothesis of Proposition 3.6, the dimension is five. These are applications of an existing construction, not a new boundedness result for that already bounded class. They provide no realization of an arbitrary strict Calabi–Yau threefold as the zero locus of the required ample bundle.

## Remaining production task

The ambient routes isolate two genuinely global selection statements:

* Produce, for each relevant primitive threefold, an integral polarization whose actual projective cone has a $\mathbf Q$-Gorenstein smoothing to a fixed uniformly klt Fano class. This would give an algebraically bounded endpoint collection through the volume identity above.
* Produce smooth categorical Fano hosts of one uniformly bounded dimension for every threefold whose Hodge numbers are to be bounded. This would bypass transition reachability through the direct cohomological estimate.

Neither statement follows from the accepted generalized MMP or log abundance conclusions as presently applied. The MMP on a universal projective bundle retains the Calabi–Yau rationally connected quotient; the Cayley construction requires additional positive ambient data; and the cone construction supplies the central variety but not the requisite smoothing. No unrestricted endpoint-production theorem is proved here.
