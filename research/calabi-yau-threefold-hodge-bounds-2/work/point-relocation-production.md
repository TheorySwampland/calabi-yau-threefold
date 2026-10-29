# A small adjoint image produces a new admissible model

Date: 2026-10-28. Assigned baseline: 8620a6a. Status: a new bounded sector from an actual birational small-adjoint image, together with a local-model obstruction beyond ordinary-weight dominance; pending separate mathematical review. Birationality of the small-adjoint system is not produced universally.

## A genuine change of class

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $T$ be any smooth projective model birational to $X$, with

$$
L\text{ and }A=L-K_T\text{ integral nef-big},
\qquad A^3\le B.
\tag{1}
$$

The small-adjoint branch has $B=728$.

**Theorem.** If the complete system $|A|$ gives a birational map, there is a smooth projective model $Y$ birational to $X$ and an actual integral divisor $Q$ such that

$$
\boxed{
Q\text{ and }Q-K_Y\text{ are nef-big},\qquad
Q^3\le C(B),
}
\tag{2}
$$

where $C(B)$ is one universal constant. The construction has the form

$$
\boxed{Q=K_Y+6P,\qquad Q-K_Y=6P\text{ ample},}
\tag{3}
$$

with $P$ chosen from a bounded collection of relative very ample classes. Consequently $\mu_{\rm adj}(X)\le C(B)$ in this sector, and the established bounded-adjoint criterion gives a uniform source Hodge bound. If the old objective exceeds $C(B)$, (3) is a strict admissible replacement.

This changes the class and the smooth model. It does not assert that $A-K_T$ is pseudoeffective, preserve all degree-one source sections, or repair the old midpoint by a small modification.

## The actual image has bounded degree

Resolve the whole base ideal of $|A|$:

$$
\sigma:\widehat T\longrightarrow T,
\qquad \sigma^*A=P_0+F,
\qquad P_0\text{ generated},\quad F\ge0.
$$

Both $\sigma^*A$ and $P_0$ are nef. Expanding their cube difference against the effective divisor $F$ gives

$$
P_0^3\le A^3\le B.
\tag{4}
$$

Let $Z\subset\mathbf P^{a-1}$ be the image, where $a=h^0(T,A)$. Birationality identifies its function field with $\mathbf C(X)$ and gives

$$
\deg Z=P_0^3\le B.
\tag{5}
$$

The image is integral and nondegenerate, so $\deg Z\ge a-3$; hence $a\le B+3$. Thus the image dimension, degree and ambient dimension are all bounded. No freeness of $A$ on $T$, normality of $Z$, or bound for the base ideal has been inserted.

