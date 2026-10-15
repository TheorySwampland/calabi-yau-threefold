# Primitive universal extension obstruction

Date: 2026-10-16. Status: new deductions, pending review. This note records deformation obstructions and a surface extension-uniqueness consequence. It does not establish a lower bound for $c/d$ without a nonvanishing or multiplicity hypothesis. The accepted [primitive elementary-transform note](primitive-elementary-transform-restriction.md) remains unchanged.

## Setup

Let $X$ be a smooth strict complex projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is very ample. Assume the established $H$-stability of $\Omega_X^1$. Set

\[
d=H^3,\qquad c=c_2(X)H,\qquad L=\mathcal O_X(-H),\qquad V_1=H^1(X,T_X(-H))=\operatorname{Ext}^1_X(\Omega_X^1,L).
\]

The discriminant convention is $\Delta(F)=2\operatorname{rk}(F)c_2(F)-(\operatorname{rk}(F)-1)c_1(F)^2$. Slopes on $X$ are computed against $H^2$.

The conclusions are

\[
\boxed{V_1\ne0\ \Longrightarrow\ c>\frac38d,}
\tag{1}
\]

and

\[
\boxed{\dim V_1\ge2\ \Longrightarrow\ c>\frac7{12}d.}
\tag{2}
\]

For a smooth hyperplane section $S$, write $K=K_S=H|_S$ and $E=\Omega_X^1|_S$. If $\operatorname{Pic}(S)=\mathbf ZK$, $E$ is stable, and $c<3d/8$, then

\[
\boxed{H^1(S,T_S(-K))=\mathbf C\xi,\qquad H^1(S,E(2K))=0,}
\tag{3}
\]

where $\xi$ is the conormal extension class. In particular, (3) applies in the accepted restriction regime $c<d/3$. If also $E|_C$ is stable for a smooth $C\in|K|$, then $H^i(S,E(kK))=0$ for $i=1,2$ and every $k\ge2$.

## Source

