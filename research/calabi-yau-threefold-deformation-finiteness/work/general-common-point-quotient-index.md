# The quotient index at the common-point base point

Date: 2026-10-26. Status: a complete local index and equivariant Riemann–Roch calculation in the reduced exceptional case. It bounds the Cartier quotient sector and determines the remaining index-two sector exactly at the base point. The deductions await independent mathematical review. The index-two calculation alone does not give an upper bound for \(b\).

## The setting and the result

Use the reduced, nongenerated case of the [canonical-vertex argument](general-common-point-canonical-vertex.md#the-minimal-degree-image-in-the-reduced-case) and the [trace-selection argument](general-common-point-trace-selection.md#the-reduced-exceptional-case), with \(b\ge2\). Thus

\[
\varphi:Y\longrightarrow W,\qquad L=\varphi^*A,
\tag{1}
\]

where \(W\) is a normal Gorenstein canonical Calabi–Yau threefold, \(A\) is ample Cartier, \(|A|\) has exactly one base point \(p\), and \(2A\) is globally generated. The complete numerical data are

\[
A^3=2b,\qquad
h^0(W,mA)=\frac b3m^3+\left(\frac{2b}3+2\right)m\quad(m\ge1).
\tag{2}
\]

The rational map \(|A|\) has degree two onto a normal threefold \(Z\subset\mathbf P^{b+1}\) of minimal degree \(b-1\). Its involution \(\sigma\) acts regularly on \(W\). Write

\[
q:W\longrightarrow T=W/\langle\sigma\rangle.
\tag{3}
\]

Then \(T\) is birational to \(Z\), hence rational. Choose the linearization of \(A\) for which all sections of \(A\) are invariant. Let \(F\) denote the resulting reflexive polarization on \(T\):

\[
\mathcal O_T(mF)=(q_*\mathcal O_W(mA))^+.
\tag{4}
\]

It is Cartier outside \(q(p)\), \(2F\) is an ample Cartier line bundle, \(q^*(2F)=2A\), and

\[
F^3=b,\qquad h^0(T,F)=b+2.
\tag{5}
\]

There are two possible outcomes.

* If \(F\) is Cartier at \(q(p)\), then \(\omega_T\simeq\mathcal O_T(-2F)\). Consequently \(T\) is a canonical Gorenstein Fano threefold and \(b\le9\).
* If \(F\) is not Cartier there, then \(p\) is singular on \(W\), the fixed scheme at \(p\) has length two, and the local cover has the form

    \[
    \{t^2+f(x,y,z)=0\},\qquad
    \sigma(x,y,z,t)=(-x,-y,-z,t),\qquad
    f(-x,-y,-z)=f(x,y,z).
    \tag{6}
    \]

    Every section of \(2A\) is invariant. The morphism \(|2A|\) has degree exactly two, while \(|2F|\) is free and birational. For every integer \(m\),

    \[
    \boxed{\quad
    \chi(T,\mathcal O_T(mF))
    =b\binom{m+2}{3}+
    \left\lfloor\frac{(m+2)^2}{4}\right\rfloor .
    \quad}
    \tag{7}
    \]

The local cover in (6) is only asserted to be cDV. It need not have an isolated singularity. In particular, the proof does not assume that \(T\) is terminal or apply a terminal basket formula globally.

## The two characters

The quotient \(T\) has rational singularities: this follows from rationality of the singularities of \(W\) and [Boutot's theorem for reductive quotients](https://doi.org/10.1007/BF01405091). Since \(T\) is rational, \(H^3(T,\mathcal O_T)=0\). Taking invariants in the finite pushforward gives

\[
H^3(W,\mathcal O_W)^+=0.
\tag{8}
\]

The space on the left before taking invariants is one-dimensional. Equivariant Serre duality therefore shows that the involution acts by \(-1\) on the global generator of \(\omega_W\):

\[
\sigma|_{H^0(W,\omega_W)}=-1.
\tag{9}
\]

This canonical character is independent of the chosen linearization of \(A\).

At any fixed point outside \(p\), an invariant section of \(A\) is nonzero. Hence the stabilizer character on the fiber of \(A\) is \(+1\) there. If it is also \(+1\) at \(p\), equivariant descent makes \(F\) Cartier everywhere. If it is \(-1\) at \(p\), then \(p\) is an isolated point of the support of the fixed scheme: that character is locally constant along the fixed scheme, and a positive-dimensional fixed component through \(p\) would consist of base points.

Squaring the character removes this obstruction, which proves the asserted Cartier descent for \(2F\). Its ampleness follows by finite pullback. Generation of \(2F\) is also available before the case distinction. Away from \(q(p)\), squares of sections of \(F\) generate. At \(p\), choose a section of \(2A\) nonzero there and average it. Its value is preserved because the fiber character of \(2A\) is \(+1\). The invariant section descends and generates at \(q(p)\).

For all integers \(m\), finite pushforward and invariants give

\[
H^i(T,\mathcal O_T(mF))
=H^i(W,\mathcal O_W(mA))^+.
\tag{10}
\]

In particular \(H^1\) and \(H^2\) vanish for every \(m\), all higher cohomology vanishes for \(m>0\), and \(\chi(\mathcal O_T)=1\). These vanishings come from the original smooth Calabi–Yau model and do not require a vanishing theorem on a potentially non-Cartier quotient polarization.

## The fixed scheme at a non-Cartier point

Suppose the character of \(A_p\) is \(-1\). The companion proves that \(p\) is cDV and that the local base ideal \(J\) satisfies

\[
e(J)\le2.
\tag{11}
\]

Indeed \(J\) contains the three-minor parameter ideal whose local colength is two in the reduced case.

If \(W\) is smooth at \(p\), an isolated involution has three negative tangent eigenvalues. Its fixed scheme is reduced of length one.

Suppose instead that \(p\) is singular. Take an equivariant minimal hypersurface embedding in a smooth four-dimensional germ. Write \(r_+\) for the number of positive tangent eigenvalues, and \(\varepsilon\) for the character of the hypersurface equation. The cDV equation has multiplicity two.

If \(r_+=0\), its nonzero quadratic part forces \(\varepsilon=+1\). The residue formula for the canonical character would then give

\[
\frac{\det(-I_4)}{\varepsilon}=+1,
\]

contrary to (9). Thus \(r_+>0\). Isolatedness of the fixed point now forces \(r_+=1\) and requires a nonzero restriction of the equation to that positive axis. That restriction also forces \(\varepsilon=+1\). We may therefore use coordinates with characters

\[
(x,y,z,t):(-1,-1,-1,+1).
\tag{12}
\]

Let the equation be \(G(x,y,z,t)=0\). The scheme-theoretic fixed locus has ring

\[
\mathbf C[[t]]/(G(0,0,0,t)).
\tag{13}
\]

Write its length as \(k\). Since the hypersurface is singular, \(k\ge2\). The odd-coordinate ideal

\[
I_\sigma=(x,y,z)\subset\mathcal O_{W,p}
\tag{14}
\]

is a parameter ideal of colength \(k\). In a local eigenframe for \(A\), every globally invariant section is an odd function. Consequently \(J\subset I_\sigma\), and monotonicity of Hilbert–Samuel multiplicity gives

\[
2\ge e(J)\ge e(I_\sigma)
=\operatorname{length}(\mathcal O_{W,p}/I_\sigma)=k.
\tag{15}
\]

Hence \(k=2\). Equivariant Weierstrass preparation in the positive coordinate, followed by completing the square, gives precisely (6). The same calculation does not imply isolatedness of the singular locus of the hypersurface.

For the next calculation, set \(k=0\) in the Cartier case, \(k=1\) in the hypothetical smooth non-Cartier case, and \(k=2\) in the singular non-Cartier case.

## Lefschetz–Riemann–Roch without a terminal assumption

The needed correction is most directly computed on \(W\), where \(A\) is a genuine line bundle. Define

\[
\Lambda(m)=\sum_i(-1)^i
\operatorname{Tr}\!\left(\sigma\mid H^i(W,\mathcal O_W(mA))\right).
\tag{16}
\]

The singular Lefschetz–Riemann–Roch theorem of [Baum–Fulton–Quart, §§0.6 and 2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6264-11511_2006_Article_BF02392092.pdf#page=4) expresses this as a sum of fixed-scheme contributions and is compatible with tensoring by equivariant line bundles. Every fixed component other than the possible negative-character point carries character \(+1\) on \(A\). Its contribution is a polynomial in \(m\) of degree at most its dimension, hence at most two.

At the possible negative-character point, [their explicit local complete intersection formula, §3.3, printed p. 208](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6264-11511_2006_Article_BF02392092.pdf#page=16), gives

\[
\text{local contribution}
=(-1)^m\,\frac{k}{(1-(-1))^3}
=\frac{k}{8}(-1)^m.
\tag{17}
\]

For the singular cover there is one positive ambient tangent direction and one invariant equation; these cancel in the excess count in that formula. The scheme-theoretic length in its numerator is the length \(k=2\) from (13), not the reduced length one. For a smooth cover the same formula is the usual isolated-fixed-point contribution \(1/8\).

Thus

\[
\Lambda(m)=Q(m)+\frac{k}{8}(-1)^m,
\qquad \deg Q\le2.
\tag{18}
\]

Equivariant Serre duality and the negative canonical character (9) give

\[
\Lambda(-m)=\Lambda(m).
\tag{19}
\]

Therefore \(Q\) is even. Moreover \(\Lambda(0)=2\), because \(H^0(\mathcal O_W)\) has character \(+1\) and \(H^3(\mathcal O_W)\) has character \(-1\). Also \(\Lambda(1)=b+2\), since all sections of \(A\) are invariant and higher cohomology vanishes. These two values determine

\[
\boxed{\quad
\Lambda(m)=\left(b+\frac{k}{4}\right)m^2+
2-\frac{k}{8}+\frac{k}{8}(-1)^m.
\quad}
\tag{20}
\]

The nonequivariant Euler characteristic on \(W\) is the odd cubic in (2), also for negative \(m\), and is zero at \(m=0\). Averaging its character with (20) yields the exact quotient formula

\[
\boxed{
\begin{aligned}
\chi(T,\mathcal O_T(mF))
={}&\frac b6m^3+
\left(\frac b2+\frac{k}{8}\right)m^2+
\left(\frac b3+1\right)m+1\\
&-\frac{k}{8}\,\mathbf 1_{\{m\ {\rm odd}\}}.
\end{aligned}}
\tag{21}
\]

This proves the proposed periodic correction, with its precise scope, without treating the entire quotient as a terminal threefold. In particular no basket has been assigned to singular curves or to points where \(F\) is already Cartier.

If desired, comparison with the quadratic coefficient in Cartier Hilbert Riemann–Roch gives

\[
-K_T\cdot F^2=2b+\frac{k}{2}.
\tag{22}
\]

Here \(K_T\cdot F^2\) means the canonical Weil cycle intersected with two Cartier multiples of \(F\), divided by the square of that multiple. This numerical interpretation does not require assuming that \(K_T\) is globally \(\mathbf Q\)-Cartier. The proofs below use (21) directly.

## Excluding the smooth index-two cover

Substitute \(m=-2\) into (21):

\[
\chi(T,\mathcal O_T(-2F))=-1+\frac{k}{2}.
\tag{23}
\]

The line bundle \(2F\) is ample Cartier. Equation (10) eliminates intermediate cohomology, negative ampleness eliminates \(H^0\), and Serre duality gives

\[
\boxed{\qquad
h^0(T,\omega_T(2F))=1-\frac{k}{2}.
\qquad}
\tag{24}
\]

The right side is an integer. Thus the hypothetical \(k=1\) case is impossible. A non-Cartier quotient polarization at the unique base point must have the singular cDV cover and length-two fixed scheme described in (6). Its local correction for odd \(F\) is \(-1/4\).

This is a local exclusion enforced by global cohomology. It does not identify every such quotient with an isolated terminal \(cAx/2\) singularity.

## The Cartier quotient bound

Suppose \(k=0\). Then \(F\) is ample Cartier and (24) supplies a nonzero section

\[
\mathcal O_T\longrightarrow\omega_T(2F).
\tag{25}
\]

The map is injective because the target is rank-one torsion-free. Write \(Q\) for its cokernel. For \(k=0\), the polynomial \(P(m)\) in (21) satisfies

\[
P(-m-2)=-P(m).
\tag{26}
\]

Serre duality and (25) therefore imply

\[
\chi(T,Q(mF))
=-P(-m-2)-P(m)=0
\quad\text{for every integer }m.
\tag{27}
\]

A nonzero coherent sheaf has a nonzero Hilbert polynomial with respect to an ample line bundle. Hence \(Q=0\), and

\[
\omega_T\simeq\mathcal O_T(-2F).
\tag{28}
\]

The rational Cohen–Macaulay threefold \(T\) is now Gorenstein, hence canonical. Its anticanonical class is ample. [Prokhorov, *On the degree of Fano threefolds with canonical Gorenstein singularities*, Theorem 1.5](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=1262&what=fullteng) gives

\[
8b=(-K_T)^3\le72,\qquad\boxed{b\le9}.
\tag{29}
\]

This argument does not assume generation of \(F\). It closes the quotient sector with trivial stabilizer character on the polarization, even though the original system \(|A|\) was allowed to have its isolated base point.

## The determined index-two sector

Now let \(k=2\). Formula (21) simplifies to (7), and for \(m\ge0\) it is also the section dimension. Thus the invariant section ring has Hilbert series

\[
\boxed{\qquad
\operatorname{Hilb}_{R_T}(t)=
\frac{1+(b-1)t+bt^2}{(1-t)^3(1-t^2)}.
\qquad}
\tag{30}
\]

Equation (24) gives \(H^0(T,\omega_T(2F))=0\). More directly, (7) gives

\[
h^0(T,2F)=4b+4=h^0(W,2A).
\tag{31}
\]

Therefore every section of \(2A\) is invariant. Since \(2F\) is ample and globally generated, its morphism is finite. Its nondegenerate image lies in \(\mathbf P^{4b+3}\) and has degree at least \(4b+1\). If \(e\) is its generic degree, then

\[
8b=(2F)^3=e\,\deg(\operatorname{im}|2F|),
\]

so \(e=1\). Consequently

\[
\boxed{\quad
|2F|\text{ is free and birational},\qquad
\deg(\varphi_{|2A|})=2.
\quad}
\tag{32}
\]

For completeness, the anti-invariant section dimensions are also fixed:

\[
\dim H^0(W,mA)^-
=b\binom m3-
\left\lfloor\frac{(m-2)^2}{4}\right\rfloor
\qquad(m\ge1).
\tag{33}
\]

They vanish in degrees one and two, and equal \(b\) in degree three. Equivalently, the anti-invariant part of the section ring has Hilbert series

\[
\frac{t^3\bigl(b+(b-1)t+t^2\bigr)}
{(1-t)^3(1-t^2)}.
\tag{34}
\]

## The rational even section

There is a geometric consequence of (22). Choose a general \(S\in|2F|\) avoiding \(q(p)\), and put \(H=F|_S\). Then \(H\) is ample Cartier and globally generated. The pullback surface on \(W\) is a general member of the complete free system \(|2A|\), so it is normal with canonical singularities. Its finite quotient \(S\) is normal with rational singularities. Smoothness of \(S\) is not asserted.

The sequence for the Cartier section \(S\), (10), and (24) give

\[
H^1(S,\mathcal O_S)=H^2(S,\mathcal O_S)=0.
\tag{35}
\]

Restriction of the reflexive sheaf \(\mathcal O_T(F)\), which is a line bundle near \(S\), also gives \(h^0(S,H)=b+2\). Adjunction and (22) yield

\[
\boxed{\qquad
H^2=2b,\qquad
K_S\cdot H=-2,\qquad
q(S)=p_g(S)=0,\qquad h^0(S,H)=b+2.
\qquad}
\tag{36}
\]

Indeed \(K_S\cdot H=2(K_T\cdot F^2)+4F^3=-2\). If \(r:\widetilde S\to S\) is a resolution, \(r^*H\) is nef and big and

\[
K_{\widetilde S}\cdot r^*H=-2.
\tag{37}
\]

Thus \(K_{\widetilde S}\) is not pseudoeffective. The smooth surface has Kodaira dimension \(-\infty\); rational singularities preserve \(q=0\), so its ruled minimal model is rational. Consequently \(S\) is a rational surface. A general curve in \(|H|\) has genus \(b\). This rational-surface conclusion is compatible with unbounded polarized surface degree and does not by itself bound \(b\).

These formulas are compatible with arbitrarily large integer \(b\) at the level of dimensions; they are not a realizability theorem. They pinpoint what a further geometric argument must handle: a singular cDV index cover with fixed length two, a non-Cartier reflexive polarization only at its image, and an even polarization whose full morphism is the involution quotient followed by a finite birational map. Branch geometry on the minimal-degree rational image is additional information beyond this index calculation.
