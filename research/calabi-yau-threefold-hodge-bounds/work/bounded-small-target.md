# Bounded rank-one target

Research date: 2026-10-12. This strengthens the rank-two source result of [small-source.md](small-source.md). The proof below uses uniform effective base-point-freeness; it does not require an integral comparison of the resolution and smoothing cohomology lattices.

## Theorem

Let $\mathcal C$ be a class of smooth strict projective Calabi–Yau threefolds of Picard rank two contained in finitely many smooth projective families of finite type. Consider all primitive small contractions

\[
X\xrightarrow{\pi}Z,\qquad X\in\mathcal C,
\]

and all their smooth projective smoothings $Y$. Then these $Y$ form a bounded family of rank-one Calabi–Yau threefolds. In particular they belong to finitely many smooth deformation classes.

There is a finite set of positive integers, determined by the source families, containing the degrees of ample polarizations that can be chosen on all these targets. Their ample Hilbert polynomials also belong to a finite set.

Consequently, bounded rank-two fibered sources cannot produce infinitely many rank-one smooth target deformation classes by a single primitive small transition. This uses the known boundedness of fibered Calabi–Yau threefolds as an input. It does not assert that all rank-one Calabi–Yau threefolds admit such a presentation.

## Fixed wall class

The marked-family argument in [small-source.md](small-source.md) gives at most two small-contraction rays on the very general fiber of each connected source family, and every special-fiber small ray is one of them. When a fiber admits a fibration, at most one of those rays is small.

For each such small ray $R_i$, its orthogonal hyperplane has rank one in the marked divisor lattice because $\rho(X)=2$. Choose the primitive generator $L_i$ pointing into the nef cone. The corresponding ray in the nef cone is big, so

\[
d_i=L_i^3>0,\qquad c_i=c_2(X)\cdot L_i
\tag{1}
\]

are fixed integers. On any family member whose small contraction uses $R_i$, this same numerical class is nef and big and supports that contraction. An integral representative is a line bundle since $H^2(\mathcal O_X)=0$. Torsion choices do not change (1) or nefness.

Across finitely many source families there are only finitely many pairs $(d_i,c_i)$. This fixed-polarization conclusion uses rank two: in larger rank a contraction wall contains many independent integral divisor classes, so a fixed numerical curve ray alone would not select a bounded polarization.

## Uniform descent multiple

The effective base-point-free theorem says that for a nef Cartier divisor $L$ on a projective klt $n$-fold, with $aL-K_X$ nef and big, a base-point-free multiple can be chosen depending only on $n$ and $a$. We may use

\[
m(n,a)=2^{n+1}(n+1)!(\lceil a\rceil+n).
\]

See [Fujino, *Effective Base Point Free Theorem for Log Canonical Pairs—Kollár Type Theorem*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf), which includes the smooth klt case of Kollár's theorem.

For $K_X=0$ and $L=L_i$ nef and big, take $n=3$ and $a=1$. The single integer

\[
m_0=1536
\tag{2}
\]

therefore makes $|m_0L_i|$ base point free for every source under consideration. The large numerical value is irrelevant to boundedness.

Let $f:X\to\mathbf P^N$ be this morphism. It is constant on every connected fiber of $\pi$, because $L_i$ has degree zero on all the exceptional curves. Thus $f=g\circ\pi$ for a morphism $g:Z\to\mathbf P^N$. One can see the factorization by taking the image of $(\pi,f)$: its projection to normal $Z$ is proper with one-point fibers, hence finite and birational, hence an isomorphism.

The map $g$ is finite onto its image. Otherwise a positive-dimensional fiber contains a curve; a curve of $X$ dominating it would have $L_i$-degree zero without being contracted by $\pi$, contradicting that $L_i$ supports precisely the given contraction. Consequently

\[
A=g^*\mathcal O_{\mathbf P^N}(1)
\]

is an ample Cartier divisor on $Z$ and

\[
\pi^*A=m_0L_i.
\tag{3}
\]

This proves the needed uniform Cartier descent without bounding the local class group or the singularity index. Neither $g$ nor the original base-point-free map needs to be an embedding.

## Extension to every smoothing