The characteristic-zero Bogomolov–Gieseker inequality used below is available in [Langer, Theorem 7, with zero Higgs field](https://link.springer.com/article/10.1007/s00222-014-0534-z). For a stable reflexive sheaf with vanishing discriminant intersection, [Bando–Siu, Corollary 3, printed p.40](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg) gives local freeness and a Hermitian projectively flat connection. If its dual has ample determinant, rescaling the projectively flat metric makes the dual Nakano positive. The vanishing theorem is [Demailly, (4.9), printed p.30](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/cime1994.pdf#page=30).

The determinant-gap and universal-extension arguments below are deductions made here, rather than numerical statements quoted from those sources.

## Rank-four obstruction

Choose a nonzero $\eta\in V_1$ and form the nonsplit extension

\[
0\longrightarrow L\longrightarrow U\longrightarrow\Omega_X^1\longrightarrow0.
\tag{4}
\]

It is a vector bundle with

\[
\operatorname{rk}U=4,\qquad c_1(U)=-H,\qquad c_2(U)=c_2(X),\qquad\mu(U)=-d/4.
\]

The bundle $U$ is stable. Indeed, a saturated subsheaf $F\subset U$ of rank at most three that destabilizes $U$ must have $c_1(F)=aH$ with $a\ge0$, by integrality. Let $A=F\cap L$ and let $B$ be the image of $F$ in $\Omega_X^1$. If $B$ has rank one or two, stability of $\Omega_X^1$ gives $c_1(B)\le-H$, while a nonzero $A$ has $c_1(A)\le-H$. This contradicts $c_1(F)\ge0$. If $B$ has rank three, then $F$ has rank three, $A=0$, and its determinant map to $\Omega_X^1$ forces $c_1(F)=0$. Since $F$ is reflexive and the determinant map has no divisorial zero, $F\to\Omega_X^1$ is an isomorphism: it is an isomorphism away from codimension two, and both sheaves are reflexive. This would split (4).

Consequently

\[
0\le\Delta(U)H=8c-3d.
\tag{5}
\]

Equality is impossible. If $8c=3d$, Bando–Siu makes $U$ projectively flat. Its dual has determinant $\mathcal O_X(H)$, so a rescaled metric on $U^*$ has positive scalar curvature

\[
i\Theta(U^*)=\frac14i\Theta(\mathcal O_X(H))\otimes\operatorname{Id}_{U^*}.
\]

Nakano vanishing and $K_X\simeq\mathcal O_X$ give $H^2(X,U^*)=0$. Dualizing (4) gives

\[
0\longrightarrow T_X\longrightarrow U^*\longrightarrow\mathcal O_X(H)\longrightarrow0.
\]

Kodaira vanishing gives $H^1(X,\mathcal O_X(H))=0$, so $H^2(X,T_X)$ injects into $H^2(X,U^*)$. This contradicts $h^2(X,T_X)=h^{1,1}(X)\ge1$ and proves (1).

## Two-dimensional extension space

Choose independent $\eta_1,\eta_2\in V_1$ and form

\[
0\longrightarrow K_0:=L^{\oplus2}\longrightarrow U\longrightarrow\Omega_X^1\longrightarrow0.
\tag{6}
\]

Here

\[
\operatorname{rk}U=5,\quad c_1(U)=-2H,\quad c_2(U)=c_2(X)+H^2,\quad \mu(U)=-2d/5,
\]

and $\Delta(U)H=10c-6d$. If $U$ is semistable, then $c\ge3d/5>7d/12$.

It is essential not to assert that $U$ is automatically stable: a subsheaf can map generically with full rank into $\Omega_X^1$ while missing it along a divisor. The remaining argument handles exactly that possibility.

### Destabilizer

Suppose $U$ is unstable, and take a saturated destabilizing subsheaf $F$. Write $A=F\cap K_0$, of rank $a$, and let $B\subset\Omega_X^1$ be its image, of rank $b$. If $b\le2$ and $b>0$, then

\[
c_1(A)\le-aH,\qquad c_1(B)\le-H,
\]

so

\[
\mu(F)\le-\frac{a+1}{a+b}d\le-d/2<-2d/5.
\]

The case $b=0$ also cannot destabilize, since $F\subset L^{\oplus2}$. Hence $b=3$.

If $\operatorname{rk}F=4$, the determinant inequalities and destabilizing slope force $c_1(F)=-H$. Its torsion-free rank-one quotient $Q=U/F$ then has determinant $L$. The induced map $K_0\to Q$ is generically surjective, so $Q(H)\subset Q(H)^{**}=\mathcal O_X$ has a nonzero global section. Therefore $Q=L$. But

\[
\operatorname{Hom}(U,L)=0:
\]

applying $\operatorname{Hom}(-,L)$ to (6) identifies its possible nonzero elements with the kernel of $\mathbf C^2\to V_1$ sending the two basis vectors to $\eta_1,\eta_2$, and this kernel is zero. Thus rank four is impossible.

If $\operatorname{rk}F=3$, its determinant is either $0$ or $-H$. Determinant zero again makes the reflexive sheaf $F$ isomorphic to $\Omega_X^1$ and splits (6), contrary to independence. The sole remaining case is therefore

\[
\operatorname{rk}F=3,\quad c_1(F)=-H,\quad F\hookrightarrow\Omega_X^1,
\qquad Q:=U/F\text{ of rank }2,\quad c_1(Q)=-H.
\tag{7}
\]

The sheaf $F$ is reflexive because it is saturated in the vector bundle $U$. It is stable: a proper subsheaf of rank $b\le2$ maps into $\Omega_X^1$, so its slope is at most $-d/b\le-d/2<-d/3=\mu(F)$.

### Rank-two quotient

The map $K_0\to Q$ is injective, and its composite with $Q\to Q^{**}$ has determinant a nonzero section of $\mathcal O_X(H)$. Let $D\in|H|$ be its divisor. The hypothesis $\operatorname{Pic}(X)=\mathbf ZH$ makes $D$ integral: an effective decomposition would decompose the positive integer one into positive integers.

There is an exact sequence

\[
0\longrightarrow L^{\oplus2}\longrightarrow Q^{**}\longrightarrow i_*M\longrightarrow0,
\tag{8}
\]

where $i:D\hookrightarrow X$ and $M$ is a rank-one torsion-free sheaf on the integral Cartier divisor $D$. This follows from the determinant description in codimension two and reflexivity: the determinant annihilates the cokernel, and the depth lemma excludes embedded components of higher codimension.

The original extension (6) is the pullback of (8) along the induced map $\Omega_X^1\to i_*M$. Cartier-divisor adjunction gives

\[
\operatorname{Ext}^1_X(i_*M,L)
=\operatorname{Hom}_D(M,\mathcal O_D),
\tag{9}
\]

because $L|_D\otimes\mathcal O_D(D)=\mathcal O_D$. The two independent components of (6) consequently imply

\[
h^0(D,M^*)\ge2.
\tag{10}
\]

This forces $H^0(D,M)=0$. Otherwise a nonzero section of $M$ composed with a nonzero map $M\to\mathcal O_D$ is a nonzero constant on the integral projective variety $D$. It splits $M\simeq\mathcal O_D$, contradicting (10).

Equation (8) now gives $H^0(X,Q^{**})=0$. A saturated rank-one subsheaf of the reflexive rank-two sheaf $Q^{**}$ is a line bundle $\mathcal O_X(aH)$. If it destabilizes $Q^{**}$, then $a\ge0$, which would give a nonzero section of $Q^{**}$. Thus $Q^{**}$ is stable, and so is $Q$, since $Q$ and $Q^{**}$ have the same rank and first Chern class.

Bogomolov–Gieseker for $F$ and $Q$ gives

\[
c_2(F)H\ge d/3,\qquad c_2(Q)H\ge d/4.
\tag{11}
\]

On the other hand, (6) and (7) give

\[
c+d=c_2(U)H=c_2(F)H+c_2(Q)H+d.
\]

Therefore $c\ge7d/12$.

### Equality

If $c=7d/12$, both inequalities in (11) are equalities. The stable reflexive sheaf $F$ is then locally free and projectively flat. Also $Q^{**}$ is locally free and projectively flat: the difference $c_2(Q)-c_2(Q^{**})$ is an effective codimension-two cycle, and its intersection with $H$ must vanish by the two Bogomolov inequalities. Thus $Q^{**}/Q$ is supported at finitely many points.

In fact $Q=Q^{**}$. The sequence $0\to F\to U\to Q\to0$, with $F$ and $U$ locally free, gives depth at least two for $Q$ at a closed point. A nonzero finite-length quotient $Q^{**}/Q$ would instead force depth one there.

Both $F^*$ and $Q^*$ now have ample determinant $\mathcal O_X(H)$ and are Hermitian projectively flat. Nakano vanishing gives $H^2(X,F^*)=H^2(X,Q^*)=0$. Dualizing $0\to F\to U\to Q\to0$ therefore gives $H^2(X,U^*)=0$. But the dual of (6) is

\[
0\longrightarrow T_X\longrightarrow U^*\longrightarrow\mathcal O_X(H)^{\oplus2}\longrightarrow0,
\]

which injects the nonzero group $H^2(X,T_X)$ into $H^2(X,U^*)$. This contradiction establishes the strict inequality in (2).

## Surface extension

Let $S$ satisfy the surface hypotheses in the setup. The conormal sequence is

\[
0\longrightarrow\mathcal O_S(-K)\longrightarrow E\longrightarrow\Omega_S^1\longrightarrow0.
\tag{12}
\]

It is nonsplit, since $E$ is stable of slope zero. A nonzero class in $\operatorname{Ext}^1_S(E,\mathcal O_S(-K))$ would give a nonsplit rank-four bundle $U_S$ with $c_1(U_S)=-K$ and $c_2(U_S)=c$. The same determinant-gap proof used for (4) makes $U_S$ stable, so $8c-3d\ge0$.

Thus

\[
c<3d/8\quad\Longrightarrow\quad\operatorname{Ext}^1_S(E,\mathcal O_S(-K))=0.
\tag{13}
\]

Applying $\operatorname{Hom}_S(-,\mathcal O_S(-K))$ to (12) now shows that its nonzero class $\xi$ spans $H^1(S,T_S(-K))$. Serre duality in (13) gives $H^1(S,E(2K))=0$. This proves (3).

If $C\in|K|$ is smooth and $E|_C$ is stable, then for every $k\ge2$,

\[
H^1(C,E(kK)|_C)^*
=H^0(C,E^*|_C\otimes\mathcal O_C((2-k)K))=0.
\]

Here $K_C=2K|_C$, and the vanishing follows from degree-zero stability at $k=2$ and negative slope for $k>2$. The restriction sequence propagates $H^1(S,E(2K))=0$ to all $k\ge2$. Serre duality and stability also give $H^2(S,E(kK))=0$ for $k\ge1$. Consequently, writing $r=\chi(\mathcal O_S)=(2d+c)/12$,

\[
h^0(S,E(kK))=\chi(S,E(kK))=\frac32k(k-1)d+3r-c\qquad(k\ge2).
\tag{14}
\]

## Scope

The new geometric conclusion in the small-discriminant regime is uniqueness of the conormal extension class, together with acyclicity of its positive twists. The global conclusions (1) and (2) are stronger numerical requirements when twisted deformation classes exist. None of these conclusions proves that such a class must exist; in particular, they do not give an unconditional positive lower bound for $c/d$.

Uniqueness of the class is not by itself a nonexistence theorem. Under property $(N_2)$, [Wahl, Theorem A](https://arxiv.org/pdf/math/0104172), can identify the actual Calabi–Yau threefold as a universal projective extension; that syzygy hypothesis is not asserted here. [Bangere–Mukherjee, Theorem 1.6(2)–(3)](https://arxiv.org/pdf/2409.03960), provides genuine Calabi–Yau examples with precisely one-step extendable canonical surface sections in sufficiently high embeddings. Those canonical classes are divisible, so they do not settle the primitive-$K$ problem; they show why extension uniqueness alone cannot be used as a contradiction.
