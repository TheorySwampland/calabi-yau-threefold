# Konno's mixed quartic interface

Date: 2026-10-27. Status: conditional kernel mechanism, pending separate mathematical review. The proof below records Konno's mixed-product interface and the exact cubic restriction cokernel.

Current status: the [exact fixed-divisor quotient theorem](canonical-quartic-fixed-quotient.md) proves $Q_4(R)\simeq\mathcal Q(Z)$ and $\operatorname{coker}\tau=0$ for the actual source, without a Cartier base condition or vanishing of $H^0(Z,-K)$. The [torsion-free moving-base argument](torsion-free-moving-base-multiplication.md) separately removes the Cartier condition from this mixed-product mechanism. The conditional proof and the cubic restriction calculation below remain valid.

## Result

Let $\Sigma$ be the actual smooth canonical resolution in the large-volume minimum-selector branch, and write

$$
K=K_\Sigma,\qquad |K|=|M|+Z,\qquad
C\in|M|\text{ general and integral},\qquad D=C+Z\in|K|.
\tag{1}
$$

Thus $q(\Sigma)=0$, $K$ and $M$ are nef and big, and $|2K|$ is free. Assume $Z\ne0$. The curve $C$ is a Cartier divisor on a smooth surface and hence is Gorenstein, even if it is singular. Put

$$
\begin{aligned}
V_j&=H^0(D,jK),&
W_j&=\operatorname{im}\bigl(V_j\longrightarrow H^0(C,jK)\bigr),\\
P&=H^0(C,M),&
U&=H^0(C,\omega_C)=H^0(C,2K-Z),\\
K_4&=H^0(C,4K-Z),&
\mathcal E_C&=K_4/(P W_3+U W_2).
\end{aligned}
\tag{2}
$$

Here $W_j$ denotes restriction to the **moving curve**; the [global gluing note](fixed-cycle-quartic-gluing-obstruction.md) uses that letter for a different restriction. All products in (2) are products of sections on $C$.

The additional hypothesis is:

> The complete linear system $|\mathcal O_C(M)|$ has an effective Cartier fixed divisor $\zeta$ such that $N=M|_C-\zeta$ is free and multiplication by its defining section identifies $H^0(C,N)$ with $P$.

Equivalently, the image of the evaluation map $P\otimes\mathcal O_C\to\mathcal O_C(M)$ is an invertible subsheaf. The hypothesis is about the actual base ideal, including its multiplicity at a singular point.

There is always an exact sequence

$$
\boxed{
0\longrightarrow W_3\longrightarrow H^0(C,3K)
\xrightarrow{\partial_3}H^0(Z,-K)^*\longrightarrow0.
}
\tag{3}
$$

Under the Cartier base hypothesis, multiplication induces canonical surjections

$$
\boxed{
P\otimes H^0(Z,-K)^*
\twoheadrightarrow\mathcal E_C
\twoheadrightarrow\operatorname{coker}\tau,
}
\tag{4}
$$

where $\operatorname{coker}\tau$ is the actual additional term in the exact global quartic gluing sequence. If $r=h^0(X,H)$ for the source threefold, then

$$
p_g(\Sigma)=r-1,\qquad \dim P=p_g(\Sigma)-1=r-2.
\tag{5}
$$

Consequently

$$
\boxed{
\dim\mathcal Q(Z)\le q_4
\le\dim\mathcal Q(Z)+(r-2)h^0(Z,-K),
}
\tag{6}
$$

where

$$
\mathcal Q(Z)=
\frac{H^0(Z,4K)}{\operatorname{im}\bigl(\operatorname{Sym}^2H^0(Z,2K)\to H^0(Z,4K)\bigr)}.
\tag{7}
$$

In particular, the Cartier base hypothesis and $H^0(Z,-K)=0$ give the canonical identification

$$
\boxed{Q_4(R)\simeq\mathcal Q(Z).}
\tag{8}
$$

If $Z$ has no degree-one Francia cycle, the [intrinsic fixed-scheme theorem](fixed-cycle-francia-multiplication.md) makes the right side zero. Under these two additional hypotheses, the [known degree-four generation theorem](free-double-quartic-generation.md) then implies that the actual source section ring is generated in degrees at most three.

## Source and scope

