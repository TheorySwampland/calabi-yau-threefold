# A fibration from Wilson reflections

Date: 2026-10-22. Status: new deduction from the Wilson–Lutz deformation action, the unit's generic-volume invariance, and accepted numerical semiampleness, pending independent mathematical review. The result produces an explicit integral divisor from two actual geometric contraction roots and closes the entire infinite small-Wilson-group branch. No isolated Calabi–Yau example or cone conjecture is used.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $E,F$ be distinct SQM-conic fibration surfaces over curves of positive genus, in the sense of [Lutz, Definition 3.7 and Definition 3.9](https://arxiv.org/html/2410.05949v3#S3.SS2). Thus each surface becomes a conic fibration surface on some smooth projective flop model. Denote their integral conic-fibre classes by $\ell_E,\ell_F$, transported back to $X$, and put

$$
a=F\cdot\ell_E,\qquad b=E\cdot\ell_F.
$$

If $ab=4$, then

$$
\boxed{\delta=2E+bF\ne0,\qquad
\delta\in\overline{\operatorname{Mov}}^1(X),\qquad
\operatorname{vol}_X(\delta)=0.}
\tag{1}
$$

The divisor $\delta$ is integral and effective. A finite sequence of projective flops makes its strict transform nef and semiample, giving a proper fibration over a curve or surface. Consequently the entire subclass satisfying $ab=4$ has the known uniform Hodge bound for fibred Calabi–Yau threefolds.

The symmetric choice $aE+2F$ spans the same ray. There are only three possible ordered integer pairs: $(a,b)=(1,4),(2,2),(4,1)$. The assumptions concern actual SQM-conic surfaces; formal vectors with these intersection entries do not establish the geometric conclusion.

There are two stronger conclusions for the **small** Wilson group:

* If $E,F\in\Delta_X^{\mathrm{sm}}$ and $ab\ge4$, the same integral divisor $\delta=2E+bF$ is nef and has zero cube on $X$ itself.
* If $W_X^{\mathrm{sm}}$ is infinite, a very general deformation of $X$ has a nonzero integral nef divisor with zero cube. Hence $X$ belongs to the uniformly Hodge-bounded deformation-and-flop saturation of the fibred class. This includes the case where the relevant reflection product has spectral radius greater than one.

## Geometric input

