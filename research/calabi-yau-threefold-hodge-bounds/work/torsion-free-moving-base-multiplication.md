# Torsion-free moving-base multiplication

Date: 2026-10-27. Status: new mixed multiplication theorem, pending separate mathematical review. The Cartier base hypothesis in the [Konno interface](konno-mixed-quartic-interface.md) is unnecessary on the actual integral moving curve in the smooth canonical resolution. Its complete torsion-free base ideal has only constant global dual sections. The dual of its evaluation kernel is globally generated, and a strict degree comparison gives the required multiplication. Every section and every product remains on the original curve; no normalization or conductor descent is used.

Current status: the [exact fixed-divisor quotient theorem](canonical-quartic-fixed-quotient.md) further proves $Q_4(R)\simeq\mathcal Q(Z)$ and $\operatorname{coker}\tau=0$ for the actual source, without vanishing of $H^0(Z,-K)$. The mixed-product and complete-base mechanisms below remain valid; the possible quotient in (5) no longer represents an open gluing problem.

## Result

Let $\Sigma$ be the actual smooth canonical resolution in the large-volume minimum-selector branch, and write

$$
K=K_\Sigma,\qquad |K|=|M|+Z,\qquad
C\in|M|\text{ general and integral},\qquad D=C+Z\in|K|.
\tag{1}
$$

Assume $Z\ne0$. The established hypotheses give $q(\Sigma)=0$, $K$ and $M$ nef and big, and $|2K|$ free. Because $C$ is a Cartier divisor in the smooth surface $\Sigma$, it is Gorenstein, with

$$
\omega_C=\mathcal O_C(2K-Z).
\tag{2}
$$

Use the moving-curve restriction convention

$$
\begin{aligned}
P&=H^0(C,M),& U&=H^0(C,\omega_C),\\
W_j&=\operatorname{im}\bigl(H^0(D,jK)\to H^0(C,jK)\bigr),&
K_4&=H^0(C,4K-Z).
\end{aligned}
\tag{3}
$$

Then, without any Cartier condition on the base scheme of $|\mathcal O_C(M)|$,

$$
\boxed{K_4=P\,H^0(C,3K)+U W_2.}
\tag{4}
$$

Together with the exact cubic restriction calculation, this gives canonical surjections

$$
\boxed{
P\otimes H^0(Z,-K)^*
\twoheadrightarrow
\frac{K_4}{P W_3+U W_2}
\twoheadrightarrow\operatorname{coker}\tau.
}
\tag{5}
$$

Here $\operatorname{coker}\tau$ is the extra term in the [actual global quartic gluing sequence](fixed-cycle-quartic-gluing-obstruction.md). Consequently, for $r=h^0(X,H)$ on the source threefold,

$$
\boxed{
\dim\mathcal Q(Z)\le q_4
\le\dim\mathcal Q(Z)+(r-2)h^0(Z,-K).
}
\tag{6}
$$

The [intrinsic quotient](fixed-cycle-francia-multiplication.md) is

$$
\mathcal Q(Z)=
H^0(Z,4K)/\operatorname{im}\bigl(\operatorname{Sym}^2H^0(Z,2K)\bigr).
\tag{7}
$$

In particular,

$$
\boxed{H^0(Z,-K)=0\quad\Longrightarrow\quad Q_4(R)\simeq\mathcal Q(Z).}
\tag{8}
$$

If $Z$ also has no degree-one Francia cycle, then $q_4=0$ and the [known degree-four generation theorem](free-double-quartic-generation.md) gives generation of the actual source ring in degrees at most three. The [exact quotient theorem](canonical-quartic-fixed-quotient.md) now removes the negative-canonical vanishing hypothesis from this conclusion.

## The complete base ideal has no extra global dual section

We first prove a statement for any integral projective curve $C$ over $\mathbf C$. Let $L$ be a line bundle with $P=H^0(C,L)\ne0$, and let its complete base ideal be

$$
\mathfrak b=
\operatorname{im}\bigl(P\otimes L^{-1}\longrightarrow\mathcal O_C\bigr).
\tag{9}
$$

Write $\mathfrak b^\vee=\mathcal Hom_C(\mathfrak b,\mathcal O_C)$. Since $\mathfrak b$ is a rank-one ideal on an integral curve, every section of $\mathfrak b^\vee$ is multiplication by a rational function $f$ satisfying $f\mathfrak b\subseteq\mathcal O_C$.

