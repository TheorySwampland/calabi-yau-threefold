# Geometric constraint on primitive degree

Date: 2026-10-12. This continues [the numerical reduction](numerical-route.md); it does not reprove bounded-volume finiteness. The class and deformation relation remain those in `ENTRY.md` and the input problem. Assertions below are either derived explicitly or attributed to a primary source. The unrestricted conjecture is not settled.

## Outcome

Surface geography strengthens the bounds on \(c_2\cdot H\), but the tested inequalities still admit unbounded primitive cubic data at fixed Hodge dimensions. A genuinely additional condition appears at extension: for a smooth ample divisor \(S\) in any smooth projective threefold with trivial canonical bundle,

\[
\operatorname{div}(c_1(K_S))\mid c_2(S)-K_S^2.
\]

Here divisibility is computed in integral cohomology modulo torsion. An explicit infinite family of smooth surfaces with ample canonical bundle and \(c_2(S)-K_S^2=12\) fails this necessary condition, so none of these surfaces can extend as an ample divisor in a Calabi–Yau threefold. This separates the existence of surfaces with admissible Chern numbers from the required threefold extension.

There is also a clean conditional degree bound: if a complete-intersection curve cut by two members of \(|mH|\) is Brill–Noether general, then \(m^3H^3\leq54\). Such generality cannot be assumed for the sections under consideration.

## Surface calculation

Let \(H\) be primitive ample on a rank-one strict Calabi–Yau threefold, and put \(d=H^3\), \(c=c_2(X)\cdot H\), \(q=h^{2,1}(X)\), and \(\epsilon=c_3(X)=2-2q\). For \(B=mH\), write \(D=B^3=m^3d\) and \(C=c_2(X)\cdot B=mc\). Assume \(|B|\) is free and choose a smooth member \(S\). Adjunction, the restriction sequence and Kodaira vanishing give

\[
K_S=B|_S,\quad q(S)=0,\quad K_S^2=D,\quad c_2(S)=D+C,
\]

\[
\chi(\mathcal O_S)=\frac{2D+C}{12},\qquad p_g(S)=\frac{2D+C}{12}-1.
\]

