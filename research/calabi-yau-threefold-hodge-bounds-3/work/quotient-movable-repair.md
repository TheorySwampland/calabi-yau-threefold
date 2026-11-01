# A movable quotient trace needs no initial nefness

Date: 2026-11-01. Eighth-batch deduction from `32a76b3`. Once the actual polarized ambient involution of the previous quotient construction exists, its corrected Cartier trace can be repaired by removing its complete fixed divisor and running a finite sequence of smooth CY flops. Initial nefness and raw-image normality are not needed for this construction. The resulting nonzero nef divisor either defines a genuine CY fibration or has positive cube strictly less than half the original volume. Existence of the ambient involution remains an explicit global gate. New deductions await separate mathematical review.

## Retained actual involution

Use the ample minimum-selector setup of [primitive-trace-geometry.md](primitive-trace-geometry.md). Thus $X$ is a smooth strict projective CY threefold, $H$ is ample and section-atomic, and its complete base is finite. A supplied smooth elliptic curve $C$ has $HC=1$, $H|_C=\mathcal O_C(p)$, and the marked complete base point $p$ is reduced. Assume an actual involution $\tau$ of $X$ that preserves $H$ as a line bundle, restricts to $c\mapsto2p-c$ on $C$, and interchanges its two normal factors.

The earlier construction proves that this involution is symplectic, with disjoint fixed curves $F_i$. It gives

$$
\pi:\widehat X=\operatorname{Bl}_{\sqcup_iF_i}X\longrightarrow X,
\qquad q:\widehat X\longrightarrow Y=\widehat X/\tau,
$$

where $Y$ is a smooth strict projective CY threefold. Choose the linearization making the unique section on $C$ invariant. Its character is negative at $p$ and positive at the other three fixed points of $C$. Let $I_-$ index the negative-character fixed curves. There is an actual Cartier divisor $A$ on $Y$ with

$$
q^*A=\widehat H:=\pi^*H-\sum_{i\in I_-}E_i.
\tag{1}
$$

No nefness or bigness of $A$ is assumed below. Its possibly nonnef cube is not used as its volume.

## The complete descended system has at least two sections

Write $R_1^+=H^0(X,H)^\tau$. Every invariant section vanishes along a negative-character fixed curve. Finite quotient descent and the ordinary blowup section identity therefore give

$$
\boxed{H^0(Y,A)=R_1^+.}
\tag{2}
$$

At $p$, the tangent action has two negative and one positive eigenvalues: the elliptic tangent is negative, and the normal interchange has one eigenvalue of each sign. The fibre character of $H$ is negative. Consequently the invariant part of

$$
H_p\otimes\mathfrak m_p/\mathfrak m_p^2
$$

has dimension two. Reducedness of the complete base makes the full first-jet map surjective, and averaging makes its invariant part surjective as well. Hence

$$
\boxed{h^0(Y,A)=\dim R_1^+\ge2.}
\tag{3}
$$

This proves effectivity and nontriviality from the actual source system, rather than from a formal divisor class on the quotient.

## Remove the actual fixed divisor

Let $F$ be the complete fixed divisor of $|A|$, and set

$$
M=A-F.
\tag{4}
$$

Then $M$ is integral Cartier, $|M|$ has no fixed prime, and $H^0(Y,M)=H^0(Y,A)$. In particular $M$ is nonzero and movable. Its numerical class is nonzero as well: an effective nonzero divisor has positive intersection with an ample square, whereas a numerically trivial line bundle on this projective variety has at most one section.

The fixed part is particularly explicit in the retained atomic scope. If a fixed prime on $Y$ pulls back to a nonexceptional source prime, every invariant section of $H$ vanishes on that source prime. Equation (3) contradicts section atomicity. No positive-character branch divisor is fixed either: on its fixed source curve all anti-invariant sections vanish, while the complete system has a nonzero value at a general point.

Thus, writing $B_i=q(E_i)$,

$$
F=\sum_{i\in I_-}m_iB_i,\qquad m_i\in\mathbf Z_{\ge0},
$$

and

$$
\boxed{q^*M=\pi^*H-\sum_{i\in I_-}(1+2m_i)E_i.}
\tag{5}
$$

The odd coefficients have an actual local meaning. Along a negative-character fixed curve, the invariant defining functions are odd in the two negative normal coordinates. Their minimal generic normal order is $1+2m_i$. The coefficient $m_i$ is the fixed multiplicity of the complete descended system, not an assumed stable fixed multiplicity.

If $F_i$ contains a reduced complete base point, the equivariant first-jet map has two independent invariant normal derivatives there. Thus its generic minimal order is one and $m_i=0$. In particular the fixed curve through the original marked $p$ has no extra fixed multiplicity. The fixed-part removal therefore leaves the initial quotient witness $\overline C$ with $M\overline C=0$. No assertion is made that this strict curve stays unchanged through every subsequent flop.

