# Direct Hodge control after a disjoint smooth-centre blowup

Date: 2026-10-28. Assigned baseline: `f2a94a1`. Status: new small-carrier theorem and direct full-Hodge estimate for actual curve and point configurations; pending separate mathematical review. It extends the point-only estimate to one simultaneous blowup of arbitrary pairwise disjoint smooth curves and points. It does not require that the trace polarization attain a minimum, but retains its actual small ample model. Overlapping or infinitely near centres are not covered.

## Result and actual model

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $H$ be an integral nef-big divisor with an actual projective small crepant ample presentation

$$
f:X\longrightarrow Y,\qquad H=f^*H_Y,
\tag{1}
$$

where $Y$ has isolated terminal Gorenstein singularities and $H_Y$ is ample Cartier. The case $f=\operatorname{id}$ is included. This hypothesis is already produced for the recorded high-volume residual minimum; it is not asserted for every nef-big source divisor.

Blow up one disjoint union of smooth connected curves $C_j$ and points $p_i$:

$$
\pi:T\longrightarrow X.
$$

Write $E_j$ and $F_i$ for the respective exceptional divisors. Suppose the actual integral divisors

$$
\begin{aligned}
L&=\pi^*H-\sum_i a_iF_i-\sum_j b_jE_j,\\
A&=L-K_T
=\pi^*H-\sum_i(a_i+2)F_i-\sum_j(b_j+1)E_j
\end{aligned}
\tag{2}
$$

are both nef and big. Nefness forces the integers $a_i,b_j$ to be nonnegative. Discard the centres with zero $L$-weight as below, and let $N$ count all remaining point and curve centres. Henceforth all retained $a_i,b_j$ are positive.

Put

$$
\begin{gathered}
\nu=L^3,\qquad \omega=A^3>0,\qquad
c=c_2(X)H,\qquad s(X)=h^{1,1}(X)+h^{2,1}(X),\\
h_j=H\cdot C_j,\qquad u_j=g(C_j)-1,\qquad
\eta=\sum_jh_j,\qquad \tau=K_TL^2,\qquad q=1536.
\end{gathered}
$$

**Theorem.** The ample contraction of $qL$ is small, and the original source satisfies

$$
\boxed{
s(X)\le q^3\nu+q^2\tau+q\eta+(q+48)c-2N-2.
}
\tag{3}
$$

The actual two-nef conditions give

$$
\boxed{
\tau\le\frac23\nu,\qquad
\eta\le\frac12\nu,\qquad
c\le\frac{34}{3}\nu+36.
}
\tag{4}
$$

Consequently,

$$
\boxed{
s(X)\le3\,625\,470\,240\,\nu+57\,022-2N.
}
\tag{5}
$$

All curve genera are retained in the calculation leading to (4). In particular, no assertion that blowing up a positive-genus curve preserves $H^3$ is used. This is a direct bound in the supplied adjoint objective $\nu$, without an upper bound for $H^3$ or for the individual genera as an additional hypothesis.

If such an actual configuration attains $\mu_{\rm adj}(X)$, then $\nu$ in (3)–(5) may be replaced by that minimum. No theorem here represents an arbitrary adjoint minimizer in this form.

## Removing a zero moving weight

Because the centres are pairwise disjoint, a point with $a_i=0$ or a curve with $b_j=0$ can be omitted from the blowup. The original $L$ is the pullback of the resulting $L_0$, so its nefness, bigness and cube $\nu$ are unchanged. The other divisor has had one point or curve ideal condition removed.

The resulting $A_0$ is nef. For a curve not equal to an omitted curve centre, take its strict transform in the original blowup: its $A_0$-degree is the old nonnegative $A$-degree plus nonnegative centre multiplicities. On an omitted curve centre itself, all other centres are disjoint, and the degree is $H\cdot C_j\ge0$.

For a point omission, $A_0^3-A^3=8$. For a curve omission,

$$
A_0^3-A^3=3h_j-2u_j\ge0.
\tag{6}
$$

The inequality follows from $A^2E_j=2(h_j-u_j)\ge0$ and $h_j\ge0$. Thus $A_0$ remains big. We may make all omissions simultaneously and retain (2) with $a_i,b_j\ge1$. Every count and sum below refers to this normalized configuration.

## The ample contraction of L is small

