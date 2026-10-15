# Real hyperplane restriction and one-ampleness

Research date: 2026-10-16. Status: new deduction, pending separate independent review. This note supplies the real-class continuation step; it does not assume a semiampleness theorem for real divisors.

## Result

Let $Y$ be a normal projective threefold over $\mathbf C$, and let $B\in N^1(Y)_{\mathbf R}$ be nef. Suppose

$$
B^2S>0\qquad\text{for every prime surface }S\subset Y.
\tag{1}
$$

Then the integral curves $C\subset Y$ satisfying $BC=0$ form an at most countable set. For a very general member $G$ of any very ample linear system, $B|_G$ is ample. Consequently

$$
\boxed{B\text{ is }1\text{-ample as a real numerical divisor class}.}
\tag{2}
$$

The cohomological step uses the following stronger restriction lemma: if $G$ is an effective ample Cartier divisor on an integral projective variety and a real numerical Cartier class $B$ restricts amply to $G$, then $B$ is $1$-ample. Nefness is needed for the first part of the argument, but is unnecessary for this restriction lemma.

## Finiteness on a fixed surface

Fix a prime surface $S\subset Y$ and a projective resolution $\pi:\widetilde S\to S$. The real class

$$
P=\pi^*(B|_S)
$$

is nef and has $P^2=B^2S>0$. It is therefore big, by [Fujino–Miyamoto, Lemma 2.3](https://www.math.kyoto-u.ac.jp/~fujino/Nakai-Moishezon3.pdf#page=3). Write $P\equiv A+E$ with $A$ ample and $E$ an effective real divisor. If an integral curve $\Gamma\subset\widetilde S$ is not a component of $E$, then

$$
P\Gamma=A\Gamma+E\Gamma>0.
$$

Thus every $P$-null curve is among the finitely many components of $E$. In particular, $S$ contains only finitely many integral $B$-null curves.

## Countability and an ample hyperplane restriction

The Hilbert scheme has countably many irreducible components. Numerical curve class is constant in a connected flat family, so the integral curves in a component either all have zero $B$-degree or all have positive $B$-degree.

Suppose there were a positive-dimensional family of distinct integral $B$-null curves. Take an irreducible curve in its parameter space along which the supports vary. The closure of the union of the family is a prime surface $S$: its dimension is at most two, and cannot be one because the curves are distinct. This gives infinitely many $B$-null curves on $S$, contradicting the preceding paragraph. Consequently all Hilbert loci parametrizing integral $B$-null curves are zero dimensional, and there are at most countably many such curves in total.

For each fixed curve $C$, the members of a very ample linear system containing $C$ form a proper closed subset. Choose an integral very general member $G$ containing none of the countably many $B$-null curves. Then

$$
(B|_G)^2=B^2G>0,
\qquad
(B|_G)C>0\quad\text{for every integral curve }C\subset G.
\tag{3}
$$

The Nakai–Moishezon criterion for real line bundles now makes $B|_G$ ample. This criterion applies to singular projective surfaces as well; see [Fujino–Miyamoto, Theorem 1.3](https://www.math.kyoto-u.ac.jp/~fujino/Nakai-Moishezon3.pdf#page=1). Thus (3) uses the real criterion, rather than treating an irrational class as a rational line bundle.

## The restriction lemma for rational classes

Let $V$ be an integral projective variety, let $G$ be an effective ample Cartier divisor, and let $L$ be a Cartier divisor whose restriction to $G$ is ample. Fix a torsion-free coherent sheaf $\mathcal F$ on $V$. Multiplication by an equation of $G$ is injective on $\mathcal F$, so for every integer $m$ and $k\ge0$ there is an exact sequence

$$
0\longrightarrow\mathcal F(mL+kG)
\longrightarrow\mathcal F(mL+(k+1)G)
\longrightarrow(\mathcal F|_G)\otimes\mathcal O_G(mL+(k+1)G)
\longrightarrow0.
\tag{4}
$$

Apply Fujita vanishing on $G$, with ample line bundle $L|_G$ and nef twist $\mathcal O_G((k+1)G)$. There is an integer $m_0$ independent of $k\ge0$ such that

$$
H^j\!\left(G,(\mathcal F|_G)\otimes\mathcal O_G(mL+(k+1)G)\right)=0
\qquad(j>0,\ m\ge m_0,\ k\ge0).
\tag{5}
$$

The form of Fujita vanishing used here holds for arbitrary coherent sheaves on projective schemes; see [Liu–Svaldi, Theorem 3.1](https://arxiv.org/html/2010.12233#S3). For every fixed $m\ge m_0$, equations (4)–(5) identify the groups

$$
H^i(V,\mathcal F(mL+kG))
\simeq H^i(V,\mathcal F(mL+(k+1)G))
\qquad(i\ge2,\ k\ge0).
$$

For this fixed $m$, Serre vanishing makes the groups zero when $k$ is sufficiently large, since $G$ is ample. They therefore vanish already at $k=0$.

To pass to an arbitrary coherent sheaf $\mathcal A$, choose a surjection from a vector bundle $\mathcal E$ with kernel $\mathcal K$. Because $V$ is integral, both $\mathcal E$ and its subsheaf $\mathcal K$ are torsion-free. Their established vanishing and the long exact cohomology sequence give

$$
H^i(V,\mathcal A(mL))=0\qquad(i\ge2,\ m\gg0).
$$

Thus $L$ is $1$-ample. Applying this to a positive Cartier multiple proves the same statement for a rational numerical Cartier class whose restriction to $G$ is ample.

## Passage to a real class

Suppose now that $B|_G$ is ample for a real numerical Cartier class $B$. Fix an ample Cartier divisor $H$ on $V$. For a sufficiently small $\epsilon>0$, the restriction $(B-\epsilon H)|_G$ remains ample. Choose a rational class $A$ sufficiently close to $B-\epsilon H$ that

$$
A|_G\text{ is ample},\qquad B-A\text{ is an ample real class}.
$$

The rational restriction lemma makes $A$ $1$-ample. Choose a positive integer $d$ such that $L=dA$ is Cartier and $1$-ample. Then

$$
B=\frac1dL+(B-A)
$$

is $1$-ample directly by [Totaro, Definition 8.2](https://www.math.ucla.edu/~totaro/papers/public_html/ample.pdf#page=18). His Theorem 8.3 identifies this real definition with the cohomological definition on rational classes and shows that the resulting cone is open. This proves (2), including irrational $B$.

In the residual application, the identity $B^2=Q(B,B)D^2$ and positivity of $D^2$ on every prime surface imply (1) whenever $B$ is nef and $Q(B,B)>0$. The lemma therefore supplies the required open $1$-ample neighborhood at such real classes, without a real good-model or real semiampleness assertion.
