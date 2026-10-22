# The natural smoothing component of a finite Wilson contraction

Date: 2026-10-22. Status: new deduction from deformation theory and local Torelli, with the proof below; pending independent mathematical review. The all-component statement is quoted only under the additional uniform-ADE hypothesis specified below. No claim of an absolute root-rank bound is made.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with finite small Wilson group. Let

$$
f:X\longrightarrow Y
\tag{1}
$$

be the simultaneous semismall contraction of [finite-small-wilson-contraction.md](finite-small-wilson-contraction.md), obtained from the averaged integral divisor $A$. Write $r=\rho(X/Y)$ for its small-root rank. Then the natural deformation map

$$
\kappa:\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Y)
\tag{2}
$$

has the following properties after shrinking its analytic representatives.

* The map is finite onto its reduced image $M$.
* The image $M$ is a smoothing component of $\operatorname{Def}(Y)_{\mathrm{red}}$.
* Its normalization has the form

$$
\widetilde M\cong\operatorname{Def}(X)/G
\tag{3}
$$

for a finite group $G$ acting on the Kuranishi space. This note does not identify $G$ with the numerical small Wilson group.
* Every smooth fibre $Y_t$ with $t\in M$ is isomorphic to a smooth deformation of $X$. In particular,

$$
\boxed{
h^{1,1}(Y_t)=h^{1,1}(X),\qquad
h^{2,1}(Y_t)=h^{2,1}(X).
}
\tag{4}
$$

Thus the natural smoothing of the common contraction does not remove the $r$ root directions from the Hodge numbers. Any proposed rank decrease through a smoothing of this same $Y$ must use a different smoothing component. Existence or nonexistence of such a component has not been established here for the full simultaneous-contraction class.

## Extension of the contraction

The divisor $A$ is nef and big on $X$ and ample on a very general deformation. The target $Y$ has rational canonical singularities, $K_Y\cong\mathcal O_Y$, and

$$
R^if_*\mathcal O_X=0\quad(i>0),
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{5}
$$

The contraction deformation theorem gives a diagram

$$
\begin{array}{ccc}
\mathcal X&\xrightarrow{\nu}&\mathcal Y\\
\downarrow&&\downarrow\\
\operatorname{Def}(X)&\xrightarrow{\kappa}&\operatorname{Def}(Y),
\end{array}
\tag{6}
$$