The effective basepoint-free input used in [the accepted surface construction](positive-hodge-production.md#a-generated-even-divisor-is-enough) applies on smooth $T$: $L$ is nef Cartier, and $L-K_T=A$ is nef-big. It makes $qL$ globally generated for $q=1536$. Let

$$
g:T\longrightarrow Z
\tag{7}
$$

be the connected ample contraction, obtained by Stein factorization of this complete system. Since $L$ is big, $g$ is birational. There is an ample generated Cartier divisor $B$ on normal projective $Z$ with

$$
qL=g^*B.
\tag{8}
$$

We prove smallness on the actual model; it is not assumed for this new contraction.

If an $L$-null curve $\Gamma$ is not contained in any $E_j$ or $F_i$, then

$$
0=L\Gamma=A\Gamma+K_T\Gamma
$$

is a sum of nonnegative terms. Since

$$
K_T=2\sum_iF_i+\sum_jE_j,
$$

all exceptional intersections with $\Gamma$ vanish. Equation (2) then gives $H\cdot\pi(\Gamma)=0$. A prime divisor not exceptional for $\pi$ could not be contracted by $g$: such a divisor would be covered by $g$-contracted curves outside the exceptional divisors, and its image on $X$ would be covered by $H$-null curves. That would contradict smallness of (1).

It remains to check the actual exceptional divisors of $\pi$. For a retained point plane,

$$
L^2F_i=a_i^2>0.
\tag{9}
$$

For a curve centre, the usual blowup intersections are

$$
(\pi^*H)^2E_j=0,\qquad
\pi^*HE_j^2=-h_j,\qquad E_j^3=-2u_j.
\tag{10}
$$

Nefness of $A$ implies

$$
0\le A^2E_j
=2(b_j+1)\bigl(h_j-(b_j+1)u_j\bigr),
\qquad
\boxed{u_j\le\frac{h_j}{b_j+1}.}
\tag{11}
$$

If $h_j>0$, equations (10)–(11) give

$$
L^2E_j=2b_j(h_j-b_ju_j)
\ge\frac{2b_jh_j}{b_j+1}>0.
\tag{12}
$$

If $h_j=0$, the smooth curve $C_j$ lies in a fibre of the original small terminal Gorenstein contraction (1). Such a reduced fibre is a tree of rational curves, as recorded in [the intrinsic local-correction calculation](small-model-chern-bound.md#the-intrinsic-local-correction). Therefore $C_j\simeq\mathbf P^1$, $u_j=-1$, and

$$
L^2E_j=2b_j^2>0.
\tag{13}
$$

No exceptional prime of $\pi$ is contracted by $g$. Together with the preceding argument, this proves

$$
\boxed{g\text{ is small}.}
\tag{14}
$$

In particular, it is an isomorphism outside finitely many exceptional image points. The argument permits a curve centre which is itself an old $H$-null rational curve. It does not require constructing $Z$ as the blowup of a smooth curve on $Y$, or asserting crepancy or trivial canonical class for the new $Z$.

## The actual surface carrier and source cohomology

Choose a general surface in $|B|$ avoiding those finitely many points, and identify it with its inverse image $S\in|qL|$ on $T$. It is smooth and connected, and its complement on $Z$ is affine because $B$ is ample.

The [accepted even-class argument](positive-hodge-production.md#the-even-class-improvement-and-torsion-cancellation) applies to the small map (7). Its perversity and affine-vanishing proof requires precisely a small morphism from a smooth threefold; no terminal or Calabi–Yau assumption on the new target is needed. The blowup formula gives

$$
b_1(T)=0,\qquad b_2(T)=h^{1,1}(X)+N.
$$

Since $q$ is even, that argument yields

$$
\boxed{2(h^{1,1}(X)+N)\le e(S)-2.}
\tag{15}
$$

For comparison, the exact third-cohomology formula is

$$
H^3(T,\mathbf Q)
\simeq H^3(X,\mathbf Q)
\oplus\bigoplus_jH^1(C_j,\mathbf Q)(-1).
\tag{16}
$$

These additional curve summands are not discarded in a purported injection into $S$. The proof uses (15) only for degree two; the middle Hodge bound below comes from the intrinsic inequality on the original source.

## The exact Chern and canonical contribution

Set $M=qL$. Smooth divisor adjunction gives

$$
e(S)=M^3+K_TM^2+c_2(T)M.
\tag{17}
$$

The first two terms are $q^3\nu$ and $q^2\tau$, where (9)–(10) give

$$
\boxed{
\tau=2\sum_i a_i^2
+2\sum_jb_j(h_j-b_ju_j).
}
\tag{18}
$$

The second-Chern identities are

$$
\boxed{
c_2(T)\pi^*H=c+\eta,\qquad
c_2(T)F_i=c_2(T)E_j=0,
\qquad c_2(T)L=c+\eta.
}
\tag{19}
$$

For the pullback identity, compare the Riemann–Roch formulas for $\pi^*H$ and $H$, using $R\pi_*\mathcal O_T=\mathcal O_X$, $K_T(\pi^*H)^2=0$ and $K_T^2\pi^*H=-\eta$. For the exceptional identities, a point plane has Euler number three, while a ruled surface over $C_j$ has Euler number $-4u_j$. Applying divisor adjunction on $T$ and (9)–(10) gives zero in each case. This also explains why the source Chern pairing acquires the curve-degree term $\eta$ but no point term.

Equations (15), (17) and (19) imply

$$
2h^{1,1}(X)
\le q^3\nu+q^2\tau+q(c+\eta)-2N-2.
\tag{20}
$$

The [intrinsic Chern theorem](small-model-chern-bound.md#result), applied to the original presentation (1), gives

$$
e(X)+96c\ge0,
\qquad h^{2,1}(X)\le h^{1,1}(X)+48c.
\tag{21}
$$

It is applied on $X$, not on the non-Calabi–Yau blowup $T$. Combining (20)–(21) proves (3).

## Every local charge is controlled by the actual gap

Disjointness makes the gap additive:

$$
\delta:=\nu-\omega
=\sum_i\delta_i^{\rm pt}+\sum_j\delta_j^{\rm curv},
\tag{22}
$$

where

$$
\begin{aligned}
\delta_i^{\rm pt}&=(a_i+2)^3-a_i^3
=6a_i^2+12a_i+8,\\
\delta_j^{\rm curv}&=3(2b_j+1)h_j
-2(3b_j^2+3b_j+1)u_j.
\end{aligned}
\tag{23}
$$

All these terms are positive after the zero-weight omission. In particular $0\le\delta<\nu$.

For a curve term write $b=b_j$, $h=h_j$, and

$$
t=h-(b+1)u_j\ge0.
$$

Then the three relevant contributions have the exact expressions

$$
\begin{aligned}
\delta_j^{\rm curv}
&=\frac{(3b+1)h+2(3b^2+3b+1)t}{b+1},\\
2b(h-bu_j)
&=\frac{2bh+2b^2t}{b+1},\\
6bh-2b(3b+1)u_j
&=\frac{4bh+2b(3b+1)t}{b+1}.
\end{aligned}
\tag{24}
$$

Since $b\ge1$ and $h,t\ge0$, comparison of the coefficients gives

$$
\boxed{
h_j\le\frac12\delta_j^{\rm curv},\qquad
2b_j(h_j-b_ju_j)\le\frac23\delta_j^{\rm curv},\qquad
6b_jh_j-2b_j(3b_j+1)u_j
\le\frac43\delta_j^{\rm curv}.
}
\tag{25}
$$

For a point term,

$$
2a_i^2\le\frac13\delta_i^{\rm pt},\qquad
6a_i^2+4a_i\le\delta_i^{\rm pt}.
\tag{26}
$$

Equations (18), (22), (25) and (26) already prove $\tau\le2\nu/3$ and $\eta\le\nu/2$.

For the Chern estimate, Kawamata–Viehweg vanishing applies to $L=K_T+A$, so $h^0(T,L)=\chi(T,L)$. The [proved nef-big section bound](adjoint-small-volume.md#the-section-surplus-on-the-canonical-divisor), applied to $L$, gives $h^0(T,L)\le\nu+3$. Since $\chi(\mathcal O_T)=0$, Riemann–Roch and (18)–(19) give

$$
\begin{aligned}
c={}&12h^0(T,L)-2\nu
+\sum_i(6a_i^2+4a_i)\\
&+\sum_j\bigl(6b_jh_j-2b_j(3b_j+1)u_j\bigr).
\end{aligned}
\tag{27}
$$

Using (25)–(26),

$$
c\le10\nu+36+\frac43\delta
\le\frac{34}{3}\nu+36.
$$

This proves the last inequality in (4), retaining the entire curve contribution rather than replacing it by a bound for point weights.

Finally, substitute (4) into (3). The coefficient and constant are

$$
q^3+\frac23q^2+\frac q2+\frac{34}{3}(q+48)
=3\,625\,470\,240,
\qquad
36(q+48)-2=57\,022.
$$

This proves (5).

## A numerical bound on an arbitrary admissible model

There is a useful general deduction which does not require the disjoint-centre presentation. Let $T$ be any smooth projective model birational to a strict Calabi–Yau threefold, let its pulled-back volume form define $K=K_T^\Omega\ge0$, and suppose $L$ and $L-K$ are integral nef-big. Put $\nu=L^3$ and $\tau=KL^2$. Nefness and effectivity give

$$
0\le\tau\le\nu,\qquad
K^2L\ge2\tau-\nu.
$$

The same vanishing, section bound and Riemann–Roch calculation yield

$$
\boxed{
c_2(T)L
=12h^0(T,L)-2\nu+3\tau-K^2L
\le11\nu+\tau+36\le12\nu+36.
}
\tag{28}
$$

Thus a general smooth member of $|qL|$ has

$$
e(S)\le(q^3+q^2+12q)\nu+36q.
\tag{29}
$$

This general numerical estimate is not a general source Hodge bound. The ample contraction of $L$ can have point-divisor fibres, and the original small-carrier argument may then lose source degree-two classes. The disjoint-centre theorem above proves the necessary smallness rather than leaving that kernel unaccounted for.

## Remaining direct-Hodge problem

The theorem gives direct source control from a larger actual adjoint sector than point blowups: arbitrary genera of disjoint smooth curve centres are included, and an old $H$-null rational curve may also be a centre. A bounded supplied objective $\nu$ suffices for a Hodge bound in this scope without first bounding $H^3$.

The result does not make a small residual cube $\omega=A^3$ alone sufficient. In a high-weight point configuration the gap $\nu-\omega$ and the source Chern budget can still grow. Nor does the proof apply the additive identities (22)–(27) to overlapping or infinitely near centres; those operations have additional canonical and intersection terms.

No boundedness of all actual adjoint objectives, no universal point-or-disjoint-curve presentation, and no unrestricted Hodge bound are concluded.
