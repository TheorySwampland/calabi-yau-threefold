# Crepant resolution of a bounded canonical family

Research date: 2026-10-12. Status: established consequence of the cited theorems, with a separate three-dimensional proof below. This supplies the Hodge-number step for an ambient construction; it does not show that every Calabi–Yau threefold admits that construction.

## Degree criterion

Fix a positive integer $n$ and a real number $V>0$. Consider all normal projective $n$-folds $W$ over $\mathbb C$ satisfying

\[
W\text{ is Gorenstein canonical},\qquad K_W\sim0,
\]

and carrying a nef and big Cartier divisor $A$ with

\[
0<A^n\le V.
\tag{1}
\]

Then the Hodge diamonds of **all** smooth projective crepant resolutions

\[
g:X\longrightarrow W
\]

belong to a finite set depending only on $n,V$. No choice of a preferred crepant resolution is needed. The claim includes ample $A$ and does not require $A$ itself to be base point free.

### Uniform free multiple

The effective base-point-free theorem gives a uniform integer

\[
m(n,a)=2^{n+1}(n+1)!(\lceil a\rceil+n)
\]

when $L$ is nef Cartier and $aL-(K_W+\Delta)$ is nef and log big on a projective log canonical pair. See [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf), which contains Kollár's klt theorem. Apply this with $\Delta=0$, $L=A$, and $a=1$. Canonical singularities are klt, so there are no lc centres imposing additional log-bigness conditions.

Thus

\[
D=m(n,1)A
\]

is a big base-point-free Cartier divisor with

\[
D^n\le m(n,1)^nV.
\tag{2}
\]

For threefolds, $m(3,1)=1536$.

### Stringy invariant