For the big Wilson root set $\Delta_X^{\mathrm{big}}$, [Lutz, Proposition 4.9 and §4.2](https://arxiv.org/html/2410.05949v3#S4.SS2) gives

$$
E\cdot\ell_E=-2,\qquad
G\cdot\ell_E\in\mathbf Z_{\ge0}\quad(G\ne E),\qquad
\sigma_E(D)=D+(D\cdot\ell_E)E.
\tag{2}
$$

Distinct roots are linearly independent in pairs. The fibre classes are represented by curves, so an ample $H$ pairs positively with each.

Write $C_{\mathrm{gen}}$ for the closed movable cone of a very general deformation, with divisor spaces identified by parallel transport. [Lutz, Corollary 4.14](https://arxiv.org/html/2410.05949v3#S4.SS3) says that the integral Wilson action preserves $C_{\mathrm{gen}}$. The generic section argument in [movable-volume-saturation.md](movable-volume-saturation.md#weyl-action-on-generic-sections), using Lutz's family action, additionally gives

$$
\operatorname{vol}_{\mathrm{gen}}(wD)
=\operatorname{vol}_{\mathrm{gen}}(D)
\qquad(w\in W_X^{\mathrm{big}}).
\tag{3}
$$

The other essential input is [Lutz, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS3):

$$
\overline{\operatorname{Mov}}^1(X)
=C_{\mathrm{gen}}\cap
\bigcap_{G\in\Delta_X^{\mathrm{big}}}
\{D:D\cdot\ell_G\ge0\}.
\tag{4}
$$

These statements use one generic cone and its generic volume function. They do not require every Wilson element to be a birational self-map of the original $X$.

## Explicit unipotent action

Set $T=\sigma_E\sigma_F$ and $N=T-I$. On the ordered basis $(E,F)$, the matrix is

$$
T|_{\langle E,F\rangle}
=\begin{pmatrix}ab-1&-a\\ b&-1\end{pmatrix}
=\begin{pmatrix}3&-a\\ b&-1\end{pmatrix}.
\tag{5}
$$

Consequently $N^2$ vanishes on $\langle E,F\rangle$. Since $N$ sends the entire divisor space into that span, $N^3=0$ on the entire space.

Choose an integral ample divisor $H$, and write

$$
x=H\cdot\ell_E>0,\qquad y=H\cdot\ell_F>0.
$$

A direct calculation using (2) gives

$$
NH=(x+ay)E+yF,
$$

$$
N^2H=(2x+ay)E+(bx+2y)F
=\left(x+\frac{ay}{2}\right)\delta.
\tag{6}
$$

In particular $N^2H\ne0$, since its coefficients are positive and $E,F$ are independent. Thus $T$ has a nontrivial unipotent action with a length-three Jordan block on the full divisor space; restricting only to the two-root span misses this extra length.

For every positive integer $m$,

$$
T^mH=H+mNH+\binom m2N^2H,
$$

and therefore

$$
\frac{T^mH}{m^2}\longrightarrow
\frac12\left(x+\frac{ay}{2}\right)\delta.
\tag{7}
$$

The terms on the left lie in $C_{\mathrm{gen}}$. Closedness gives $\delta\in C_{\mathrm{gen}}$. By (3), continuity of volume and its degree-three homogeneity,

$$
\operatorname{vol}_{\mathrm{gen}}\left(
\frac12\left(x+\frac{ay}{2}\right)\delta\right)
=\lim_{m\to\infty}\frac{\operatorname{vol}_{\mathrm{gen}}(H)}{m^6}=0.
\tag{8}
$$

Hence $\operatorname{vol}_{\mathrm{gen}}(\delta)=0$. This is an integral leading-term construction, rather than an assertion that an irrational positive-entropy eigenvector is rational.

## Return to the original model

The special form of $\delta$ puts it in the entire fundamental chamber, not merely the two displayed half-spaces. Indeed,

$$
\delta\cdot\ell_E=-4+ab=0,\qquad
\delta\cdot\ell_F=2b-2b=0.
\tag{9}
$$

For every other Wilson root $G$, (2) gives

$$
\delta\cdot\ell_G
=2(E\cdot\ell_G)+b(F\cdot\ell_G)\ge0.
\tag{10}
$$

Equations (4), (7), (9) and (10) prove that $\delta$ is closed movable on $X$ itself.

If $\delta$ were big on $X$, the central big-movable equality in [movable-volume-saturation.md](movable-volume-saturation.md#central-movable-divisor) would imply

$$
0<\operatorname{vol}_X(\delta)
=\operatorname{vol}_{\mathrm{gen}}(\delta),
$$

contradicting (8). Thus it is nonbig on $X$, which proves (1). No general claim that every generic boundary class can be returned to the central movable cone is needed; (9)–(10) provide that step for this explicit class.

The rational closed-movable realization theorem in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) now makes the transform of $\delta$ nef on a smooth projective flop model. Accepted numerical semiampleness, upgraded to semiampleness as in [accepted-semiampleness-branch-closure.md](accepted-semiampleness-branch-closure.md), gives the proper fibration. Its base has dimension one or two because $\delta$ is nonzero and has zero volume. The Hodge-bounded conclusion follows from [geometric-reduction.md](geometric-reduction.md#fibration-reduction).

If both $E,F$ belong to the small Wilson root set, the same argument begins in the generic nef cone, and (4) has its nef analogue. It then proves that $\delta$ is nef already on $X$, so the fibration requires no initial flop.

## A hyperbolic pair in the small group

Suppose now that $E,F\in\Delta_X^{\mathrm{sm}}$ and $ab>4$. The small Wilson action preserves the generic nef cone and the intersection cubic: its generators are realized by parallel transport followed by isomorphisms on very general fibres, as in the geometric construction behind [Lutz, Corollary 4.14](https://arxiv.org/html/2410.05949v3#S4.SS3).

The two eigenvalues of the matrix in (5), before setting $ab=4$, are $\lambda,\lambda^{-1}$ with $\lambda>1$ and

$$
ab=\lambda+\lambda^{-1}+2.
\tag{12}
$$

Its normalized eigenvectors are

$$
u_+=E+\frac{b}{\lambda+1}F,\qquad
u_-=E+\frac{b\lambda}{\lambda+1}F.
\tag{13}
$$

The remaining eigenvalues of the full action are one. Cone Perron–Frobenius for $T$ and $T^{-1}$ places nonzero multiples of $u_+$ and $u_-$ in the generic nef cone. Those multiples have positive sign: each vector in (13) is a positive combination of effective $E,F$, so its pairing with the square of a central ample divisor is positive, whereas the pairing of a nonzero nef class with that square is positive. Consequently

$$
\delta=u_++u_-=2E+bF
\tag{14}
$$

is generically nef. The cubic vanishes on the whole plane $\langle E,F\rangle$. Indeed, in the eigenbasis $(u_+,u_-)$ its four possible monomials have weights $\lambda^3,\lambda,\lambda^{-1},\lambda^{-3}$, none equal to one, whereas the cubic is $T$-invariant. In particular $\delta^3=0$.

Moreover,

$$
\delta\cdot\ell_E=ab-4>0,\qquad
\delta\cdot\ell_F=0,
$$

and its pairing with every other small Wilson coroot is nonnegative by (2). The nef version of (4) therefore makes $\delta$ nef on $X$ itself. Accepted semiampleness gives a proper fibration directly on $X$.

This is a positive-entropy production argument. Its rational divisor comes from the rational two-dimensional span of the two eigenrays, not from rationality of either individual eigenray. For big Wilson roots, the action need not preserve the cubic, so this extension from $ab=4$ to $ab>4$ has not been established.

## An elementary reflection lemma

Let $\Gamma\subset\operatorname{GL}(\Lambda)$ be a group generated by integral reflections, where a reflection is an involution with a one-dimensional $(-1)$-eigenspace. If $\Gamma$ is infinite, then two conjugates of its generating reflections have product of infinite order.

Here is a proof which does not require finite generation or a classification of Coxeter groups. Let $\mathcal R$ be the set of these conjugate reflections, and suppose every product $rs$, with $r,s\in\mathcal R$, has finite order. Put $n=\operatorname{rank}\Lambda$. Because $rs-I$ has rank at most two and $\det(rs)=1$, all but at most two eigenvalues equal one, and the remaining pair has unit absolute value. Integrality implies

$$
\operatorname{tr}(rs)\in\{n-4,n-3,n-2,n-1,n\}.
\tag{15}
$$

Also, $\operatorname{tr}(rs)=n$ forces $rs=I$: a finite-order matrix is diagonalizable over $\mathbf C$, and equality of the trace with $n$ forces every eigenvalue to equal one. Thus that trace value occurs exactly when $r=s$.

Choose reflections $s_1,\ldots,s_d$ forming a basis of the real linear span of $\mathcal R$ inside $\operatorname{End}(\Lambda_{\mathbf R})$, so $d\le n^2$. The map

$$
\mathcal R\longrightarrow
\{n-4,n-3,n-2,n-1,n\}^{d},\qquad
r\longmapsto\bigl(\operatorname{tr}(rs_i)\bigr)_{i=1}^{d}
\tag{16}
$$

is injective. If $r,r'$ have the same image, linearity gives $\operatorname{tr}(rs)=\operatorname{tr}(r's)$ for every $s\in\mathcal R$; take $s=r$ and use the preceding trace criterion. Hence $\mathcal R$ is finite.

Finally a group generated by a finite conjugation-invariant set of involutions $\mathcal R$ is finite if every shortest word has bounded length. Such a bound is automatic here: in a shortest word $s_1\cdots s_k$, the conjugates

$$
t_i=(s_1\cdots s_{i-1})s_i(s_{i-1}\cdots s_1)
\qquad(1\le i\le k)
$$

are distinct elements of $\mathcal R$. Equality $t_i=t_j$ for $i<j$ would replace the substring $s_i\cdots s_j$ by $s_{i+1}\cdots s_{j-1}$, shortening the word by two. Thus $k\le|\mathcal R|$, and there are only finitely many such words. This proves the lemma.

## Infinite small Wilson group

Assume $W_X^{\mathrm{sm}}$ is infinite. Its integral action is faithful by [Lutz, Theorem 4.7](https://arxiv.org/html/2410.05949v3#S4.SS1), so the preceding lemma supplies two conjugate reflections $r,s$ such that $T=rs$ has infinite order on the divisor lattice. All these transformations preserve the generic nef cone and the intersection cubic.

If $T$ has spectral radius one, a positive power is nontrivial unipotent. The leading-term construction of [birational-unipotent-fibration.md](birational-unipotent-fibration.md#the-integral-leading-term), now carried out in the generic nef cone, produces a nonzero integral nef class with zero cube.

Suppose instead that the spectral radius is greater than one. We have

$$
\operatorname{rank}(T-I)\le2,\qquad \det T=1.
\tag{17}
$$

Cone Perron–Frobenius gives a positive eigenvalue $\lambda>1$ and a nonzero generic nef eigenvector $u_+$. Formula (17) forces the only other eigenvalue different from one to be $\lambda^{-1}$, and applying the same theorem to $T^{-1}$ gives a nonzero generic nef eigenvector $u_-$. The plane

$$
U=\operatorname{im}(T-I)=\mathbf R u_+\oplus\mathbf R u_-
\tag{18}
$$

is rational because $T$ is integral. The equality follows from (17) and the independence of the two nonunit eigenspaces; in particular, no additional Jordan block at eigenvalue one can contribute to the image.

As in the preceding two-root calculation, invariance of the cubic and its odd degree imply that the cubic vanishes identically on $U$. The cone $\mathbf R_{>0}u_++\mathbf R_{>0}u_-$ is open in this rational plane, so it contains a nonzero rational point. Clearing denominators gives an integral class $L\ne0$ which is generically nef and satisfies $L^3=0$. No assumption that the eigenrays themselves are rational is made.

Accepted semiampleness makes $L$ define a proper fibration on a very general deformation. Smooth deformation preserves Hodge numbers, giving the claimed uniform Hodge bound for the entire infinite-small-Wilson-group branch. Conjugate roots used here need not be effective roots on the central $X$, so this argument only asserts the deformation conclusion. The actual-root pair calculation (12)–(14) gives the stronger central conclusion when its hypotheses hold.

## General Wilson consequence

The same volume argument extends [birational-unipotent-fibration.md](birational-unipotent-fibration.md) beyond self-maps of a fixed threefold. If any element of $W_X^{\mathrm{big}}$ has infinite-order numerical action and spectral radius one, a positive power is nontrivial unipotent. Its highest nilpotent term gives a nonzero integral, nonbig, closed-movable class on a very general deformation. Such a deformation has a fibred smooth flop model, so $X$ belongs to the deformation-and-flop saturation of the uniformly Hodge-bounded fibred class.

This broader statement does not by itself put the class on the central model. The explicit positive combination in (1) supplies that additional conclusion for an affine pair. Equivalently, [Lutz, Proposition 5.11](https://arxiv.org/html/2410.05949v3#S5.SS4) lets one take a power acting trivially on the deformation base and then apply the existing birational-unipotent theorem on a very general fibre.

## Residual obstruction

Every threefold with no fibred smooth birational model must satisfy

$$
(F\cdot\ell_E)(E\cdot\ell_F)\ne4
\qquad\text{for all distinct }E,F\in\Delta_X^{\mathrm{big}}.
\tag{19}
$$

Thus the geometric pair responsible for a rank-two affine reflection subgroup is excluded throughout that residual class. For small roots, the stronger exclusion is $ab<4$. After also excluding the deformation-and-flop saturation of the fibred class, $W_X^{\mathrm{sm}}$ is finite, while every infinite-order numerical element of $W_X^{\mathrm{big}}$ has spectral radius greater than one.

For two roots, the product in (5) has trace $ab-2$ and determinant one. Products $ab=0,1,2,3$ give finite-order reflection products; $ab>4$ gives a pair of real reciprocal eigenvalues of unequal modulus. The big-group argument isolates the affine threshold in actual wall-pair data, while the small-group argument also controls the hyperbolic case. Neither proves that high Picard rank forces the affine threshold or an infinite small Wilson group. The positive-entropy big-group case still lacks the cubic invariance used in (18); that is the precise remaining obstruction to extending the reflection argument.

[conic-root-movable-kernel.md](conic-root-movable-kernel.md) extends the central affine-pair mechanism to arbitrary finite actual root configurations: a nonnegative rational kernel vector, with the matrix restricted to its support, gives an effective integral nonbig movable divisor. For $B_{ij}=E_j\ell_i$ off the diagonal and $B_{ii}=0$, spectral radius two supplies such a kernel; spectral radius greater than two supplies movable combinations which may still be big, with no uniform volume bound.

The remaining finite-small-group case has the simultaneous semismall contraction in [finite-small-wilson-contraction.md](finite-small-wilson-contraction.md). If its root rank is $r$, then $h^{1,1}(X)=ih^{1,1}(Y)+r$ and $h^{2,1}(X)=ih^{2,1}(Y)+r$. This gives exact cohomological accounting, but neither an absolute bound for $r$ nor a bound for the target intersection-Hodge numbers.

[positive-genus-rank-reduction.md](positive-genus-rank-reduction.md) gives a different route: an actual positive-genus contraction whose exceptional surface is not quasi-ruled over an elliptic curve lowers Picard rank by one through a small transition without lowering the Hodge sum. Every SQM root of intrinsic genus at least two qualifies; a genus-one root must satisfy the condition on its actual contraction model. Iteration reaches the class $\mathcal R$ defined over the whole deformation-and-flop saturation, but does not close every elliptic big-Wilson-group case. For the finite small group, [the natural smoothing-component theorem](finite-small-wilson-smoothing-component.md) preserves both source Hodge numbers, so its target intersection-Hodge loss cannot be counted as a smooth rank reduction.