Every section of $P$ lies in $H^0(C,\mathfrak bL)$. Thus $f$ sends each such section to a regular section of $L$. Completeness gives

$$
fP\subseteq H^0(C,L)=P.
\tag{10}
$$

Multiplication by $f$ is an endomorphism of the nonzero finite-dimensional complex vector space $P$. Choose an eigenvector $0\ne s\in P$, with eigenvalue $\lambda$. Then $(f-\lambda)s=0$ at the generic point. Integrality implies $f=\lambda$. The constant multipliers are all present, so

$$
\boxed{H^0(C,\mathfrak b^\vee)=\mathbf C.}
\tag{11}
$$

This replaces $h^0(\mathcal O_C(\zeta))=1$ when the complete base ideal is not invertible. It uses the actual complete section space, rather than a chosen pencil.

Suppose now that $C$ is Gorenstein, and put $\Xi=V(\mathfrak b)$. The exact sequence

$$
0\longrightarrow\mathfrak b\omega_C
\longrightarrow\omega_C
\longrightarrow\omega_C|_\Xi\longrightarrow0
\tag{12}
$$

and Serre duality identify the dual of $H^1(\mathfrak b\omega_C)\to H^1(\omega_C)$ with the isomorphism $H^0(\mathcal O_C)\to H^0(\mathfrak b^\vee)$ in (11). Hence

$$
\boxed{H^0(C,\omega_C)\twoheadrightarrow H^0(\Xi,\omega_C|_\Xi).}
\tag{13}
$$

The finite scheme $\Xi$ may be nonreduced and non-Cartier. No change to that scheme occurs in (12)–(13).

## A multiplication lemma for the generated torsion-free part

Continue on an integral projective Gorenstein curve. Set

$$
F=\mathfrak bL,\qquad
\ell=\operatorname{length}(\mathcal O_C/\mathfrak b),\qquad
d=\deg L-\ell=\deg F.
\tag{14}
$$

The evaluation sequence is

$$
0\longrightarrow\mathcal S
\longrightarrow P\otimes\mathcal O_C
\longrightarrow F\longrightarrow0.
\tag{15}
$$

Both $F$ and $\mathcal S$ are torsion-free. At a closed point of a Gorenstein curve, a torsion-free module has depth one. Local duality therefore gives

$$
\mathcal Ext_C^1(F,\mathcal O_C)=0.
\tag{16}
$$