Substitution in the classical surface inequalities yields the following bounds. Their use for Calabi–Yau sections, including the extra hypotheses, is recorded in [Kanazawa–Wilson, Proposition 2.2](https://arxiv.org/pdf/1201.3266).

| Input on the surface | Consequence |
| --- | --- |
| Noether: \(K_S^2\geq2p_g-4\) | \(C\leq4D+36\) |
| Birational canonical map: \(K_S^2\geq3p_g-7\) | \(C\leq2D+40\) |
| Canonical image generically cut out by quadrics: \(K_S^2\geq4p_g-12\) | \(C\leq D+48\) |
| Bogomolov–Miyaoka–Yau: \(K_S^2\leq9\chi\) | \(C\geq-2D/3\) |

The last inequality adds nothing to the known \(c\geq0\). For Noether the constant 36 improves to 30 when \(D\) is odd. The first two bounds become \(c\leq4m^2d+36/m\) and \(c\leq2m^2d+40/m\), respectively. Effective generation gives useful explicit instances: \(|3H|\) is free for \(d>1\), while \(|5H|\) is free and birational for all \(d\). Therefore

\[
c\leq36d+12\quad(d>1),\qquad c\leq58\quad(d=1).
\]

The effective statements used here are in [published Gallego–Purnaprajna, p. 142 and Appendix, p. 148](https://scispace.com/pdf/very-ampleness-and-higher-syzygies-for-calabi-yau-threefolds-4fj7cj0o0l.pdf). These estimates control \(c\) from \(d\); they do not control \(d\) from a Hodge bound.

## Curve condition

Choose two transverse smooth members of \(|B|\), and let \(\Gamma\) be their intersection. Set \(L=B|_\Gamma\) and \(n=h^0(X,B)\). Two restriction sequences, using \(H^1(\mathcal O_X)=H^1(\mathcal O_S)=0\), give

\[
L^{\otimes2}=K_\Gamma,\quad \deg L=D,\quad g(\Gamma)=D+1,\quad h^0(\Gamma,L)=n-2.
\]

Thus \(L\) is a theta characteristic with many sections. Clifford's inequality gives \(n-2\leq D/2+1\), which is exactly the Noether bound \(C\leq4D+36\) after substituting \(n=(2D+C)/12\).

Suppose additionally that \(\Gamma\) is Brill–Noether general: every existing complete linear series has nonnegative Brill–Noether number. The usual condition and its general-curve theorem are in [Griffiths–Harris, original paper](https://publications.ias.edu/sites/default/files/varietyspline.pdf). Applied to \(L\), it reads

\[
0\leq\rho=g-(h^0L)(g-\deg L+h^0L-1)=D+1-(n-2)^2.
\]

Since \(C\geq0\), one has \(D\leq6n\). Consequently \((n-2)^2\leq6n+1\), so the integer \(n\) is at most 9 and

\[
\boxed{m^3d=D\leq54.}
\]

This is a conditional bound, not a universal theorem. For example, \(|4H|\) is always free and its section curves have \(D\geq64\); they are necessarily Brill–Noether special. They are also never Petri general: \(n\geq4\), and the nonzero space \(\bigwedge^2H^0(L)\) lies in the kernel of the Petri multiplication \(H^0(L)\otimes H^0(L)\to H^0(K_\Gamma)\). Generality inside the linear system is therefore different from generality in the moduli space of curves.

## Chern inequality and its direction

Slope semistability of the cotangent bundle gives the ordinary discriminant inequality \(6c\geq0\). Twisting by a very ample divisor and using Schur positivity gives further inequalities, but these again bound Chern numbers in terms of degree; see [Kanazawa–Wilson, Corollary 3.4](https://arxiv.org/pdf/1201.3266).

More recent input is stronger. For **very ample** \(B\), with its complete embedding in \(\mathbf P^N\), [Kanazawa, version 2, Theorems 5.2 and 5.3](https://arxiv.org/html/2609.17513v2) gives

\[
\epsilon\geq-5D-C-\frac{C^2}{4D},\qquad
\epsilon\geq40D\left[\left(1-\frac C{10D}\right)^{3/2}-1\right].
\]

The second right-hand side is \(-6C+Q(D,C)\), where

\[
s=\sqrt{1-C/(10D)},\qquad Q(D,C)=20D(1-s)^2(2s+1).
\]

Thus \(\epsilon+6C>0\) when \(C>0\). The statement uses \(0\leq C\leq10D\); it does not assume rank one. It improves the earlier inequality \(\epsilon+10C\geq0\) of [Sun, Corollary 6.3](https://arxiv.org/html/2504.16829v1).

For fixed \(C>0\), \(Q(D,C)=3C^2/(20D)+O(D^{-2})\). Hence at fixed \(\epsilon+6C>0\), the estimate permits arbitrarily large \(D\). It supplies a lower-degree restriction near equality, not the upper-degree bound needed here.

The same Kanazawa version proves the conditional bound \(D\leq34\) for a nondegenerate embedding in \(\mathbf P^6\). There the additional self-intersection identity gives \(C=84-2D\) and \(\epsilon=49D-588-D^2\); substitution into \(\epsilon+6C\geq0\) yields \(-D^2+37D-84\geq0\), hence the integer bound. No such fixed ambient dimension is available in the original problem.

## Simultaneous unbounded numerical direction

Fix \(q\geq0\), and take integers \(k\geq\max\{4,q\}\). Consider formal data

\[
d=c=12k,\qquad \epsilon=2-2q.
\]

They have integral Riemann–Roch polynomial \(2kn^3+kn\). For every \(m\geq1\), the corresponding section invariants have

\[
D=12km^3,\quad C=12km,\quad \chi(\mathcal O_S)=2km^3+km,
\quad \frac{K_S^2}{\chi(\mathcal O_S)}=\frac{12m^2}{2m^2+1}\in[4,6).
\]

They satisfy all surface inequalities in the table, including the quadrics inequality, and Clifford. They also survive both displayed jet inequalities: the quadratic lower bound is at most \(-75k\); the volume lower bound is at most \(-4C\leq-48k\), using \((1-x)^{3/2}\leq1-x\). Both are below \(2-2q\).

For completeness the additional tangent and secant inequalities do not eliminate this direction either. In the complete embedding, \(N=2km^3+km-1\). The tangent upper bound becomes \(\epsilon\leq236km^3-74km+10\), which holds. The strengthened double-point lower bound is

\[
\epsilon\geq-D^2+35D-7C+(N-5)(N-6)+2.
\]

Since \(C\leq D\), its right-hand side is at most \(-15D^2/16+127D/4+44\), and hence at most \(-135k^2+381k+44\leq-2k\) for \(k\geq4\). These two cited bounds are [Kanazawa v2, Theorem 3.3 and Proposition 5.10](https://arxiv.org/html/2609.17513v2). Therefore every listed inequality holds, with fixed Hodge dimensions and unbounded \(d\). This is numerical compatibility, not a construction of Calabi–Yau threefolds.

## Divisibility obstruction to extension

**Lemma.** If \(S\subset X\) is a smooth ample divisor in a smooth complex projective threefold with \(K_X\simeq\mathcal O_X\), then

\[
\operatorname{div}(c_1(K_S))\mid c_2(S)-K_S^2.
\]

**Proof.** Integral weak Lefschetz gives \(H_i(X,S;\mathbf Z)=0\) for \(i<3\). The universal coefficient theorem consequently makes \(H^3(X,S;\mathbf Z)\) torsion-free. The cohomology exact sequence shows that the cokernel of the injection \(H^2(X;\mathbf Z)\to H^2(S;\mathbf Z)\) is torsion-free. The induced inclusion of the free lattices is therefore saturated: if \(r x\) belongs to its image, then \(x\) does too. It follows that restriction preserves the divisibility of every nonzero class in the image.

Adjunction identifies \(c_1(K_S)\) with the restriction of \([S]\). Write \([S]=rA\) modulo torsion, where \(A\) is primitive. The normal sequence gives \(c_2(S)-K_S^2=c_2(X)\cdot[S]=r\,c_2(X)\cdot A\), an integer multiple of \(r\). By saturation \(r=\operatorname{div}(c_1(K_S))\), proving the claim. ∎

In particular a primitive ample divisor in a Calabi–Yau threefold has primitive canonical class in its own free integral cohomology. This restriction genuinely uses the integral embedding and is absent from the Chern inequalities above.

The same saturation argument also gives \(\operatorname{div}(K_S)^3\mid K_S^2\). See [Canonical extension](canonical-extension.md) for its application to smooth surfaces in \(\mathbf P^3\), including the distinction between smooth and singular threefold extensions.

## Actual surface family excluded by the obstruction

The following explicit construction supplies smooth surfaces with unbounded ample canonical square and fixed deficit 12. It also shows exactly why they cannot be used as Calabi–Yau sections.

Let positive integers \((w_j,y_j)\) satisfy

\[
(w_0,y_0)=(6,1),\qquad
(w_{j+1},y_{j+1})=(2w_j+3y_j,w_j+2y_j).
\]

Then \(w_j^2-3y_j^2=33\), and both coordinates tend to infinity. Put \(s=y+3\) and \(t=5-y+w\). On \(Y=\mathbf P^1\times\mathbf P^1\), choose three smooth branch divisors with half-bidegrees

\[
(a_1,b_1)=(t,3),\quad(a_2,b_2)=(3,t),\quad(a_3,b_3)=(s,s),
\]

meeting transversely without triple intersections. The normalized bidouble cover \(f:S\to Y\), with group \((\mathbf Z/2)^2\) and these three inertia divisors, is connected and smooth. Locally at a crossing of two branch divisors its normalization has coordinates \(u,v\) with base coordinates \(u^2,v^2\); away from crossings it is a simple double-cover local model. This verifies smoothness directly.

Put \(A=t+s+3=w+11\). The eigensheaf decomposition is

\[
f_*\mathcal O_S=\mathcal O_Y\oplus\mathcal O_Y(-L_1)\oplus\mathcal O_Y(-L_2)\oplus\mathcal O_Y(-L_3),
\qquad L_i=(A-a_i,A-b_i).
\]

All coordinates of the \(L_i\) are positive. Künneth therefore gives \(H^1(S,\mathcal O_S)=0\). Using \(\chi(\mathcal O_Y(a,b))=(a+1)(b+1)\), one obtains

\[
\chi(\mathcal O_S)=4+A^2+6t+s^2-4A
=\frac43(w+9)^2+1.
\]

Hurwitz gives \(2K_S=f^*\mathcal O_Y(2w+18,2w+18)\). Thus \(K_S\) is ample and

\[
K_S^2=8(w+9)^2,\qquad
c_2(S)-K_S^2=12\chi(\mathcal O_S)-2K_S^2=12.
\]

The equality for \(2K_S\) must not be replaced without proof by a line-bundle equality for \(K_S\); there can be a 2-torsion difference. In the free cohomology lattice it does imply

\[
[K_S]=(w+9)[f^*\mathcal O_Y(1,1)].
\]

Because \(w+9\geq15\), the canonical divisibility cannot divide 12. The extension lemma consequently excludes **every member of this family** from being a smooth ample divisor in any smooth projective threefold with trivial canonical bundle. The initial surface has \((K_S^2,\chi,c_2)=(1800,301,1812)\). Only ampleness of \(K_S\) is claimed here; no very-ampleness claim is needed or inferred from finite pullback.

## Consequence for the section-ring candidate

The parallel section-ring construction has Hilbert polynomials forcing \(c_2(X)\cdot H=12\) on any smooth Calabi–Yau fiber. If the fiber has rank one, the **very-ample** hypothesis for its embedded \(H\) allows the strict Kanazawa inequality to give

\[
2-2h^{2,1}(X)+72>0,
\qquad h^{2,1}(X)\leq36.
\]

For its degrees \(d\geq210\), the positive correction \(Q(d,12)\) is below 0.104, so \(h^{2,1}=36\) remains allowed. This is a necessary restriction on possible smoothings, not evidence that they exist. The surface construction above supplies a separate warning: actual surfaces with the right Chern numbers can fail extension because integral canonical divisibility is wrong.
