# A contained Cartier residual curve on a normal support

Date: 2026-10-28. Status: exploratory deduction with proof, awaiting independent review. This note retains the actual ideal-kernel setting of [the excess-fiber theorem](source-excess-fiber.md). It assumes explicitly that the **whole** residual curve is an effective Cartier divisor on the full normal integral support surface. An ambient locally complete-intersection curve contained in a normal surface need not satisfy this hypothesis.

## Result

Let \(S\subset Y\) be the full divisorial fiber at an actual noncommon source point. Assume that \(S\) is normal and integral, that the actual tangent system is nonzero, and that the whole residual curve \(C\subset S\) is an effective Cartier divisor on \(S\), allowing multiplicities. Choose a nonzero tangent section, with effective Cartier zero curve \(A\subset S\). The actual excess calculation gives

\[
\gamma=[A]+[C],\qquad
HA+HC=d\le K,\qquad
\lambda=\mathcal O_S(S+A)\text{ nef},
\qquad b_A=-\chi(\mathcal O_A)\in[0,b].
\tag{C1}
\]

The local tangent determinant belongs to \(I_C\), so

\[
D=A-C\quad\text{is an effective Cartier divisor on }S.
\tag{C2}
\]

**Theorem.** There is an exact line-bundle identity on the full curve scheme \(C\),

\[
\mathcal O_C(A-C-2S)\simeq\mathcal O_C,
\qquad\text{hence}\qquad 2SC=DC.
\tag{C3}
\]

The intersection is the Cartier intersection on \(S\). It satisfies the uniform upper bound

\[
\boxed{\qquad
SC\le\frac{(HA-HC)HC}{2}
\le\frac{d^2}{16}\le\frac{K^2}{16}.
\qquad}
\tag{C4}
\]

The inequality is an upper bound; shared components of \(D\) and \(C\) can contribute negative self-intersection. There is also a lower bound retaining the remaining tangent-square term:

\[
\boxed{\qquad SC\ge\frac{A^2-K^2}{4}.\qquad}
\tag{C5}
\]

Finally, put \(b_C=SC-\chi(\mathcal O_C)\). Then

\[
b=b_A+b_C,\qquad
0\le b_C\le b_A,\qquad
b_A\ge\lceil b/2\rceil>0.
\tag{C6}
\]

Thus the residual correction in

\[
S\gamma=2b_A-A^2+SC
\tag{C7}
\]

is bounded above independently of the support degree. If \(A^2\) is bounded below, then \(SC\), the residual Euler characteristic, and the Hilbert polynomial of \(C\) are bounded as well. Combining with the normal nef-shift theorem below bounds \(H^2S\) and the full point objects; movability of \(S\) is not required.

**Corollary.** Under these exact hypotheses, the sector \(A^2\ge0\) is bounded in the original parameter frame. One uniform support-degree bound is

\[
H^2S\le18K^2\left(3K+2b+\frac{K^2}{16}\right).
\tag{C7a}
\]

More generally, a uniform lower bound \(A^2\ge-M\) gives the same conclusion with an additional \(M\) inside the parentheses. Thus an unbounded sequence in this normal contained-Cartier sector would require \(A^2\to-\infty\).

## The actual canonical comparison

Because \(C\subset S\) scheme-theoretically, the two actual sections into the incidence agree on \(C\). Therefore their relative dualizing lines satisfy

\[
\lambda_C=\lambda|_C.
\tag{C8}
\]

The retained residual conormal calculation gives \(\lambda_C\simeq\omega_C(2S)\). Meanwhile \(S\) is Cartier in the smooth Calabi–Yau threefold, and \(C\) is Cartier on \(S\), so adjunction on the full possibly nonreduced curve gives

\[
\omega_C\simeq\mathcal O_C(S+C),
\qquad
\lambda|_C\simeq\mathcal O_C(S+A).
\tag{C9}
\]

Comparing (C8)–(C9) proves \(\mathcal O_C(S+A)\simeq\mathcal O_C(3S+C)\), which is (C3). Taking its degree proves \(2SC=(A-C)C\). All terms retain curve multiplicities.

For (C2), locally write the incidence ideal as \((ha,hb)\), with residual ideal \((a,b)\). Every tangent determinant \(k=a\beta-b\alpha\) lies in this ideal. On \(S\), the Cartier hypothesis identifies its image with a section divisible by the local equation of \(C\). Dividing by that equation yields the effective Cartier divisor \(D=A-C\). Normality and integrality ensure that a nonzero tangent section and its quotient have no zero-divisor ambiguity.

## A degree bound for curve intersection on a normal surface

The numerical ingredient is independent of the kernel.

**Lemma.** Let \(S\subset\mathbf P^n\) be a normal integral projective surface, with \(H=\mathcal O_S(1)\). For effective Weil curve cycles \(D_1,D_2\), use Mumford's numerical intersection product. Then

\[
D_1D_2\le(HD_1)(HD_2).
\tag{C10}
\]

For Cartier divisors, this is their ordinary intersection product. The statement allows common components and does not assert that the left side is nonnegative.

**Proof.** Choose a resolution \(\pi:\widetilde S\to S\). For a prime curve \(R\), its numerical pullback is

