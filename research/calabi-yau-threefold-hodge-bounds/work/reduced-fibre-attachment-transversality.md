# Transversality of an attachment to a reduced fibre

Date: 2026-10-25. Status: direct cohomological deduction, pending separate mathematical review. Vanishing of $R^1f_*\mathcal O_X$ for a proper morphism with fibres of dimension at most one forces an external curve to meet any connected reduced fibre subcurve in exactly one reduced point. If that fibre is cut out in a Cartier divisor by a parameter pulled back from the target, the conclusion is $E\cdot C=1$. This proves transversality to the divisor, but does not exclude attachment anywhere on an already singular conic fibre or repeated attachments to one original fibre.

## Vanishing on a fibre subscheme

Let $f:X\to Y$ be a proper morphism of complex algebraic varieties such that

$$
\dim f^{-1}(y)\le1\quad\text{for every }y,
\qquad R^1f_*\mathcal O_X=0.
\tag{1}
$$

If $T\subseteq f^{-1}(y)$ is any closed subscheme, reduced or nonreduced, then

$$
\boxed{H^1(T,\mathcal O_T)=0.}
\tag{2}
$$

Indeed, write $\mathcal I_T$ for its ideal sheaf in $X$. The proper cohomological-dimension theorem gives $R^2f_*\mathcal I_T=0$, since every fibre has dimension at most one; see [Stacks Project, Lemma 32.19.2, Tag 0E7D](https://stacks.math.columbia.edu/tag/0E7D). The higher-direct-image sequence of

$$
0\longrightarrow\mathcal I_T\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_T\longrightarrow0
\tag{3}
$$

therefore gives $R^1f_*\mathcal O_T=0$. Since $T$ maps to the single closed point $y$, this is (2).

The proof also applies to a closed subscheme whose support lies in $f^{-1}(y)$ but whose scheme structure maps to an infinitesimal neighbourhood of $y$: its image is finite over $\mathbf C$, and the same vanishing computes its first cohomology. No flat-base-change assertion for $R^1f_*\mathcal O_X$ is being used.

For the semismall crepant morphism in the research program, $X$ is smooth and $Y$ has rational singularities, so (1) holds. The argument itself needs neither a Calabi–Yau hypothesis nor an ordinary normal bundle.

## The scheme-theoretic intersection

Let $F,C\subset f^{-1}(y)$ be connected reduced projective curves with no common irreducible component. Assume that $Z=F\cap C$ is nonempty. Then

$$
\boxed{\operatorname{length}(F\cap C)=1.}
\tag{4}
$$

In particular the intersection is a single reduced point, with its scheme structure inherited from the ambient $X$.

To prove this, apply (2) to the scheme-theoretic union $T=F\cup C$. The usual intersection sequence is

$$
0\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_F\oplus\mathcal O_C
\longrightarrow\mathcal O_Z\longrightarrow0.
\tag{5}
$$

Connectedness, reducedness and properness give $H^0(\mathcal O_F)=H^0(\mathcal O_C)=\mathbf C$. The map from these constants to $H^0(\mathcal O_Z)$ has one-dimensional image, consisting of their differences. By (2) this map is surjective. Since a finite complex scheme has $h^0(\mathcal O_Z)=\operatorname{length}Z$, the length is one.

This proof handles reducible $F$ without selecting a preferred component. It excludes both two distinct intersection points and a nonreduced intersection concentrated at one point. The genus-zero condition is automatic from (2), rather than an additional assumption.

Reducedness of $F$ can be replaced by the exact condition $H^0(F,\mathcal O_F)=\mathbf C$. The same proof then works with a nonreduced $F$. Without that condition, it only bounds the intersection length by the dimension of the image of $H^0(\mathcal O_F)$ in $H^0(\mathcal O_Z)$.

## Passage to the divisor intersection

Now assume $X$ is smooth of dimension three, $E\subset X$ is an effective Cartier divisor, and $C\not\subset E$ is a smooth curve contracted to $y$. Suppose every point of $C\cap E$ lies on a connected reduced curve $F\subset E\cap f^{-1}(y)$ and, near these points,

$$
\mathcal I_F=(e,f^*t),
\tag{6}
$$

where $e$ is a local equation of $E$ and $t\in\mathfrak m_{Y,y}$. Since $f^*t$ vanishes identically on $C$,

$$
\mathcal I_C+\mathcal I_F
=\mathcal I_C+(e),
\qquad C\cap F=C\cap E
\tag{7}
$$

scheme-theoretically. Equations (4) and (7) give

$$
\boxed{E\cdot C=1.}
\tag{8}
$$

Consequently $E$ is smooth at the intersection point and $C$ is transverse to it. Indeed, the local defining equation $e$ restricts to a uniformizer on the smooth curve $C$. Its differential is therefore nonzero on the tangent line of $C$, which proves both assertions. If $E$ was only assumed normal, (8) in particular shows that the attachment avoids its singular locus.

A useful sufficient condition for (6) is that the reduced image curve $B=f(E)$ is smooth at $y$, that $f|_E:E\to B$ has connected fibres, and that its scheme fibre over $y$ is reduced. A parameter $t_B$ on $B$ lifts through the quotient $\mathcal O_{Y,y}\to\mathcal O_{B,y}$ to a function $t$ on $Y$. The scheme fibre on $E$ is then exactly $(e,f^*t)$, and it contains all of $C\cap E$.

The argument also covers a nonreduced scheme fibre when its space of global functions is $\mathbf C$, by the preceding observation. For example, this holds for a flat family of plane conics over a smooth curve, including a double-line fibre: the standard plane-conic sequence gives $h^0(\mathcal O_F)=1$.

## The node of a reducible conic fibre

Suppose $F=A+B$ is a reduced conic fibre whose two components meet at a node $p$ on the smooth surface $E$. The result does **not** show that the attachment avoids $p$.

In local coordinates $(e,a,b)$ on $X$ with $E=(e=0)$, the fibre has ideal

$$
\mathcal I_F=(e,ab).
\tag{9}
$$

If $C$ passes through $p$ and is transverse to $E$, then $e|_C$ is a uniformizer and $a|_C,b|_C$ vanish at $p$. Hence

$$
\mathcal O_C/(e|_C,a|_Cb|_C)=\mathbf C,
\tag{10}
$$

so $C\cap F$ has length one exactly as required. The local ideal calculation permits the three branches $A,B,C$ at one point; it is not a construction of a global Calabi–Yau contraction.

If such an ordinary curve is flopped, the restriction to $E$ is the blowup at the transverse attachment point. Blowing up a smooth point of a smooth fibre adds one simple reducible fibre. Blowing up the node of $A+B$ instead produces the total fibre

$$
\widetilde A+\widetilde B+2D,
\tag{11}
$$

where $D$ is the exceptional curve of the surface blowup. Thus transversality alone does not preserve the smooth conic-bundle category used in [one-prime-movable-face-production.md](one-prime-movable-face-production.md).

An attachment at a smooth point of $A+B$ is also outside that clean category. Blowing up a point of $A$ away from $B$ produces the three-component reduced fibre $\widetilde A+B+D$, with $\widetilde A^2=-2$. Thus excluding only the node is insufficient. Repeated attachments at different points of one original smooth fibre have the same issue: after the first blowup, the current fibre is already reducible. The requirement that attachments use distinct smooth fibres remains additional.

## Scope of the clean-incidence reduction

Where the centre parameter lifts and the scheme fibre has only constant global functions, higher intersection degree and tangency to $E$ are excluded. The remaining clean-incidence condition is that the unique transverse attachment lie on a currently smooth fibre. Attachments at a smooth component point or a node of an already singular fibre, and repeated attachments to the same original fibre, are not excluded. The distinct-fibre requirement therefore remains. The argument also does not prove that a parameter of the normalized centre lifts from $Y$ at a singular image point or across a nontrivial component cover.

Accordingly, this note removes the multiplicity and divisor-tangency hypotheses in the stated smooth-centre scope. It does not remove the singular-fibre condition, establish a uniform bound at singular image curves, or prove the full unrestricted negative-wall hypothesis.
