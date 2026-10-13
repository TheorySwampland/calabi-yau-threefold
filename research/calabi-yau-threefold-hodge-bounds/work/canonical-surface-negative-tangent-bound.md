# Canonical surface negative tangent bound

Date: 2026-10-14. Status: proved geometric implication, pending independent review. This note gives a new Chern-number restriction on the remaining negative tangent weights and a multiplication consequence for the low-twist obstruction groups. It does not prove their vanishing on the threefold.

## Result

Let $X$ be a smooth complex projective threefold with

\[
K_X\simeq\mathcal O_X,\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\qquad \operatorname{Pic}(X)=\mathbf ZH,
\]

where $H$ is very ample. Put $d=H^3$ and $c=c_2(X)H$. For a very general smooth $S\in|H|$, write $K=K_S=H|_S$. Then

\[
\operatorname{Pic}(S)=\mathbf ZK,
\qquad q(S)=0,
\qquad K^2=d,
\qquad c_2(S)=d+c.
\tag{1}
\]

For $m=2,3,4$,

\[
\boxed{H^1(S,T_S(-mK))\ne0\quad\Longrightarrow\quad c\ge(m-1)d.}
\tag{2}
\]

Consequently the threefold itself satisfies

\[
\boxed{H^1(X,T_X(-mH))\ne0\quad\Longrightarrow\quad c\ge(m-1)d
\quad(m=2,3,4).}
\tag{3}
\]

In particular, $c<d$ rules out weight $-2$. This implication does not assume the vanishing of $H^1(X,\Omega_X^1(4H))$ or the existence of a Fano extension.

There is also a statement about the actual obstruction groups. If $c<(m-1)d$, multiplication by a section $s$ defining such a very general $S$ is surjective:

\[
H^1(X,\Omega_X^1(mH))
\xrightarrow{\ \cdot s\ }
H^1(X,\Omega_X^1((m+1)H))
\longrightarrow0.
\tag{4}
\]

Thus, writing $b_j=h^1(X,\Omega_X^1(jH))$, the branch $c<d$ has

\[
b_2\ge b_3\ge b_4,
\qquad H^1(X,T_X(-2H))=0.
\tag{5}
\]

Surjectivity in (4) does not show that $b_2,b_3$, or $b_4$ is zero.

## Picard group of the surface

The exact sequence for $S$ and Kodaira vanishing give $q(S)=0$. Adjunction and restriction of sections give

\[
h^{2,0}(S)=h^0(X,H)-1>0,
\qquad h^{2,0}(X)=0.
\]

Hence the evanescent $(2,0)$ cohomology of a smooth hyperplane section is nonzero. Moishezon's Noether–Lefschetz theorem therefore says that $\operatorname{Pic}(X)\to\operatorname{Pic}(S)$ is surjective for very general $S$; it is already injective by Lefschetz. The precise theorem for an arbitrary smooth threefold and a very ample line bundle is stated in [Lopez–Maclean, *Explicit Noether–Lefschetz for arbitrary threefolds*, printed p. 2](https://arxiv.org/pdf/math/0507362#page=2). This establishes the Picard assertion in (1); it is not an additional Noether–Lefschetz hypothesis. The Chern assertions follow from the tangent-normal sequence.

## Extension and instability

Fix $m\in\{2,3,4\}$ and a nonzero class in $H^1(S,T_S(-mK))$. Regard it as the nonsplit extension

\[
0\longrightarrow\mathcal O_S(-mK)
\longrightarrow E
\longrightarrow\Omega_S^1
\longrightarrow0.
\tag{6}
\]

Its Chern classes are

\[
c_1(E)=(1-m)K,
\qquad c_2(E)=c+(1-m)d,
\qquad
\Delta(E)=6c-2(m-1)(m+2)d.
\tag{7}
\]

If $E$ is slope semistable with respect to $K$, the Bogomolov–Gieseker inequality immediately yields

\[
c\ge\frac{(m-1)(m+2)}3d\ge(m-1)d.
\]

Suppose instead that $E$ is unstable, and let $F$ be the first term of its Harder–Narasimhan filtration. Since $F$ is saturated in the vector bundle $E$, it is locally free on the smooth surface. We show that $F$ has rank two.

A rank-one $F=\mathcal O_S(aK)$ would have

\[
a>\frac{1-m}{3},
\]

so $a\ge0$ for the three values of $m$. But

\[
H^0(S,E(-aK))=0:
\]

the left term of (6), after twisting by $-aK$, has no sections, and $H^0(S,\Omega_S^1(-aK))=0$ by $q(S)=0$ when $a=0$ and negative Kodaira–Akizuki–Nakano vanishing when $a>0$. This excludes a rank-one first term. Therefore $F$ has rank two and is semistable.

