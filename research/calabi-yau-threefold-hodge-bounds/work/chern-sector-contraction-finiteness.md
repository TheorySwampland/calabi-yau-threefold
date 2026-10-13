# Contraction finiteness on a Chern-positive sector

Date: 2026-10-13. Status: a new deduction, pending independent review. No global strict positivity of the second Chern class is assumed.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, let $H$ be an ample integral divisor, and let $\varepsilon>0$. Set $c(D)=c_2(X)D$.

**Exceptional-divisor sector.** Only finitely many primitive type-III contractions have exceptional divisor $E$ satisfying

$$
\boxed{c(E)\ge\varepsilon H^2E.}
\tag{1}
$$

**Supporting-nef sector.** Only finitely many primitive divisorial contractions $\varphi:X\to Y$ satisfy

$$
\boxed{\varphi^*\operatorname{Nef}(Y)
\subseteq\{D:c(D)\ge\varepsilon H^2D\}.}
\tag{2}
$$

Condition (1) concerns the exceptional class, which is not nef. Condition (2) concerns the whole supporting nef face and is the primitive divisorial case of [Uehara, Conjecture 2.6(i)](https://arxiv.org/pdf/math/0312498#page=12). The two conditions are different; the transfer from (2) to (1) is proved below. No assertion about arbitrary nonprimitive contractions, small contractions, or rational polyhedrality of the target nef cone is made.

For every sequence of distinct type-III exceptional divisors, put $m_i=H^2E_i$. Then

$$
\boxed{\frac{c(E_i)}{m_i}\longrightarrow0.}
\tag{3}
$$

Every normalized accumulation point $E_i/m_i\to\alpha$ satisfies

$$
\boxed{\alpha\text{ nef},\quad H^2\alpha=1,\quad
\alpha^2=0,\quad c(\alpha)=0,\quad
\operatorname{rank}q_\alpha\le2.}
\tag{4}
$$

Thus accumulation is confined to the square-zero part of the actual Chern-null nef face. Numerical-dimension-two accumulation does not reappear when global strict Chern positivity is removed.

## The positive Hodge sign

[type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md) proves, without Chern positivity, finiteness of all primitive type-III contractions with

$$
HE^2>0.
\tag{5}
$$

This includes nonnormal exceptional divisors. Its proof uses the two positive curve factors of $q_E$, discreteness of the second factor, and pairwise effectivity of distinct exceptional primes. It supplies the finite positive-sign subset in the sector theorem.

## The nonpositive sign on a sector

For a normal exceptional conic surface, write

$$
m=H^2E>0,\qquad s=HE^2\le0,\qquad d=Hf>0,
$$

where $f$ is the general whole conic fibre. The restriction formula already proved in [fixed-model-conic-sign-finiteness.md](fixed-model-conic-sign-finiteness.md) gives

$$
c(E)=12(1-g)+\frac{8m}{d^2}+\frac{8s}{d}
\le12+\frac{8m}{d^2}.
\tag{6}
$$

Combining (1) and (6) gives

$$
\left(\varepsilon-\frac8{d^2}\right)m\le12.
$$

Therefore at least one of the following bounds holds:

$$
\boxed{m\le\frac{24}{\varepsilon}
\quad\text{or}\quad d^2<\frac{16}{\varepsilon}.}
\tag{7}
$$

Bounded exceptional degree gives finitely many divisors. Bounded normal ruling degree also gives finitely many: the general ruling has normal bundle $\mathcal O\oplus\mathcal O(-2)$, so its Hilbert component is a curve and uniquely sweeps its exceptional surface. The complete bounded-degree argument is in the cited sign note. Thus (7) proves finiteness in this normal nonpositive-sign subset.

For nonnormal exceptional divisors, Uehara's fixed-model bound gives $c(E)\le6h^{2,1}(X)-2$. Condition (1) directly bounds $m$, proving finiteness of this subset too. Together with (5), this proves the exceptional-divisor sector theorem.

This pinpoints the earlier proof's dependence on global strict positivity. It was used to produce a uniform lower estimate $c(E)\ge\varepsilon m-O(1)$ from the nef correction. On the prescribed sector, the stronger lower estimate (1) is already available; global positivity is unnecessary.

## Transfer from a supporting nef face

Write $h=H^3$ and $c_H=c(H)$. For all but finitely many primitive type-III contractions, [Uehara, Lemma 1.6](https://arxiv.org/pdf/math/0312498#page=8) gives

$$
\overline{\operatorname{NE}}(X)
=\overline{\operatorname{NE}}(X)_{E\ge0}
+\mathbf R_{\ge0}f.
\tag{8}
$$

Put $d=Hf\ge1$ and $t=2/d\le2$. Since $Ef=-2$, the class

$$
D=E+tH
$$

has $Df=0$. It is nonnegative on the first summand in (8), hence nef, and it belongs to the face $\varphi^*\operatorname{Nef}(Y)$. Under (2),

$$
c(E)+tc_H\ge\varepsilon(m+th).
$$

Consequently

$$
c(E)\ge\varepsilon m-B,
\qquad B=2\max\{c_H-\varepsilon h,0\}.
\tag{9}
$$

If $m\ge2B/\varepsilon$, this implies $c(E)\ge(\varepsilon/2)m$, placing $E$ in the already finite exceptional-divisor sector. The remaining $m$ are bounded, and therefore give finitely many exceptional divisors. Adding the finite exceptional set omitted in (8) proves (2) for primitive type III. Type-II contractions are finite on fixed $X$ independently of any sector condition, completing the stated primitive divisorial result.

## The null accumulation locus

Replace $H$ by an integral multiple if a very ample representative is needed. The uniform correction $E+4H$ is nef for every type-III exceptional divisor, and the normalized nef slice $H^2D=1$ is compact. Since bounded $m$ contains finitely many exceptional divisors, any sequence of distinct such divisors has $m_i\to\infty$ and normalized accumulation points which are nef and satisfy $H^2\alpha=1$.

By Miyaoka nonnegativity on the nef cone,

$$
c(E_i)\ge-4c_H.
$$

Thus $\liminf c(E_i)/m_i\ge0$. The exceptional-divisor sector theorem, applied to every positive $\varepsilon$, gives $\limsup c(E_i)/m_i\le0$, proving (3). It follows that every normalized limit satisfies $c(\alpha)=0$.

For the fixed $H$, (5) removes only finitely many terms. Therefore $HE_i^2\le0$ eventually, and

$$
H\alpha^2=\lim_i\frac{HE_i^2}{m_i^2}\le0.
$$

Nefness gives the opposite inequality, so $H\alpha^2=0$. Since $H$ is ample and $\alpha$ is nef, this means $\alpha^2=0$ numerically. Finally, every type-III form $q_{E_i}$ has rank two, including in the nonnormal case; closedness of the rank-at-most-two locus gives $\operatorname{rank}q_\alpha\le2$. This proves (4).

If the locus in (4) is empty, all type-III contractions are finite even when some other nonzero nef classes are Chern-null. This is stronger than requiring global strict Chern positivity, but it is still a fixed-model statement. No rationality or semiampleness of an arbitrary limit in (4) follows merely from the sector argument.