The source is Kazuhiro Konno, [*Relations in the Canonical Algebras on Surfaces*, Rend. Sem. Mat. Univ. Padova **120** (2008), 227–262](https://www.numdam.org/item/RSMUP_2008__120__227_0.pdf). The relevant interface is equations (5.6)–(5.8) and Lemmas 5.5–5.6 on [printed pp. 257–258](https://www.numdam.org/item/RSMUP_2008__120__227_0.pdf#page=31); Lemma 5.3 on printed p. 256 supplies the cubic restriction input under his additional decomposition assumptions. The page images were checked against the formulas.

Konno separates intrinsic multiplication on $Z$ from a mixed multiplication map on $C$. His proof of the latter uses the Cartier fixed divisor of the complete restricted moving system, a free residual pencil, and evaluation of canonical sections on that divisor. His chain-connected, numerically orthogonal decomposition is also used to kill the negative-canonical sections on $Z$. Below, those uses are kept separate and the residual obstruction is measured when the negative-canonical space is nonzero. No assertion that the decomposition hypotheses hold in the present branch is made.

## The exact cubic restriction cokernel

The actual divisor sequence is

$$
0\longrightarrow\mathcal O_Z(3K-C)
\longrightarrow\mathcal O_D(3K)
\longrightarrow\mathcal O_C(3K)\longrightarrow0.
\tag{9}
$$

Since $C\sim K-Z$, adjunction identifies its first term with

$$
\mathcal O_Z(3K-C)=\omega_Z\otimes\mathcal O_Z(K).
\tag{10}
$$

Nef-big vanishing on $\Sigma$ gives $H^1(D,3K)=0$: use the restriction sequence from $2K$ to $3K$, together with $H^1(\Sigma,3K)=H^2(\Sigma,2K)=0$. Therefore the connecting map in (9) is onto. Serre duality on the possibly nonreduced Cartier divisor $Z$ gives

$$
H^1(Z,\omega_Z\otimes\mathcal O_Z(K))
\simeq H^0(Z,-K)^*.
\tag{11}
$$

Equations (9)–(11) prove (3), including the equality

$$
\operatorname{codim}_{H^0(C,3K)}W_3=h^0(Z,-K).
\tag{12}
$$

This computation retains every nilpotent layer of $Z$.

## Why the Cartier fixed divisor cannot move

Assume the Cartier base hypothesis and let $s_\zeta$ be the defining section of $\zeta$. Since $N$ is free, choose $t\in H^0(C,N)$ that is a unit at every point of the finite support of $\zeta$. Such a section exists by avoiding finitely many proper linear subspaces.

For any $a\in H^0(C,\mathcal O_C(\zeta))$, the product $at$ is a section of $M|_C$. Every such section vanishes on the full Cartier scheme $\zeta$. Since $t$ is a unit there, $a$ also vanishes on $\zeta$, with all its multiplicity. Thus $a/s_\zeta$ is regular at $\zeta$, and it is regular away from $\zeta$ because $s_\zeta$ is a unit there. It is a global regular function on the integral projective curve $C$. Hence

$$
\boxed{H^0(C,\mathcal O_C(\zeta))=\mathbf C s_\zeta.}
\tag{13}
$$

This proves the nonmoving assertion directly from the **complete** base scheme. It does not replace a noninvertible base ideal by a divisor on the normalization.

The inclusion $\mathcal O_C\hookrightarrow\mathcal O_C(\zeta)$ is an isomorphism on global sections by (13). Duality now shows that

$$
H^1(C,\omega_C(-\zeta))\longrightarrow H^1(C,\omega_C)
\tag{14}
$$

is an isomorphism. The cohomology sequence of the Cartier restriction consequently gives

$$
\boxed{U\twoheadrightarrow H^0(\zeta,\omega_C|_\zeta).}
\tag{15}
$$

No smoothness assumption on $C$ or reducedness assumption on $\zeta$ enters this argument.

## The mixed map with the complete cubic space

First, $CZ=MZ>0$. Indeed, if $MZ=0$, the Hodge index theorem for the nef and big divisor $M$ gives $Z^2<0$ for the nonzero effective divisor $Z$. Then $KZ=(M+Z)Z<0$, contradicting the nefness of $K$.

There is a free pencil in $H^0(C,N)$; here $h^0(C,N)=\dim P=r-2\ge2$. Its evaluation sequence, tensored by $\mathcal O_C(3K)$, shows that the multiplication

$$
H^0(C,N)\otimes H^0(C,3K)
\longrightarrow H^0(C,4K-Z-\zeta)
\tag{16}
$$

is onto, because

$$
\begin{aligned}
H^1(C,3K-N)
&=H^1(C,\omega_C(2Z+\zeta))\\
&\simeq H^0(C,\mathcal O_C(-2Z-\zeta))^*=0.
\end{aligned}
\tag{17}
$$

The last line uses $CZ>0$. Multiplication by $s_\zeta$ therefore identifies $P\,H^0(C,3K)$ with the kernel of restriction of $K_4$ to $\zeta$.

The subspace $W_2$ is free on $C$: it contains the restrictions of the globally generated surface system $|2K|$. Choose $w\in W_2$ that is a unit on the support of $\zeta$. Multiplication by $w|_\zeta$, together with (15), makes

$$
U W_2\longrightarrow H^0(\zeta,\mathcal O_C(4K-Z)|_\zeta)
\tag{18}
$$

surjective. Equations (16)–(18) prove

$$
\boxed{K_4=P\,H^0(C,3K)+U W_2.}
\tag{19}
$$

For $\zeta=0$ the second step is vacuous and (17) still applies because $Z\ne0$.

## Returning to the actual product spaces

Divide (19) by $P W_3+U W_2$. Multiplication factors through the quotient of the cubic space in (3), yielding

$$
P\otimes\bigl(H^0(C,3K)/W_3\bigr)
\twoheadrightarrow\mathcal E_C.
\tag{20}
$$

Explicitly, for $p\in P$ and $\eta\in H^0(Z,-K)^*$, choose a lift $b\in H^0(C,3K)$ with $\partial_3 b=\eta$ and take the class of $pb$. A different lift changes the product by an element of $P W_3$, so this map is well defined. This is the first arrow in (4).

Regularity of $\Sigma$ gives

$$
V_1=P,\qquad \dim P=h^0(\Sigma,M)-1=p_g(\Sigma)-1.
\tag{21}
$$

For the first equality, every canonical section vanishes on the full fixed scheme $Z$, and $H^1(\Sigma,\mathcal O_\Sigma)=0$ identifies sections on $D$ with the quotient of surface canonical sections by its defining section. The dimension equality also follows directly from $0\to\mathcal O_\Sigma\to\mathcal O_\Sigma(M)\to\mathcal O_C(M)\to0$.

Restriction $V_j\to H^0(Z,jK)$ is onto for $j=2,3,4$, as proved in the [actual gluing reduction](fixed-cycle-quartic-gluing-obstruction.md#the-required-restriction-is-surjective). Its degree-four kernel is $K_4$. The actual products $V_1V_3$ contribute $P W_3$ to this kernel, and products of $V_2$ with the kernel $U$ of its restriction to $Z$ contribute $U W_2$. Thus

$$
\mathcal E_C\twoheadrightarrow
\ker\bigl(Q_4(R)\longrightarrow\mathcal Q(Z)\bigr)
=\operatorname{coker}\tau.
\tag{22}
$$

Lifted quadratic relations on $Z$ may shrink this quotient further. They are the transgression already present in the exact gluing sequence; they cannot enlarge the upper bound from (20). This proves (4)–(8).

## Hypothesis of the original mechanism

The complete base scheme of a line bundle on an integral singular Gorenstein curve need not be Cartier. Gorenstein duality on $C$ does not by itself make its base ideal invertible. The [torsion-free moving-base argument](torsion-free-moving-base-multiplication.md) handles the actual base ideal without imposing invertibility.

The aggregate inequality $p_a(B)\le KB$ for all $0<B\le Z$ does not supply $H^0(Z,-K)=0$. For example, consider the surface-cycle numerical model $Z=2R$ with $R\simeq\mathbf P^1$, $R^2=-3$ and $KR=1$. Its two nonzero subcycles satisfy that inequality and neither is a degree-one Francia cycle. Yet the divisor sequence contains

$$
\mathcal O_R(-K-R)\simeq\mathcal O_{\mathbf P^1}(2)
\hookrightarrow\mathcal O_{2R}(-K),
\tag{23}
$$

so $h^0(2R,-K)=3$. This is an illustration on a surface cycle, not an asserted realization as the fixed divisor of an actual Calabi–Yau section. It shows why the available aggregate inequality alone cannot force negative-canonical vanishing.

These conditions describe the original proof route. The [exact quotient theorem](canonical-quartic-fixed-quotient.md) now kills the gluing quotient without either condition. In particular, intrinsic normal generation gives actual cubic generation even when the exact cubic restriction cokernel in (3) is nonzero.