The composition $F\to\Omega_S^1$ is generically injective. Otherwise its kernel is a rank-one subsheaf of $\mathcal O_S(-mK)$, while its image has determinant $aK$ with $a\le0$. Indeed a rank-one subsheaf of $\Omega_S^1$ with positive determinant coefficient would be big, contrary to Bogomolov–Sommese vanishing. Consequently $c_1(F)K\le-md$, whereas destabilization requires

\[
\frac{c_1(F)K}{2}>\frac{1-m}{3}d.
\]

These inequalities are incompatible.

Write $\det F=\mathcal O_S(bK)$. The determinant of $F\to\Omega_S^1$ gives $b\le1$. Equality would make this map an isomorphism of vector bundles, splitting (6), so $b\le0$. The slope inequality now gives

\[
\begin{array}{c|c}
m&\text{possible }b\\\hline
2&0\\
3&-1,0\\
4&-1,0.
\end{array}
\tag{8}
\]

The rank-one torsion-free quotient $E/F$ has nonnegative second Chern class. Applying Bogomolov–Gieseker to the semistable rank-two bundle $F$ therefore gives

\[
\begin{aligned}
c+(1-m)d
&=c_2(E)\\
&\ge c_2(F)+b(1-m-b)d\\
&\ge\left(b(1-m)-\frac34b^2\right)d.
\end{aligned}
\]

Equivalently,

\[
\frac cd\ge(m-1)(1-b)-\frac34b^2.
\tag{9}
\]

For $b=0$ this is $c\ge(m-1)d$. The alternative $b=-1$ is stronger: it gives $c\ge13d/4$ for $m=3$, and $c\ge21d/4$ for $m=4$. This proves (2).

The method of interpreting a twisted tangent class as (6), then using destabilization and the absence of big line subbundles of the cotangent bundle, is developed in [Naie–Reider, *Twisted Kodaira–Spencer classes and the geometry of surfaces of general type*, §2 and the proof of Proposition 4.3](https://arxiv.org/pdf/1109.1189#page=19). Their published main vanishing criterion assumes $c_2(S)/K_S^2<5/6$ and cannot itself be applied here, where that ratio is $1+c/d$. The rank-one Picard argument above supplies the different inequalities needed in this setting.

## Restriction to the threefold

For $m\ge2$, the twisted tangent-normal sequence of $S\subset X$ is

\[
0\longrightarrow T_S(-mK)
\longrightarrow T_X|_S(-mK)
\longrightarrow\mathcal O_S((1-m)K)
\longrightarrow0.
\tag{10}
\]

Both $H^0$ and $H^1$ of the last term vanish, the latter by Serre duality and Kodaira vanishing. Thus (2) implies

\[
c<(m-1)d\quad\Longrightarrow\quad
H^1(S,T_X|_S(-mK))=0.
\tag{11}
\]

The restriction sequence for $T_X(-mH)$ then gives a surjection

\[
H^1(X,T_X(-(m+1)H))
\longrightarrow H^1(X,T_X(-mH)).
\tag{12}
\]

If $h^0(X,H)\ge7$, the established [jet-bundle cutoff, equation (9)](jet-bundle-obstruction-cutoff.md) gives $H^1(X,T_X(-5H))=0$. For any fixed $m\in\{2,3,4\}$ with $c<(m-1)d$, condition (11) holds at every integer from $m$ through $4$. Descending through (12) proves $H^1(X,T_X(-mH))=0$.

The low-dimensional embeddings cause no exception to (3). As recalled in the same cutoff note, the cases $h^0(X,H)\le6$ are the complete intersections $X_5\subset\mathbf P^4$, $X_{2,4}\subset\mathbf P^5$, and $X_{3,3}\subset\mathbf P^5$. Their ratios $c/d$ are respectively $10,7,6$, so all three inequalities in (3) already hold. In particular, the proof does not incorrectly apply the twist-five tangent vanishing to a quintic.

Finally, Serre duality on the surface identifies

\[
H^1\bigl(S,\Omega_X^1|_S((m+1)K)\bigr)^*
\simeq H^1(S,T_X|_S(-mK)).
\]

Under $c<(m-1)d$, this vanishes by (11). The restriction sequence for $\Omega_X^1((m+1)H)$ proves (4).

## Scope

The new restriction $c<d\Rightarrow H^1(X,T_X(-2H))=0$ removes the second negative tangent weight in a Chern-number branch, without integrating a first-order deformation. The surface statement and the obstruction multiplication maps are independent of the Fano-extension route. The argument requires $\operatorname{Pic}(X)=\mathbf ZH$, as holds for a simply connected strict Calabi–Yau threefold with Picard rank one and primitive $H$; Picard rank one alone is not substituted for this integral assertion.

Neither (2) nor (4) eliminates $H^1(X,\Omega_X^1(2H))$ in general. The argument therefore gives an actual new implication, but leaves the general low-twist obstruction and degree/Hodge bound open.