[Borisov–Li, *On complete intersections with trivial canonical class*, Corollary 3.3](https://arxiv.org/html/1404.7490#S3), applied with $d=m(n,1)^nV$, states precisely that the stringy $E$-functions of these $W$ belong to a finite set. Their definition of weak Calabi–Yau requires normality, Gorenstein canonical singularities and $K_W\sim0$; intermediate $H^i(\mathcal O_W)$-vanishing is not required.

[Batyrev, *Stringy Hodge numbers of varieties with Gorenstein canonical singularities*, Theorem 3.12](https://arxiv.org/html/alg-geom/9711008) gives, for every projective crepant resolution with smooth source,

\[
E_{\mathrm{st}}(W;u,v)=E(X;u,v).
\tag{3}
\]

Because $X$ is smooth and projective,

\[
E(X;u,v)=\sum_{p,q}(-1)^{p+q}h^{p,q}(X)u^pv^q.
\tag{4}
\]

Each coefficient therefore recovers one Hodge number with a known sign. Finiteness of the functions in (3) proves the degree criterion. In particular, for a fixed $W$, all its smooth projective crepant resolutions have the same Hodge diamond, even if there are infinitely many birational models or ample cones.

This argument does not need a uniform bound on the discrepancy coefficients of arbitrary resolutions. It also does not assume that all canonical $W$ admit a crepant resolution: the statement concerns every such resolution when one exists.

## Anticanonical section application

Suppose $Z$ is a projective canonical Gorenstein fourfold with $-K_Z$ nef and big, and $W\in|-K_Z|$ is a normal Cartier divisor with canonical singularities. Set

\[
A=(-K_Z)|_W.
\]

Adjunction gives $K_W\sim0$, and $W$ is Gorenstein. The restriction $A$ is nef and

\[
A^3=(-K_Z)^4>0,
\tag{5}
\]

so it is big. Consequently, a uniform upper bound $(-K_Z)^4\le V_4$ is sufficient for the preceding criterion, with $n=3$ and $V=V_4$. The divisor $1536A$ has volume at most $1536^3V_4$.

In particular, this covers canonical anticanonical sections of canonical Gorenstein Fano fourfolds with uniformly bounded anticanonical volume. Neither $|-K_Z|$ nor $|A|$ needs to be base point free. The existence and canonicality of the chosen section remain hypotheses.

If one instead wants a free multiple on the ambient fourfold, Fujino's theorem with $n=4$, $L=-K_Z$ and $a=1$ gives $m=19200$. Restricting that free bundle to $W$ also supplies the needed polarization.

The related smooth-boundary application is recorded in [nef-big-fourfold-extension.md](nef-big-fourfold-extension.md). Once that argument produces a nef and big Cartier divisor $H$ on the smooth Calabi–Yau threefold with $H^3\le V_4$, the degree criterion applies directly to the smooth threefold itself. Passing through a singular target or a family of crepant resolutions is unnecessary in that case.

## Known complete-intersection subclass

The arbitrary-codimension base-point-free complete-intersection case is already covered by [Borisov–Li, Theorem 5.2](https://arxiv.org/html/1404.7490#S5). Fix the resulting dimension $n$, but allow the codimension $k$ to vary. Let $P$ be normal projective Gorenstein canonical with $-K_P$ big and base point free, and suppose

\[
D_1+\cdots+D_k=-K_P
\]

with each $D_i$ a base-point-free Cartier divisor. Connected components of scheme-theoretic intersections of sections of these bundles are birationally bounded whenever they are normal Gorenstein canonical $n$-folds with trivial canonical class. This includes special sections satisfying those hypotheses, not just general sections. Their proof supplies a big base-point-free divisor of uniformly bounded volume, so Corollary 3.3 and (3) give the Hodge bound for all smooth projective crepant resolutions. This is a known bounded subclass, not a new result of this exploration.

## Bounded-family theorem in dimension three

There is an independent statement that needs neither $K_W\sim0$ nor the Gorenstein assumption:

> Let $\mathcal W$ be a bounded collection of normal projective canonical threefolds over $\mathbb C$. Then the Hodge numbers of every smooth projective crepant resolution of every $W\in\mathcal W$ are uniformly bounded.

Here bounded means that the $W$ occur as fibres of finitely many projective morphisms over bases of finite type. Canonical includes the usual assumption that $K_W$ is $\mathbb Q$-Cartier. The proof uses only ordinary resolutions in families, not simultaneous crepant resolutions or a relative $\mathbb Q$-Gorenstein structure.

### Pointwise comparison

Fix any smooth projective resolution $f:R\to W$ and a smooth projective crepant resolution $g:X\to W$. Canonicality gives

\[
K_R=f^*K_W+B_R,\qquad B_R\ge0.
\tag{6}
\]

If a prime divisor $E$ over $W$ is exceptional over $R$, then

\[
a(E,W)=a(E,R)+\operatorname{ord}_E(B_R)>0.
\tag{7}
\]

The strict inequality holds because smooth $R$ is terminal. Thus every discrepancy-zero exceptional divisor over $W$ already appears as a divisor on $R$. Every divisor of $X$ either corresponds to a divisor on $W$ or has discrepancy zero because $g$ is crepant. Hence every divisor of $X$ appears on $R$.

There is therefore a common open set

\[
U\subset X,\qquad U\subset R,\qquad
\operatorname{codim}_X(X\setminus U)\ge2.
\tag{8}
\]

For completeness, normalize the graph of the birational map, with projections $p:G\to X$ and $q:G\to R$. The closed set

\[
p\bigl(\operatorname{Exc}(p)\cup\operatorname{Exc}(q)\bigr)
\]

cannot contain a divisor of $X$: a divisor from $\operatorname{Exc}(p)$ contradicts normality of $X$, while a divisor from $\operatorname{Exc}(q)$ would give a prime divisor of $X$ absent from $R$, contrary to (7). Its complement gives (8). The complement in $R$ is allowed to contain divisors.

Put $C=X\setminus U$. For $0\le k\le3$, support duality on the smooth real six-manifold $X$ gives

\[
H_C^k(X,\mathbb Q)\cong H_{6-k}(C,\mathbb Q)=0,
\tag{9}
\]

since the real dimension of $C$ is at most two. Thus $H^k(X,\mathbb Q)\to H^k(U,\mathbb Q)$ is injective.

For a smooth open variety $U$, the image of the cohomology of any smooth proper compactification is exactly its lowest-weight part: [Deligne, *Théorie de Hodge II*, Corollary 3.2.17, p. 39](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). Applying this to both compactifications yields a surjection of pure Hodge structures

\[
H^k(R,\mathbb Q)\twoheadrightarrow
W_kH^k(U,\mathbb Q)\cong H^k(X,\mathbb Q),
\qquad 0\le k\le3.
\tag{10}
\]

Therefore

\[
h^{p,q}(X)\le h^{p,q}(R)\qquad(p+q\le3).
\tag{11}
\]

Poincaré duality, $h^{p,q}=h^{3-p,3-q}$ for smooth projective threefolds, extends (11) to every $p,q$. Thus **any one ordinary smooth projective resolution of $W$ bounds every smooth projective crepant resolution of $W$ term by term**.

### Finite family of ordinary resolutions

[Nicaise, *Relative motives and the theory of pseudo-finite fields*, Proposition 5.4 and Definition 5.3, pp. 15–16](https://modnet.imj-prg.fr/preprints/papers/archive/46.pdf) gives a finite stratification of a finite-type base into smooth locally closed strata over which the reduced family admits a resolution smooth over the stratum, obtained by blow-ups with centres smooth over that stratum. For a projective input these resolution families are projective.

Concretely, one resolves the generic fibre, spreads the resolution over a nonempty open subset of each irreducible base component, and then treats the closed complement. The complement has smaller dimension; Noetherian induction produces finitely many strata. Refinement ensures that the maps on the integral fibres under consideration are resolutions.

The resulting ordinary resolutions $R$ lie in finitely many smooth projective families. Their Hodge numbers are constant on each connected base stratum, so a finite maximum of their Hodge diamonds bounds all the $X$ by (11). This proves the bounded-family theorem without bounding indices or discrepancy denominators in the original family.

## Scope

* The degree criterion works in every fixed dimension and is the direct route for an anticanonical section with bounded normal volume.
* The pointwise comparison proof uses dimension three to cover every cohomological degree using (9) and Poincaré duality. It should not be silently promoted to that same all-degree statement in higher dimension.
* Neither result proves that the crepant resolutions themselves form a bounded family of varieties. The conclusion needed here is the finite set of Hodge diamonds.
* Arbitrary noncrepant resolutions are excluded: further blow-ups can add Picard classes and curve cohomology without changing the target.