Integral projective varieties of fixed dimension and bounded embedded degree form a bounded family; one precise statement is [Stigant, Lemma 2.21](https://link.springer.com/article/10.1007/s00209-023-03236-3). Apply it to these actual images.

## Producing a bounded smooth family

The bounded image family can be replaced by finitely many smooth projective families whose fibres resolve the relevant images. Here is the needed construction in characteristic zero.

For each irreducible parameter component, first restrict to a smooth dense open base with geometrically integral generic fibre. Resolve the total space projectively. After shrinking the base, generic smoothness and openness of the generic birational locus give a smooth projective family whose fibrewise maps are birational to the original fibres. Repeat on the closed complement. Noetherian induction, with finitely many components at each strictly smaller base dimension, gives finitely many families

$$
\mathcal Y_\alpha\longrightarrow S_\alpha
\tag{6}
$$

that contain a smooth model of every image under consideration. This stratification is used instead of assuming one simultaneous resolution over the entire original parameter space.

Choose a relative very ample Cartier divisor $P_\alpha$ for each family. On a fibre $Y$ that is birational to the Calabi–Yau source, its source volume form gives an effective canonical divisor $K_Y^\Omega$. Let $P=P_\alpha|_Y$ and define $Q$ by (3).

The cone theorem makes $Q$ nef. On the $K_Y$-nonnegative part of the curve cone this is immediate. A $K_Y$-negative extremal ray has a rational generator $C$ with $-K_YC\le6$ by [Fujino, Theorem 18.2](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf#page=52). Since $P$ is ample Cartier, $PC\ge1$, so

$$
QC=K_YC+6PC\ge0.
$$

Also $Q=K_Y^\Omega+6P$ is big, while $Q-K_Y=6P$ is ample. Both required conditions are therefore proved on the actual new smooth model.

The cubic intersection

$$
(K_Y+6P)^3
\tag{7}
$$

is locally constant in each smooth projective family (6). There are finitely many connected parameter components, so its maximum on the relevant families is a finite constant $C(B)$. This proves (2). The constant is existential; no small numerical value is claimed.

The construction uses only a bounded image of the original function field. The new class need not be the trace or a multiple of the old $A$ or $L$.

## An explicit section criterion in the source-minimum sector

Suppose additionally that (1) arises from the distinct-point presentation over the actual residual source minimum $H$, outside the inherited Hodge-sum-$42$ alternative. Put $\omega=A^3$ and $a=h^0(T,A)$.

If $a\ge6$, the [arbitrary-six-section alternative](minimum-degree-production.md#the-jet-map-comparison) applied to the actual subsystem $H^0(T,A)\subset H^0(X,H)$ makes its image three-dimensional. Resolving the full system as above, and writing its field degree as $e$, gives

$$
e\deg Z=P_0^3\le\omega,
\qquad \deg Z\ge a-3.
\tag{8}
$$

Therefore

$$
\boxed{
a\ge6\quad\text{and}\quad a>\omega/2+3
\quad\Longrightarrow\quad e=1.
}
\tag{9}
$$

The theorem then applies with $B=728$. This bounds the actual adjoint minimum and source Hodge numbers in the stated section-rich sector, independently of the old maximum point weight or the source volume.

The construction is compatible with the [growing-section-loss requirement](third-system-descent.md#a-minimum-requires-growing-source-codimension). Indeed the map uses at most $B+3$ sections, whereas the source minimum has $h^0(X,H)\ge V/6$. Its source codimension is at least

$$
V/6-B-3.
\tag{10}
$$

Moreover the final class (3) retains the birational function field, not the whole old degree-one system. No fixed-codimension ladder is being promoted to a global-minimum competitor.

The test (9) is sufficient, not necessary. If $|A|$ is known to be birational by another actual construction, the theorem applies directly. Systems with too few sections, lower-dimensional image, or proper image field are not closed by this argument.

## A local modification with a projective-space certificate

The attempted alternative of replacing a point by more complicated local valuations has a useful exact obstruction. It does not assume dominance of the old ordinary moving weight.

Let

$$
f:Z\longrightarrow\mathbf P^3
$$

be a smooth projective birational morphism, an isomorphism away from finitely many points. Put $h=f^*\mathcal O_{\mathbf P^3}(1)$ and $K_f=K_Z+4h$. Let $D$ be an integral $f$-exceptional divisor and $r\ge2$. Assume the actual local adjoint certificate and relative moving condition

$$
N:=rh-D-K_f\text{ is nef},
\qquad -D\text{ is }f\text{-nef}.
\tag{11}
$$

Then

$$
\boxed{
C:=(r-2)h-D=N+K_Z+2h\text{ is nef},
\qquad D^3\le(r-2)^3.
}
\tag{12}
$$

Bigness is not required for this local assertion.

To prove it, first note that every $K_Z$-negative extremal ray has length at most two. For a birational contraction, both the exceptional locus and a nontrivial fibre have dimension at most two. The fibre-locus inequality gives the bound. For a contraction to a surface, apply the same inequality to a general one-dimensional fibre. The inequality is [Wiśniewski, Theorem 1.1, printed p. 143](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0417/LOG_0010.pdf#page=3); its statement applies to a projective manifold without a Fano hypothesis.

A contraction to a curve is impossible here. Two disjoint general fibre divisors would map under $f$ to hypersurfaces in $\mathbf P^3$. Those hypersurfaces intersect along a curve outside the finite exceptional image, contradicting disjointness of their proper transforms. An extremal contraction to a point would require $\rho(Z)=1$, whereas a nontrivial projective birational map to $\mathbf P^3$ gives $\rho(Z)>1$. The identity case is immediate separately.

If $C$ in (12) were not nef, the cone theorem would supply a $K_Z$-negative extremal ray with $C$ negative, since $N+2h$ is nef. Choose a rational generator $\ell$ with $-K_Z\ell\le2$. If $h\ell=0$, the relative hypothesis $-D$ nef rules out negativity. Otherwise $h\ell$ is a positive integer, and

$$
C\ell=N\ell+K_Z\ell+2h\ell\ge0,
$$

again a contradiction. Finally all mixed intersections involving $h$ and $D$ vanish because the exceptional support maps to points. Thus

$$
0\le C^3=(r-2)^3-D^3,
$$

which proves (12).

## The exact consequence for an actual gluing construction

Suppose an actual smooth global point replacement has been constructed with trace $H$ and final divisors

$$
L_{\rm new}=\pi^*H-\sum_iD_i,
\qquad A_{\rm new}=L_{\rm new}-K\text{ nef-big},
$$

with $L_{\rm new}$ nef-big as well. Suppose each disjoint local block is identified with a projective local model of the preceding type, with its actual adjoint restriction equal to $r_i h_i-D_i-K_{f_i}$. Relative nefness of $-D_i$ follows from the final moving divisor. Under these explicit local certificate and gluing hypotheses, (12) gives

$$
\boxed{
L_{\rm new}^3=V-\sum_iD_i^3
\ge V-\sum_i(r_i-2)^3=\nu.
}
\tag{13}
$$

This rules out objective decrease through that certified mechanism even if ordinary weights decrease and additional local valuations appear. It extends the simple local-splitting obstruction by retaining the whole relative canonical divisor.

No assertion is made that every abstract local model algebraizes to a prescribed global family, or that every global point replacement has the local nef certificate (11). The global model and these restrictions are hypotheses in (13).

## Remaining relocation

The small birational adjoint image gives a real change of smooth model and integral class with a uniformly bounded objective. Criterion (9) produces that bounded sector from an actual section count. It does not force that count or birationality throughout the surviving high-weight class.

The local projective-space calculation excludes another proposed mechanism beyond old-weight dominance. A useful remaining replacement must either exploit the bounded birational image sector, produce a different global positivity certificate, or change the source class/model in a way not covered by the local conditions (11). No unrestricted Hodge bound is claimed.