The target has rational singularities, so

\[
H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\]

The relative Picard scheme therefore extends $A$ over a sufficiently small disk in any smoothing component. Ampleness is open, so its restriction $A_t$ to each sufficiently nearby smooth fiber is ample. This uses the Picard argument recorded in [primitive-transition.md](primitive-transition.md); it does not select only one preferred smoothing branch.

Rationality of $\pi$ gives $R\pi_*\mathcal O_X=\mathcal O_Z$. Projection formula and constancy of Euler characteristic in the smoothing therefore give, for every integer $k$,

\[
\begin{aligned}
\chi(Y,\mathcal O_Y(kA_t))
&=\chi(Z,\mathcal O_Z(kA))\\
&=\chi(X,\mathcal O_X(km_0L_i))\\
&=\frac{m_0^3d_i}{6}k^3+\frac{m_0c_i}{12}k.
\end{aligned}
\tag{4}
\]

In particular,

\[
A_t^3=m_0^3d_i,\qquad
c_2(Y)\cdot A_t=m_0c_i.
\tag{5}
\]

These are finite sets of numerical data, independent of the singularity complexity and the chosen smoothing component. Small-transition topology gives $\rho(Y)=\rho(X)-1=1$.

## Boundedness

Equation (4) gives finitely many ample Hilbert polynomials. Polarized normal complex threefolds with a fixed ample Hilbert polynomial form a bounded family, by [Kollár, *Toward Moduli of Singular Varieties*, Theorem 2.1.3](https://www.numdam.org/item/CM_1985__56_3_369_0.pdf). Applied to the smooth $Y$, this proves the theorem directly.

There is also an explicit universal embedding multiple. [Fujino, *Kollár-Type Effective Freeness for Quasi-Log Canonical Pairs*, Theorem 1.2, Corollary 1.4, and Remark 1.3](https://www.math.kyoto-u.ac.jp/~fujino/kollar-qlc.pdf) allows

\[
r_0=2^4\,4!\,(1+3)\,4=6144
\]

for very ampleness of $r_0A_t$ on a smooth Calabi–Yau threefold. Hence the embeddings can be chosen with degrees

\[
(r_0A_t)^3=r_0^3m_0^3d_i
\]

and Hilbert polynomials obtained from (4) by replacing $k$ with $r_0k$. These are again finite sets. The corresponding finite union of Hilbert schemes provides a concrete bounded parameter space; no effective estimate of its number of components is needed.

The smooth strict Calabi–Yau locus in these finite-type parameter spaces has finitely many connected components after finite stratification. Thus only finitely many smooth deformation classes occur. This conclusion is stronger than the earlier finiteness of Hodge pairs.

The rank-one hypothesis also handles continuation beyond a small smoothing disk. Along any smooth projective deformation path, $A_t$ extends locally because $H^2(\mathcal O)=0$. Its positive cube is preserved. On a rank-one projective fiber its numerical class must therefore be a positive multiple of an ample class, so it remains ample. Accordingly the same polarization data bound all smooth projective members of the resulting deformation classes, not merely fibers chosen very close to the singular target.

## Scope

This is a derived boundedness theorem for a specified one-step construction. Its inputs are the established small-ray persistence argument, an effective base-point-free theorem, line-bundle extension, and boundedness with fixed ample Hilbert polynomial.

It does not imply that a Hodge-bounded source class is algebraically bounded. It also does not supply a presentation of an arbitrary rank-one Calabi–Yau threefold as the smoothing of a primitive small contraction from a bounded rank-two source. That coverage problem remains the missing input for using this construction to settle the unrestricted rank-one case.

Two optional refinements remove the factor $m_0$ in (3)–(5): [cartier-descent.md](cartier-descent.md) uses two consecutive globally generated powers, while [integral-small-transition.md](integral-small-transition.md) identifies the degree-zero Picard lattice by integral Leray cohomology. Both give an ample smoothing class with cube $d_i$ and $c_2$ pairing $c_i$. The latter note also records the sharper very-ampleness theorem that $8A_t$ is very ample, giving embedding degree $512d_i$. These refinements agree with the boundedness conclusion above and are unnecessary for its proof.