More explicitly, over a one-dimensional Gorenstein local ring, this Ext group is Matlis dual to the zeroth local cohomology of $F$, which is zero. This is the specialization of [Stacks, Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0A81); completion is faithfully flat, so it also gives the asserted vanishing before completion. The cohomological duality used here and below is [Stacks, Lemma 53.4.1(5)](https://stacks.math.columbia.edu/tag/0E31).

Dualizing (15) is consequently exact:

$$
0\longrightarrow F^\vee
\longrightarrow P^*\otimes\mathcal O_C
\longrightarrow\mathcal S^\vee\longrightarrow0.
\tag{17}
$$

In particular $\mathcal S^\vee$ is globally generated. Its degree is precisely $d$. To see this without an invertibility assumption, dualize $0\to\mathfrak b\to\mathcal O_C\to\mathcal O_\Xi\to0$:

$$
0\longrightarrow\mathcal O_C
\longrightarrow\mathfrak b^\vee
\longrightarrow\mathcal Ext_C^1(\mathcal O_\Xi,\mathcal O_C)
\longrightarrow0.
\tag{18}
$$

The final sheaf has length $\ell$, again by one-dimensional Gorenstein local duality. Thus $\deg F^\vee=\ell-\deg L=-d$, and (17) gives

$$
\boxed{\deg\mathcal S^\vee=d=\deg L-\ell.}
\tag{19}
$$

For any coherent sheaf $Q$ of generic rank $a$ on $C$, use $\deg Q=\chi(Q)-a\chi(\mathcal O_C)$. A globally generated such sheaf has nonnegative degree, including when it has finite torsion: choose $a$ global sections independent at the generic point. They inject $\mathcal O_C^a$ into $Q$ with finite cokernel, whose length is $\deg Q$.

Let $T$ be a line bundle satisfying

$$
\deg T>\deg\omega_C+d.
\tag{20}
$$

If $H^1(C,\mathcal S\otimes T)$ were nonzero, Serre duality would give a nonzero map

$$
T\otimes\omega_C^{-1}\longrightarrow\mathcal S^\vee.
\tag{21}
$$

It is injective because $C$ is integral and $\mathcal S^\vee$ is torsion-free. Its quotient is globally generated, being a quotient of $\mathcal S^\vee$. Nonnegativity of that quotient's degree would imply

$$
d=\deg\mathcal S^\vee
\ge\deg T-\deg\omega_C,
\tag{22}
$$

contrary to (20). Therefore $H^1(C,\mathcal S\otimes T)=0$. Tensoring (15) by $T$ proves the multiplication lemma

$$
\boxed{
\deg T>\deg\omega_C+\deg L-\ell
\quad\Longrightarrow\quad
P\otimes H^0(C,T)\twoheadrightarrow H^0(C,\mathfrak bLT).
}
\tag{23}
$$

The argument uses the full evaluation kernel, so it does not require two sections to generate a noninvertible stalk of $F$.

## Application to the actual moving curve

Return to (1) and take $L=\mathcal O_C(M)$. Its section space $P$ is complete. In the actual source,

$$
\dim P=p_g(\Sigma)-1=r-2,
\tag{24}
$$

by $q(\Sigma)=0$ and $0\to\mathcal O_\Sigma\to\mathcal O_\Sigma(M)\to\mathcal O_C(M)\to0$.

Put $b=CZ=MZ$. This number is positive: otherwise Hodge index for the nef and big divisor $M$ gives $Z^2<0$, and then $KZ=(M+Z)Z<0$, contradicting nefness of $K$. Adjunction makes $b$ even, so in fact $b\ge2$.

For $T=\mathcal O_C(3K)$, the strict difference in (20) is

$$
\begin{aligned}
\deg T-\deg\omega_C-\deg F
&=3KC-(2K-Z)C-(M^2-\ell)\\
&=2b+\ell>0.
\end{aligned}
\tag{25}
$$

Therefore (23) gives

$$
\boxed{P\otimes H^0(C,3K)
\twoheadrightarrow H^0(C,\mathfrak b(4K-Z)).}
\tag{26}
$$

This fills the kernel of restriction of $K_4$ to the full base scheme $\Xi$.

By (13), $U$ restricts onto $\omega_C|_\Xi$. The subspace $W_2$ is free on $C$, since it contains restrictions of the free surface system $|2K|$. Choose $w\in W_2$ that is a unit on the finite support of $\Xi$. Multiplication by $w$ and (13) give

$$
U W_2\twoheadrightarrow H^0(\Xi,\mathcal O_C(4K-Z)|_\Xi).
\tag{27}
$$

Equations (26)–(27) prove (4). The exact finite correction $\ell$ in the evaluation-kernel degree has the favorable sign in (25); noninvertibility of the complete base ideal creates no additional quartic quotient.

## The former global obstruction

The [exact cubic restriction sequence](konno-mixed-quartic-interface.md#the-exact-cubic-restriction-cokernel), which has no Cartier base hypothesis, is

$$
0\longrightarrow W_3\longrightarrow H^0(C,3K)
\longrightarrow H^0(Z,-K)^*\longrightarrow0.
\tag{28}
$$

Divide (4) by $P W_3+U W_2$ and use (28). This gives the first surjection in (5). The second follows because those two product spaces are actual degree-one times degree-three products and actual degree-two mixed products on $D$. Lifted quadratic relations on $Z$ can only reduce the quotient. The exact global gluing sequence and (24) now prove (6)–(8).

The result works on $C\subset\Sigma$. Its possible non-Gorenstein image after contracting null curves is not substituted into (16), and no sections on a normalization are counted as descended sections. The case $Z=0$ is the already established irreducible canonical-member case and is not needed for the strict inequality above. Equation (4) supplies the Cartier-free mixed-product mechanism; the [exact quotient theorem](canonical-quartic-fixed-quotient.md) additionally proves that the last term $\operatorname{coker}\tau$ in (5) is zero.
