# A conditional bound for the middle intersection Hodge number

Date: 2026-10-28. Starting state: `876fc24`. Status: new conditional consequence of an external October manuscript, with the application argument below. **The external rank theorem is not one of the three inputs accepted in [input authority](../input/README.md), and its proof has not been reviewed here.** This note does not assert an unconditional bound for either Hodge number or settle the Hodge-sum question.

## Result

For a smooth projective complex variety $U$ of dimension $n$, write

$$
T(U)\subset H^n(U,\mathbf Q)
$$

for the smallest rational Hodge substructure whose complexification contains $H^{n,0}(U)$.

The external input is [OpenAI, *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, October 5, 2026, Theorem 5.1, pp. 16–17](https://github.com/openai/math/blob/main/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf). Its exact assertion is the existence, for each $n\ge2$, of a constant $R_n$ bounding $\dim_{\mathbf Q}T(U)$ when

* $T$ is a projective $\mathbf Q$-factorial terminal complex $n$-fold with $K_T\sim0$;
* a smooth projective resolution $U$ has $h^1(U,\mathcal O_U)=0$;
* every positive-dimensional rational image of $T$ of dimension less than $n$ has rationally connected smooth projective resolution.

**Conditional theorem.** Assume this rank theorem in dimension three. Every smooth strict projective Calabi–Yau threefold $X$ with finite fundamental group then satisfies

$$
\boxed{2+2h^{2,1}(X)\le R_3.}
\tag{1}
$$

For arbitrary fundamental group one obtains the absolute bound

$$
\boxed{
h^{2,1}(X)\le\max\left\{21,\left\lfloor\frac{R_3-2}{2}\right\rfloor\right\}.
}
\tag{2}
$$

If $f:X\to Y$ is a projective small crepant resolution of an isolated terminal Gorenstein threefold, with $X$ in this class, the same bound holds for the middle intersection Hodge number:

$$
\boxed{ih^{2,1}(Y)=h^{2,1}(X).}
\tag{3}
$$

No smoothing of $Y$, deformation of $f$, or $\mathbf Q$-factoriality of $Y$ is required for this consequence. The rank theorem is applied to smooth deformations of $X$ itself.

## External dependency and scope

The inspected primary PDF has title-page date October 5, 2026 and 42 pages; it was retrieved on October 28, 2026. Its SHA-256 is `588f61707a03040f0265823b76aa32e17f238bfed772f79bdcd8f9867746a126`. The rank assertion is Theorem 5.1, not the paper's main semi-log-canonical index theorem.

Its proof invokes its own diagonal estimate, Lemma 4.1; the chain, tracking, and Iitaka-fibre assertions stated as Inputs 5.2–5.4; the good-model theorem of the supplied *Log abundance in characteristic zero*; and the bounded comparison model for rationally connected bases in Proposition 2.4. The last proposition and Input 5.4 use the additional companion [*Uniform Pluricanonical Iitaka Fibrations*, October 3, 2026](https://github.com/openai/math/blob/main/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026/paper.pdf), including its normal index, uniform Iitaka, and denominator assertions. That companion is also outside this unit's three directly adopted inputs.

The inspected statements do not impose a middle Betti bound as a hypothesis. The companion's introduction explicitly distinguishes its denominator argument from an assumption of bounded middle Betti numbers and presents a dimension induction for its index and Iitaka results. This is a statement-and-dependency inspection, not a proof review of either manuscript and not a verification that every internal argument is noncircular. No additional external manuscript has been promoted to accepted input authority.

## The rational-image hypothesis

Suppose $\pi_1(X)$ is finite. The universal cover is a smooth compact simply connected projective threefold with trivial canonical bundle. The [Beauville–Bogomolov decomposition](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf) shows that its restricted Ricci-flat holonomy is $\operatorname{SU}(3)$: a positive-dimensional torus factor would give infinite fundamental group, and no nontrivial product of simply connected positive-dimensional Ricci-flat factors has complex dimension three.

The Bochner principle makes every holomorphic tensor parallel. For $p=1,2$ and $m>0$, neither

$$
\operatorname{Sym}^m(\mathbf C^3)^*,\qquad
\operatorname{Sym}^m\bigl(\textstyle\bigwedge^2(\mathbf C^3)^*\bigr)
\simeq\operatorname{Sym}^m\mathbf C^3
$$

has an $\operatorname{SU}(3)$-invariant vector. Pullback to the finite universal cover is injective on sections. Hence

$$
H^0\!\left(X,\operatorname{Sym}^m\Omega_X^p\right)=0
\qquad(p=1,2;\ m>0).
\tag{4}
$$

Let $X\dashrightarrow B$ be a dominant rational map to a smooth projective variety of dimension $p\in\{1,2\}$. A nonzero pluricanonical section of $B$ pulls back, on the domain of definition, to a nonzero section of $\operatorname{Sym}^m\Omega_X^p$. The indeterminacy locus has codimension at least two, and the latter sheaf is locally free, so this section extends across that locus. Equation (4) therefore implies

$$
H^0(B,mK_B)=0\quad(m>0),\qquad\kappa(B)=-\infty.
\tag{5}
$$

A smooth projective curve satisfying (5) is rational. A smooth projective surface satisfying (5) is birational to a ruled surface. If its ruling had base of positive genus, composition with that ruling would pull back a nonzero one-form to $X$, contrary to $h^{1,0}(X)=0$. Thus the surface is rational as well. Both are rationally connected.

This verifies every rational-image hypothesis of the external theorem, including rational maps that are not morphisms on $X$.

## A very general deformation has full top-form Hodge structure

The next observation does not use the external rank theorem.

**Lemma.** Let $X$ be a smooth strict projective Calabi–Yau threefold. In a sufficiently small full deformation space of $X$, a very general fibre $X_t$ satisfies

$$
T(X_t)=H^3(X_t,\mathbf Q).
\tag{6}
$$

**Proof.** The Bogomolov–Tian–Todorov theorem supplies a smooth local deformation base $B$ with tangent space $H^1(X,T_X)$; see [Tian, *Smoothness of the Universal Deformation Space of Compact Calabi–Yau Manifolds and Its Peterson–Weil Metric*, 1987, pp. 629–646](https://doi.org/10.1142/9789812798411_0029). Shrink $B$ to a simply connected ball and trivialize the rational local system $H^3$. Since $H^2(X,\mathcal O_X)=0$, a fixed ample line bundle extends locally and remains ample after shrinking. Thus all the fibres used here remain projective. The strict vanishings and trivial canonical bundle persist.

Choose a nonzero holomorphic local section $\Omega(t)$ of the line bundle $F^3$. Fix a proper rational subspace

$$
W\subsetneq H^3(X,\mathbf Q),
$$

viewed as a flat subspace of the trivialized local system. The locus

$$
Z_W=\{t\in B:\Omega(t)\in W_{\mathbf C}\}
\tag{7}
$$

is a closed complex analytic subset. It is proper. Indeed, if it contained an open set, flat derivatives of $\Omega$ there would also belong to $W_{\mathbf C}$. The infinitesimal period map modulo $F^3$ is contraction with the volume form,

$$
H^1(X_t,T_{X_t})\xrightarrow{\ \lrcorner\Omega(t)\ }H^{2,1}(X_t),
\tag{8}
$$

and is an isomorphism. Consequently $W_{\mathbf C}$ would contain $F^2_t=H^{3,0}(X_t)\oplus H^{2,1}(X_t)$. As $W$ is rational, it is stable under complex conjugation, so it would also contain $\overline{F^2_t}$. These two spaces sum to all of $H^3(X_t,\mathbf C)$, contradicting the properness of $W$.

There are only countably many rational subspaces $W$. Outside the union of the proper analytic loci (7), the period line is contained in no proper rational subspace, and hence in no proper rational Hodge substructure. This proves (6). If $h^{2,1}=0$, the same argument has a zero-dimensional base: a real subspace containing both the volume form and its conjugate already equals the two-dimensional $H^3$. $\square$

When $\pi_1(X)$ is finite, every sufficiently small fibre has the same finite fundamental group by differentiable local triviality. The preceding rational-image argument therefore applies to the very general fibre supplied by the lemma. It is itself smooth, terminal, and $\mathbf Q$-factorial, so Theorem 5.1 gives

$$
2+2h^{2,1}(X)=b_3(X_t)=\dim_{\mathbf Q}T(X_t)\le R_3.
$$

This proves the conditional assertion (1). In particular, no equality $T(X)=H^3(X)$ is assumed at the original, possibly special, complex structure.

If $\pi_1(X)$ is infinite, the dimension-three Beauville–Bogomolov decomposition supplies a finite étale cover by an abelian threefold or by $S\times E$, with $S$ K3 and $E$ elliptic. Étale pullback injects on Hodge structures, and these two covers have $h^{2,1}=9$ and $21$, respectively. This gives (2). The small-map Hodge comparison established in [nef-model-hodge-transfer.md](nef-model-hodge-transfer.md) gives (3).

## Remaining requirement

The external theorem controls a substructure of middle cohomology. The algebraic cohomology $H^2(X)$ does not occur in its conclusion, and the deformation argument above does not introduce it. Thus even accepting this additional theorem would leave an absolute Picard-number bound, or a geometric operation converting that problem into bounded middle cohomology, as a separate requirement for the unrestricted Hodge-sum problem.

The direct terminal-model applications of Chang–Lopez and the singular-jet inequality are recorded separately in [terminal-model-theorem-bridge.md](terminal-model-theorem-bridge.md). They do not use the rank theorem of this conditional note.