Under the additional raw-normality hypotheses of [quotient-nef-criterion.md](quotient-nef-criterion.md), the complete system $|A|$ already has no fixed divisor, so $M=A$. The construction here does not need that extra hypothesis.

## A strict volume bound before nef repair

The negative-character set is nonempty, since it contains the fixed curve through $p$. Put $V=H^3$ and $P=\pi^*H$. As $H$ is ample and the fixed centres are disjoint smooth curves, for sufficiently small positive rational $t<1$ the divisor

$$
D_t=P-t\sum_{i\in I_-}E_i
$$

is nef-big. More precisely it is the pullback, after the unused positive-centre blowups, of an ample rational divisor on the blowup of just the negative centres. Its actual cube is

$$
D_t^3=V-3t^2\sum_{i\in I_-}HF_i
+t^3\sum_{i\in I_-}(2g(F_i)-2)<V
\tag{6}
$$

for sufficiently small $t$, because the quadratic coefficient is strictly negative. Equation (5) gives $q^*M\le D_t$ in the effective-divisor order. Volume monotonicity and finite pullback therefore imply

$$
\boxed{0\le\operatorname{vol}_Y(M)
=\frac12\operatorname{vol}_{\widehat X}(q^*M)
\le\frac12D_t^3<\frac V2.}
\tag{7}
$$

The argument remains valid when $M$ is not big. It neither substitutes its nonnef cube for volume nor assumes that removing a degree-one fixed divisor preserves the whole graded section ring of $A$. The complete section ring of $M$ is the ring transported in the next step.

## The movable divisor has a smooth CY nef model

Choose an effective member $D\in|M|$ and a sufficiently small positive rational $\varepsilon$ so that $(Y,\varepsilon D)$ is klt. Its log canonical divisor is numerically $\varepsilon M$, hence pseudo-effective. The adopted log minimal-model and abundance inputs apply to this actual effective pair.

Every negative step is small. A divisorial contraction would have negative curves covering its exceptional prime. A member of the movable complete system avoiding that prime has nonnegative intersection with a general such curve, contradicting negativity of $M$. A fibre-type contraction is likewise impossible for this effective pseudo-effective class.

Since $K_Y=0$, the small steps are $M$-flops. They preserve smoothness and Cartier divisors in dimension three: [Kollár, *Flops*, Theorem 2.4, p.17](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3) proves that a Cartier-divisor flop of a terminal threefold has the same analytic singularities as the original threefold. Thus each model here is a smooth projective strict CY threefold. Movability is preserved by its codimension-one identification, so the argument excluding divisorial steps applies throughout.

Termination gives

$$
Y\dashrightarrow Y^+,
\qquad M^+\text{ integral, nef, and nonzero}.
$$

Codimension-one identification preserves its complete section ring and volume. The supplied CY numerical-semiampleness theorem makes $M^+$ numerically semiample. Since $H^1(Y^+,\mathcal O_{Y^+})=0$, a numerically trivial line-bundle difference is torsion, and a positive multiple of $M^+$ is actually semiample.

**Theorem.** Under the actual involution hypotheses above, with no initial nefness or raw-normality assumption, there is a smooth projective strict CY threefold $Y^+$ carrying a nonzero integral semiample divisor $M^+$ such that

$$
\boxed{(M^+)^3=\operatorname{vol}_Y(M)<\frac{H^3}{2}.}
\tag{8}
$$

If the cube is zero, $Y^+$ has a genuine fibration to a positive-dimensional lower-dimensional base. If it is positive, this is a genuine nef-big CY polarization of strictly smaller volume. No bound for the number of flops is required.

The source field changes through the finite quotient. The subsequent fixed-part removal and smooth flops take place on that new field; they do not attempt to recover the old source trace by birational exceptional contractions.

## Hodge consequence and remaining existence gate

Flops preserve the Hodge numbers of $Y$. Hence the exact comparison from the quotient construction remains

$$
\boxed{s(X)=2s(Y^+)-2\rho^++2\rho^--k-3G,}
\tag{9}
$$

where $k$ is the fixed-curve count, $G$ their total genus, and $\rho^\pm$ are the two eigenspace dimensions of $H^2(X,\mathbf Q)$. In Picard rank one, $k\ge2$ and $s(X)\le2s(Y^+)-4$. The zero-cube branch is therefore bounded by the accepted fibred-CY Hodge bound. The positive-cube branch still requires further control: a factor-two Hodge comparison does not become uniform under an unbounded chain of quotient operations.

The remaining gate for this particular field operation is an actual polarized ambient involution with the stated elliptic action. The former initial nefness condition can now be replaced by the proved fixed-part and flop construction. Intrinsic ruled symmetry, invariance of a first normal coefficient, and the special root-collapse sign do not supply that ambient involution; [root-collapse-equivariance.md](root-collapse-equivariance.md) proves a specific obstruction to the latter degeneration route. No universal involution, volume bound, or Hodge bound is claimed.