with $\nu$ restricting to (1). The theorem used is Kollár–Mori, Proposition 11.4, also used for this diagram in [Markman, §2, equation (1)](https://arxiv.org/pdf/0807.3502v4). Line bundles extend uniquely on the smooth Kuranishi family because $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$; the relative contraction is the one associated to the extension of a sufficiently divisible multiple of $A$.

The locus where $A_s$ is ample is nonempty and open in $\operatorname{Def}(X)$. On it, $\nu_s$ is an isomorphism. Hence the image of (2) contains smooth fibres isomorphic to smooth deformations of $X$.

This proves more than a formal numerical possibility of smoothing: it gives a projective smoothing branch with a simultaneous smooth source. It does not yet prove that this branch is the whole deformation space of $Y$.

## Finiteness from the period map

The finiteness argument applies to any projective birational contraction from a smooth strict Calabi–Yau threefold for which (6) exists.

Suppose that the germ $\kappa^{-1}(0)$ had a positive-dimensional reduced component. On it, every $X_s$ would be a smooth projective threefold birational to the fixed $Y$, hence birational to $X$. Birational smooth Calabi–Yau threefolds have isomorphic integral polarized Hodge structures on $H^3$ modulo torsion, by factorization into flops; see [Lutz, Proposition 5.2](https://arxiv.org/html/2410.05949v3#S5.SS2).

Trivialize the integral cohomology local system of the smooth Kuranishi family on a small ball. The marked period points of all these $X_s$ belong to the countable orbit of the period point of $X$ under integral lattice automorphisms. But local Torelli makes the period map an immersion, and, after shrinking, an embedding. A positive-dimensional complex analytic germ cannot be mapped injectively into a countable set. This is a contradiction.

Therefore the central fibre of $\kappa$ is zero-dimensional. The analytic finiteness theorem for a morphism of germs with isolated central fibre allows us to shrink source and target so that $\kappa$ is finite onto its image. The reduced image $M$ is closed and irreducible because $\operatorname{Def}(X)$ is smooth and irreducible.

This argument uses the discreteness of the possible integral markings, not a Torelli theorem asserting that the Hodge structure uniquely determines a global Calabi–Yau threefold.

## Why the image is a smoothing component

Put $n=h^{2,1}(X)=\dim\operatorname{Def}(X)$. Finiteness gives $\dim M=n$. Remove from $M$ the finite image of the proper closed subset on which $A_s$ is not ample. On the remaining nonempty open subset, every inverse image $s$ satisfies

$$
X_s\cong Y_{\kappa(s)}.
\tag{7}
$$

These smooth target fibres have deformation dimension $n$, by Bogomolov–Tian–Todorov. Thus the germ of the deformation base at such a fibre is smooth of dimension $n$, and the closed irreducible $n$-dimensional image $M$ contains an open neighborhood there. Its closure is an irreducible component of the central deformation germ.

Here one uses the usual local universality of a Kuranishi family in the absence of infinitesimal automorphisms. There are none for $Y$: contraction with its nowhere-vanishing volume form identifies a vector field on its smooth locus with a reflexive two-form, and that form extends to $X$, where $H^0(X,\Omega_X^2)=0$. The extension is supplied by [Greb–Kebekus–Kovács–Peternell, the extension theorem for klt spaces](https://arxiv.org/abs/1003.2913). Upper semicontinuity preserves this vanishing in a small neighborhood. In particular no redundant positive-dimensional automorphism direction is being counted in the comparison of deformation dimensions.

## The finite quotient

The setup now satisfies the hypotheses of [Markman, Assumption 6.1 and Lemma 6.2](https://arxiv.org/pdf/0807.3502v4): the source base is smooth, the deformation map is finite onto its image, the middle-cohomology period map is locally an embedding, and over a dense open subset of $M$ all the maps $\nu_s$ are isomorphisms. In particular the cohomology comparison required there has zero kernel and is independent of the choice of $s$ over a fixed target point.

His conclusion is exactly (3), followed by the normalization map $\widetilde M\to M$. The finite group acts through Hodge isometries on the central cohomology. Identifying this modular deck group with all of $W_X^{\mathrm{sm}}$ would require another argument and is unnecessary for (4).

If a one-parameter smoothing of $Y$ lies in $M$, normalize a component of its fibre product with $\operatorname{Def}(X)$. This gives a finite base change after which the smoothing admits the simultaneous smooth family $\mathcal X$. Whenever $Y_t$ is smooth, the lifted $\nu_s:X_s\to Y_t$ is a birational morphism between smooth Calabi–Yau threefolds and therefore an isomorphism. Indeed a nontrivial birational morphism to a smooth target has an exceptional divisor of positive discrepancy, incompatible with the trivial canonical bundles. This proves (4) for every smooth point of $M$, not only for a very general one.

## The root contribution survives smoothing

The semismall decomposition at the central resolution gives

$$
h^{1,1}(X)=ih^{1,1}(Y)+r,\qquad
h^{2,1}(X)=ih^{2,1}(Y)+r.
\tag{8}
$$

Combining this with (4), every smooth target fibre on $M$ satisfies

$$
\boxed{
h^{1,1}(Y_t)=ih^{1,1}(Y)+r,\qquad
h^{2,1}(Y_t)=ih^{2,1}(Y)+r.
}
\tag{9}
$$

Equivalently its Betti numbers exceed the intersection Betti numbers of the central target by $r,2r,r$ in degrees $2,3,4$. Replacing the central intersection Hodge numbers by the Hodge numbers of a smoothing and thereby subtracting $2r$ from the Hodge sum would be incorrect.

On a generic smooth source fibre the root surfaces can disappear, and $A_s$ becomes ample. The root lattice remains in the cohomology lattice under parallel transport. In the strict Calabi–Yau class all of $H^2$ stays of type $(1,1)$, so its disappearance as a configuration of effective surfaces does not lower the Picard number. Equation (9) is an equality of Hodge numbers; it does not claim that the central decomposition into elliptic-curve Hodge structures stays a Hodge decomposition on every smooth fibre.

## A case where every smoothing is controlled

There is an available all-component result under a stronger hypothesis. Suppose that $Y$ has uniform ADE singularities along a smooth elliptic curve and is smooth elsewhere, and that $f$ is its crepant resolution. Then [Markman, §6.3, Lemma 6.3 and footnote 9](https://arxiv.org/pdf/0807.3502v4) states that the deformation image is all of $\operatorname{Def}(Y)$ in this genus-one case. Hence every sufficiently small smoothing is deformation-equivalent to $X$ and preserves both Hodge numbers.

For the basic contraction of a smooth elliptic ruled divisor, the finite-cover assertion also appears explicitly in [Namikawa, *Deformation theory of singular symplectic n-folds*, Example 2.4](https://arxiv.org/pdf/math/0010113v2), in the case $g=1$ and no singular ruling fibres. This is a Calabi–Yau example inside that paper; its general symplectic-resolution theorem is not a theorem for arbitrary Calabi–Yau threefold contractions.

The simultaneous contraction in (1) is known here to have elliptic component covers of its curve strata. That alone has not established the stronger uniform-ADE hypothesis on the images themselves. Possible singular image curves, branching of their component covers, or special points of enhanced transverse singularity have not been excluded by the semismall and Hodge arguments. Accordingly the general conclusion remains the component statement (2)–(4).

## Consequence for a reduction strategy

The finite small Wilson group gives a lower-rank singular target, but its natural smoothing returns to the same Hodge class. A rank-reduction induction cannot discard this elliptic quasi-ruled case merely because the common contraction is smoothable.

The distinction from [genus-one-small-transition.md](genus-one-small-transition.md) is geometric: that note concerns preservation of an actual genus-one fibration through a small contraction. The contraction (1) is divisorial, and elliptic bases of its exceptional ruled surfaces do not supply a genus-one fibration of the threefold. If an actual such fibration descends to $Y$, Kollár's preservation theorem can still control its smoothings, but no descended fibration is produced by finite averaging alone.

The remaining task for an all-smoothing obstruction is therefore precise: prove that $\operatorname{Def}(Y)_{\mathrm{red}}$ has no smoothing component other than $M$, or establish a geometric condition, such as the uniform elliptic ADE condition, which implies this. No additional component with a smaller Hodge sum has been constructed here.

## Follow-up

The [uniform-ADE geometry theorem](finite-small-wilson-uniform-ade.md) now verifies all local geometric hypotheses for the whole simultaneous contraction: its images are disjoint embedded smooth elliptic curves and no transverse enhancement occurs. For a connected root graph, and for each single-block partial contraction, Markman supplies the all-smoothing conclusion. The [disconnected global deformation theorem](finite-small-wilson-deformation-neutrality.md) now proves the all-smoothing conclusion for any number of disjoint blocks, by bounding the full tangent dimension and forcing the target deformation germ to be regular.
