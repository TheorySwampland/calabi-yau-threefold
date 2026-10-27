# Contraction finiteness on a Chern-positive sector

Date: 2026-10-13. Scope updated: 2026-10-27. Status: a deduction for all primitive type-III divisors, pending independent review. The complete numerical bridge supplies the cube-growth input for the positive-sign family. The nonpositive-sign argument uses relative vanishing over the actual centre. No global strict positivity of the second Chern class is assumed.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, let $H$ be an ample integral divisor, and let $\varepsilon>0$. Set $c(D)=c_2(X)D$.

Let $\mathcal F$ be the set of all primitive type-III contractions on $X$. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) proves [the cube-growth condition](type-iii-positive-sign-finiteness.md#result): for one constant $C\ge0$ depending on $(X,H)$,

$$
-E^3\le C H^2E\qquad(E\in\mathcal F,\ E^3<0).
\tag{G}
$$

One can take $C=\frac{13}{2}C_0+18$, where $|c(D)|\le C_0H^2D$ on the pseudoeffective cone. This covers normal, vertically nonnormal, and horizontally nonnormal exceptional divisors; it does not assert a common surface classification.

**Exceptional-divisor sector.** Only finitely many members of $\mathcal F$ have exceptional divisor $E$ satisfying

$$
\boxed{c(E)\ge\varepsilon H^2E.}
\tag{1}
$$

**Supporting-nef sector.** Only finitely many members $\varphi:X\to Y$ of $\mathcal F$ satisfy

$$
\boxed{\varphi^*\operatorname{Nef}(Y)
\subseteq\{D:c(D)\ge\varepsilon H^2D\}.}
\tag{2}
$$

Primitive type-II contractions may be added to the supporting-nef statement because they are already finite on fixed $X$. Condition (1) concerns the exceptional class, which is not nef. Condition (2) concerns the whole supporting nef face and is the primitive divisorial sector in [Uehara, Conjecture 2.6(i)](https://arxiv.org/pdf/math/0312498#page=12). The two conditions are different; the transfer from (2) to (1) is proved below. The nonpositive-sign proof is independent of (G), while the positive-sign proof now uses its unrestricted verification. No assertion about arbitrary nonprimitive contractions, small contractions, or rational polyhedrality of the target nef cone is made.

For every sequence of distinct type-III exceptional divisors in $\mathcal F$, put $m_i=H^2E_i$. Then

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

Thus every infinite family of primitive type-III exceptional divisors accumulates only on the square-zero part of the actual Chern-null nef face. In particular, strict positivity of $c$ on the nonzero real nef cone implies finiteness of all primitive divisorial contractions on $X$.

## The positive Hodge sign

[type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md) proves, without Chern positivity, finiteness of the members of $\mathcal F$ with

$$
HE^2>0.
\tag{5}
$$

Its proof uses the two positive curve factors of $q_E$, discreteness of the second factor, and pairwise effectivity of distinct exceptional primes. Together with the complete bridge, it supplies the finite positive-sign subset for every primitive type-III family. The two conductor calculations verify (G) without applying the semismooth cube formula to a vertically nonnormal member.

## The nonpositive sign on a sector

For an arbitrary primitive type-III exceptional divisor, write

$$
m=H^2E>0,\qquad s=HE^2\le0,\qquad d=Hf>0,
$$

where $f$ is the general whole conic fibre. The [factorization without normality](type-iii-positive-sign-finiteness.md#factorization-without-normality) gives

$$
E^3=-\frac{4m}{d^2}-\frac{4s}{d}.
$$

The relative-vanishing calculation in [the repaired reducible-cubic note](reducible-cubic-contraction-finiteness.md#type-iii-divisor-including-the-nonnormal-case) does not require a reducible intersection cubic: it gives $\chi(\mathcal O_E)=1-p_a(C)\le1$ for the actual reduced integral centre $C$. Divisor Riemann–Roch therefore yields

$$
c(E)=12\chi(\mathcal O_E)+\frac{8m}{d^2}+\frac{8s}{d}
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

Bounded exceptional degree gives finitely many divisors by the [independent nef correction after finite discard](type-iii-positive-sign-finiteness.md#uniform-nef-correction-after-finite-discard). Bounded whole-fibre degree also gives finiteness without normality. Choose a reduced rational component $R$ of a general fibre, so $HR\le d$ and $ER<0$. Its covering family lies in a Hilbert scheme with one of the finitely many polynomials $et+1$ for the bounded positive integers $e=HR$. A nearby integral deformation of $R$ must remain inside $E$: otherwise its intersection with the effective Cartier divisor $E$ would be nonnegative, contrary to the constant negative degree. An irreducible Hilbert component containing a dense part of the covering family consequently sweeps exactly $E$. Distinct exceptional primes cannot use the same such component. Each of the finitely many Hilbert schemes has finitely many irreducible components, proving finiteness in the bounded-$d$ alternative.

Thus (7) proves finiteness of the entire nonpositive-sign sector, including vertical nonnormality, without (G) or a smooth-centre classification. Together with (5), this proves the exceptional-divisor sector theorem for $\mathcal F$.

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

If $m\ge2B/\varepsilon$, this implies $c(E)\ge(\varepsilon/2)m$, placing a member of $\mathcal F$ in its already finite exceptional-divisor sector. The remaining $m$ are bounded, and therefore give finitely many exceptional divisors. Adding the finite exceptional set omitted in (8) proves (2) for all primitive type-III contractions. The transfer itself does not use (G). Type-II contractions are finite on fixed $X$ independently of any sector condition.

## The null accumulation locus

For an arbitrary sequence, the [independent tail correction](type-iii-positive-sign-finiteness.md#uniform-nef-correction-after-finite-discard) gives $E_i+2H$ nef after omitting finitely many terms. The normalized nef slice $H^2D=1$ is compact. Since bounded $m$ contains finitely many exceptional divisors, $m_i\to\infty$ and normalized accumulation points are nef and satisfy $H^2\alpha=1$. These assertions do not require (G).

By Miyaoka nonnegativity on the nef cone,

$$
c(E_i)\ge-2c_H.
$$

Thus $\liminf c(E_i)/m_i\ge0$ for every sequence. The exceptional-divisor sector theorem, applied to every positive $\varepsilon$, gives $\limsup c(E_i)/m_i\le0$, proving (3). It follows that every normalized limit satisfies $c(\alpha)=0$.

For the fixed $H$, (5) removes only finitely many terms. Therefore $HE_i^2\le0$ eventually, and

$$
H\alpha^2=\lim_i\frac{HE_i^2}{m_i^2}\le0.
$$

Nefness gives the opposite inequality, so $H\alpha^2=0$. Since $H$ is ample and $\alpha$ is nef, this means $\alpha^2=0$ numerically. Finally, every type-III form $q_{E_i}$ has rank two, including in the nonnormal case; closedness of the rank-at-most-two locus gives $\operatorname{rank}q_\alpha\le2$. This proves (4).

If the locus in (4) is empty, all primitive type-III contractions are finite even when some other nonzero nef classes are Chern-null. Under strict Chern positivity that locus is empty, and the independent type-II finiteness theorem gives finiteness of all primitive divisorial contractions. No rationality or semiampleness of an arbitrary limit in (4) follows merely from the sector argument.