\[
\pi^{\#}R=\widetilde R+\sum_j a_jE_j,
\qquad
(\pi^{\#}R)E_j=0.
\tag{C11}
\]

The exceptional matrix is negative definite; the coefficients \(a_j\) are nonnegative. The resulting pairing agrees with Cartier intersection, is bilinear, and gives nonnegative intersections for distinct effective prime curves. These are the construction and properties in [Mumford, §II(b), pp. 17–18][mumford]. In particular, for distinct \(R,T\), the formula \((\pi^{\#}R)\widetilde T\) makes nonnegativity explicit: every curve involved is distinct from \(\widetilde T\) and has nonnegative coefficient.

First consider \(R\ne T\). Choose a point \(p\in T\setminus R\). There is an ambient hypersurface of degree \(m\le HR\) containing \(R\) but not \(p\). Here is a direct construction of the needed degree bound. Choose a projective linear subspace of codimension two through \(p\), disjoint from \(R\), and a general codimension-three projection center inside it, avoiding \(p\). Projection to \(\mathbf P^2\) is a morphism on \(R\), with curve image of degree at most \(HR\); the chosen fiber over the image of \(p\) misses \(R\). Pull back the equation of the plane image. For an ambient plane the assertion is just the equation of \(R\) itself.

Restrict this hypersurface to \(S\). Its divisor is

\[
mH=R+E,
\tag{C12}
\]

where \(E\) is effective and has no component \(T\), since the hypersurface does not contain \(p\). Nonnegativity for distinct prime components gives \(ET\ge0\). Consequently

\[
RT\le mHT\le(HR)(HT).
\tag{C13}
\]

For the self-intersection, put \(H'=\pi^*H\). It is nef and big. Hodge index on \(\widetilde S\) gives

\[
R^2=(\pi^{\#}R)^2
\le\frac{(H'\pi^{\#}R)^2}{(H')^2}
=\frac{(HR)^2}{H^2S}
\le(HR)^2,
\tag{C14}
\]

since the positive integral surface degree \(H^2S\) is at least one. Apply (C13) to distinct pairs of prime components and (C14) to equal pairs, then sum with the nonnegative coefficients of \(D_1,D_2\). This proves (C10). \(\square\)

This proof does not replace a Weil curve by a Cartier curve on the singular surface. The numerical pullback is what permits prime components of the Cartier divisors to be treated separately, even when those individual components are not \(\mathbf Q\)-Cartier.

## The numerical budget

Apply (C10) to the effective Cartier divisors \(D=A-C\) and \(C\). Set

\[
x=HD=HA-HC\ge0,\qquad y=HC\ge0.
\]

The actual degree identity in (C1) is \(x+2y=d\). Thus (C3) yields

\[
SC=\frac{DC}{2}\le\frac{xy}{2}
=\frac{(d-2y)y}{2}
=\frac{d^2}{16}-\left(y-\frac d4\right)^2.
\tag{C15}
\]

This proves (C4), including the factor \(1/16\). Using only \(HA\le K\), instead of the full sum \(HA+HC\le K\), would give the weaker valid constant \(1/8\).

Since \(A=D+C\) and \(DC=2SC\),

\[
A^2=D^2+C^2+4SC.
\tag{C16}
\]

Hodge index gives \(D^2\le x^2\) and \(C^2\le y^2\), including when these squares are negative. Since \(x^2+y^2\le(x+2y)^2=d^2\le K^2\), rearranging (C16) proves (C5).

The actual Euler identity is

\[
-b=\chi(\mathcal O_A)+\chi(\mathcal O_C)-SC,
\]

so \(b=b_A+b_C\). Nefness of \(\lambda_C\simeq\omega_C(2S)\) gives \(\lambda C=2b_C\ge0\), while \(\lambda A=2b_A\). Because \(A-C=D\) is effective and \(\lambda\) is nef,

\[
2b_A-2b_C=\lambda D\ge0.
\tag{C17}
\]

This proves (C6). Finally \(SA=2b_A-A^2\) by adjunction on \(A\), and \(\gamma=[A]+[C]\), giving (C7) and the useful upper estimate

\[
S\gamma\le 2b-A^2+\frac{K^2}{16}.
\tag{C18}
\]

If \(A^2\ge-M\), then (C4)–(C5) put \(SC\) in the fixed interval \([-(M+K^2)/4,\ K^2/16]\). Since \(\chi(\mathcal O_C)=SC-b_C\), \(0\le b_C\le b\le49\), and \(HC\le K\), only finitely many residual Hilbert polynomials occur. Thus an unbounded residual Euler correction in this contained-Cartier sector forces \(A^2\to-\infty\).

## The normal support-degree consequence

The [normal nef-shift theorem](source-normal-residual.md#conversion-to-support-degree), equation (N4), supplies

\[
S+3H\text{ nef},\qquad
H^2S+3H^3\le18d^2(S\gamma+3d)
\tag{C19}
\]

for the full normal integral \(S\). Combine (C18) with (C19). If \(A^2\ge-M\), then

\[
H^2S+3H^3
\le18d^2\left(3d+2b+\frac{K^2}{16}+M\right)
\le18K^2\left(3K+2b+\frac{K^2}{16}+M\right).
\tag{C20}
\]

At \(M=0\), this proves (C7a). The [full support-degree completion criterion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) then bounds the actual torsion lines, residual schemes, and extension middle terms. This conclusion imposes no smoothness or rational-singularity hypothesis beyond the stated normality, and no movability or positive geometric genus assumption.

The result removes the independent upper \(SC\) term from the ordinary-curve pairing and closes the nonnegative-square sector under the stated contained-Cartier hypothesis. It does not remove the remaining negative tangent self-intersection, does not address a merely Weil residual curve on \(S\), and does not assert that every contained ambient locally complete-intersection curve is Cartier on \(S\).

[mumford]: https://www.dam.brown.edu/people/mumford/alg_geom/papers/1961a--TopSingSurface-NumDam.pdf
