# A bounded function algebra on the nonreduced support

Date: 2026-10-28. Status: a faithful-restriction theorem and its actual extension-budget consequence, with complete arguments at the stated scope; awaiting independent review.

## Result

In the actual ideal-kernel sector, a regular tangent section already controls the entire algebra of global functions on the full nonreduced support. No reducedness or multiplicity bound is needed.

Retain the notation and hypotheses of [the tangent-ideal nef-shift theorem](source-active-normalization.md): \(S\subset Y\) is the full effective Cartier support, \(A\subset S\) is the zero curve of an actual tangent section regular on all of \(S\), and

\[
\lambda\simeq\omega_S(A)\simeq\mathcal O_S(S+A)
\quad\text{is nef}.
\tag{1}
\]

The retained connected-block lemma says that \(A\) meets every connected component of \(S\). Then

\[
\boxed{H^0(S,\mathcal O_S(-A))=0,
\qquad H^0(S,\mathcal O_S)\hookrightarrow H^0(A,\mathcal O_A).}
\tag{2}
\]

The injection is an injection of algebras and retains every global nilpotent. Since the actual curves \(A\) already belong to a bounded embedded family, (2) gives a uniform bound on \(h^0(\mathcal O_S)\).

Consequently the residual intersection has a uniform upper bound for arbitrary full Cartier supports and arbitrary lci residual schemes, provided the tangent section is regular on the whole support. The stronger proper-intersection estimate is retained separately. The actual lift of a tangent section and the frozen mixed-duality identity give the general estimate; no Tor term is discarded.

## Faithful restriction lemma

The following argument is independent of the Fourier–Mukai origin.

**Lemma.** Let \(Y\) be a smooth projective threefold, let

\[
S=\sum_{i=1}^r m_iD_i,
\qquad m_i\in\mathbf Z_{>0},
\tag{3}
\]

be an effective Cartier divisor with distinct integral prime divisors \(D_i\), and let \(A\) be an effective Cartier divisor on the full scheme \(S\). Assume that

* \(\mathcal O_S(S+A)\) is nef.
* \(A\) meets every connected component of \(S\).

Then \(H^0(S,\mathcal O_S(-A))=0\).

The line bundle \(\mathcal O_S(A)\) need not extend to \(Y\). Its restrictions to the components and their curve degrees are sufficient.

**Proof.** Choose an ample Cartier divisor \(H\) on \(Y\), and write

\[
q_{ij}=H D_iD_j,
\qquad
a_i=\deg_H\bigl(\mathcal O_S(A)|_{D_i}\bigr).
\tag{4}
\]

For \(i\ne j\), the intersection of the distinct effective Cartier primes is an effective curve or is empty, so \(q_{ij}\ge0\). Moreover \(q_{ij}>0\) exactly when \(D_i\) and \(D_j\) meet. The intersection graph is therefore connected on each connected component of \(S\).

The regular section defining \(A\) restricts to a nonzero section on every integral \(D_i\). Thus \(a_i\ge0\). If \(A\) meets \(D_i\), its restricted zero divisor is a nonempty curve and \(a_i>0\). Nefness gives

\[
a_i+\sum_jm_jq_{ij}\ge0
\qquad\text{for every }i.
\tag{5}
\]

Suppose that \(u\in H^0(S,\mathcal O_S(-A))\) is nonzero. Its divisorial vanishing along \(D_i\), truncated at \(m_i\), defines integers

\[
0\le r_i\le m_i,
\qquad R=\sum_i r_iD_i,
\qquad T=S-R.
\tag{6}
\]

At least one coefficient of \(T\) is positive. Indeed \(S\) is a hypersurface, so \(\mathcal O_S(-A)\) has no embedded associated prime; a section zero at all its generic points is zero.

Factoring out the divisor \(R\) expresses \(u\) as a section

\[
v\in H^0\bigl(T,\mathcal O_T(-A-R)\bigr)
\tag{7}
\]

that is generically nonzero on every reduced component of \(T\). To check this factorization, work in a regular local ring of \(Y\). If \(S\) has equation \(h=\prod f_i^{m_i}\) and a local lift of \(u\) is \(b\), then the common divisorial factor of \(h,b\) is \(\prod f_i^{r_i}\). Division gives (7). Changing the lift by a multiple of \(h\) or changing the trivialization by a unit preserves the exponents, so the local factorizations glue through

\[
I_R/I_S\simeq\mathcal O_T(-R).
\]

For every \(i\) with \(r_i<m_i\), the restriction of (7) is a nonzero section of a line bundle on integral \(D_i\). Its degree against \(H\) is nonnegative. Therefore

\[
a_i+\sum_jr_jq_{ij}\le0
\qquad(r_i<m_i).
\tag{8}
\]

Choose a connected block on which \(T\ne0\), and let

\[
t=\min_i\frac{r_i}{m_i}<1
\tag{9}
\]

over that block. For an index attaining the minimum, \(r_i=tm_i\), so its diagonal contribution cancels in the following exact decomposition:

\[
\begin{aligned}
a_i+\sum_jr_jq_{ij}
&=t\left(a_i+\sum_jm_jq_{ij}\right)
+(1-t)a_i
+\sum_{j\ne i}(r_j-tm_j)q_{ij}\\
&\ge0.
\end{aligned}
\tag{10}
\]

Every term on the right is nonnegative by (4)–(5) and minimality in (9). Since \(r_i<m_i\), equation (8) forces equality in (10). As \(1-t>0\), this gives \(a_i=0\). It also gives \(r_j=tm_j\) for every component meeting \(D_i\).

The same reasoning applies to each such neighbor. Connectedness propagates the minimum ratio and \(a_i=0\) through the whole block. The defining section of \(A\) is therefore nowhere zero on every reduced component of that block, so \(A\) misses the block. This contradicts the second hypothesis and proves the lemma. \(\square\)

The proof permits arbitrary diagonal intersections \(HD_i^2\), arbitrary surface singularities, and arbitrary positive multiplicities. It uses the nonnegative off-diagonal intersections and the actual nef adjoint. It does not replace the nonreduced structure by its reduction.

## Application to the actual tangent section

The bounded tangent curves satisfy

\[
HA+HC=d\le K,
\qquad -b\le\chi(\mathcal O_A)\le0,
\qquad 1\le b\le49,
\tag{11}
\]

with their full schemes and multiplicities retained. Hence their embedded Hilbert polynomials form a finite list. Choose a uniform constant

\[
B_1\ge h^0(A,\mathcal O_A)
\tag{12}
\]

on that bounded family.

The actual [connected-block lemma](source-multiple-tangent.md#a-regular-tangent-section-detects-every-connected-block) supplies the second hypothesis of the restriction lemma. Its argument retains the full transposed fiber: a component on which the tangent section has no zero is disjoint from both \(A\) and the residual curve \(C\); an entire connected surface block of that kind would be an isolated full-fiber component. Connectedness and the nonzero ordinary curve class exclude it.

Equation (1) supplies the nef hypothesis. Applying the lemma to the Cartier sequence

\[
0\longrightarrow\mathcal O_S(-A)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_A
\longrightarrow0
\tag{13}
\]

gives the injection (2), and therefore

\[
\boxed{n:=h^0(S,\mathcal O_S)\le B_1.}
\tag{14}
\]

If \(S\) is nonempty, the same connected-block argument prevents \(A\) from being empty. Empty support contributes nothing and can be omitted from the nonflat-support discussion.

The algebra \(H^0(\mathcal O_S)\) can contain nilpotents; none have been killed in (14). Its nilradical injects into the finite algebra \(H^0(\mathcal O_A)\). In particular its dimension and nilpotence length are uniformly bounded, although this does not bound the local multiplicity of every surface component.

## Proper residual intersection

Assume now that no component of the residual lci curve \(C\) lies in \(S\), so \(Z=C\cap S\) is finite and

\[
SC=\operatorname{length}Z.
\]

Let \(B_0\) be the constant already constructed in [the tangent-ideal note](source-active-normalization.md#proper-residual-intersection-on-a-reduced-full-support), bounding \(h^0(A,\mathcal O_A(A))\) through the generated line \(\mathcal O_A(qH-A)\). The actual extension-space and evaluation calculation there holds for every full Cartier \(S\), before reducedness is imposed, and gives

\[
SC\le n+B_0+1.
\tag{15}
\]

Substitution of (14) proves the full nonreduced estimate

\[
\boxed{0\le SC\le B_0+B_1+1.}
\tag{16}
\]

Likewise the actual extension budget gives

\[
\dim\operatorname{Ext}^1_Y
\bigl(I_C(-S),i_*\mathcal O_S(-A)\bigr)
\le B_1+1.
\tag{17}
\]

These statements use a regular tangent section on the whole nonreduced support. They do not require normality, irreducibility, reduced fixed tangent cycle, or a bound on \(H^2S\) beforehand.

## A mixed residual and the actual tangent lift

For a general residual scheme, put \(Z=C\cap S\), let \(Z_1\) be its pure one-dimensional quotient, and write

\[
J=I_C\otimes\mathcal O_S,
\qquad e=\dim\operatorname{Ext}^1_Y(Q,T)\le n+1.
\]

The exact duality and Euler identity are supplied by [the frozen mixed-residual calculation](source-mixed-residual-duality.md), not reproved here:

\[
SC=\chi(\mathcal O_{Z_1})+\chi(\mathcal O_Z(A)).
\tag{18}
\]

The actual tangent section has a canonical lift in \(H^0(S,J(A))\). Namely, its Kodaira–Spencer class \(\xi_v\in\operatorname{Ext}^1(M,M)\) composes with the intrinsic torsion inclusion and quotient to give

\[
T\longrightarrow M\xrightarrow{\xi_v}M[1]\longrightarrow Q[1].
\]

Cartier duality identifies this composition with a section of \(J(A)\). The local resolution by the column \(h(-b,a)\) identifies its image with the actual tangent determinant \(\pm(a\beta-b\alpha)\). Thus a regular tangent section lifts together with its full \(n\)-dimensional algebra of \(\mathcal O_S\)-multiples. The detailed new compatibility calculation is in [the extension-algebra companion](source-nilpotent-extension-algebra.md).

Using this lift in the frozen mixed-duality exact sequences gives

\[
h^0(\mathcal O_{Z_1})\le B_0+e,
\qquad
h^0(\mathcal O_Z(A))\le B_0+e.
\]

Since Euler characteristic of a coherent sheaf of dimension at most one is at most its zeroth cohomology, (18) proves

\[
\boxed{SC\le2(B_0+n+1)\le2(B_0+B_1+1).}
\tag{19}
\]

The scheme intersection, its pure curve quotient, and its nilpotent structure remain in these formulas. In particular \(SC\) is not identified with the length of \(Z\) in this case, and no assertion \(SC\ge0\) is made. Without the additional actual-lift step, the frozen bounds and (18) already give the weaker but uniform estimate \(SC\le2B_0+3B_1+2\).

## Conversion when the tangent self-intersection is controlled

The retained actual identities and uniform nef shift are

\[
S\gamma=2b_A-A^2+SC,
\qquad 0\le b_A\le b,
\qquad S+qH\text{ nef},
\tag{20}
\]

and

\[
H^2S+qH^3\le18d^2(S\gamma+qd).
\tag{21}
\]

If the fixed-curve analysis supplies \(A^2\ge-L\), equations (19)–(21) yield

\[
\boxed{H^2S\le
18K^2\bigl(2b+L+2(B_0+B_1+1)+qK\bigr).}
\tag{22}
\]

The retained full-support completion criterion then bounds the actual point objects. For proper residual intersection, (16) gives the smaller constant obtained by replacing \(2(B_0+B_1+1)\) with \(B_0+B_1+1\). Thus nonreducedness no longer leaves an uncontrolled global-function or residual-intersection term in the regular-section route. The remaining input is the actual lower bound for \(A^2\), with the full surface and tangent multiplicities retained.

## Boundary of the conclusion

The bounded algebra (14) is not a bound for every coefficient of \(S\). Nonreduced projective supports can have only scalar global functions even with substantial local thickening. The existing degree budget separately bounds the sum of multiplicities of components on which \(A\) has positive degree; attached zero-degree components require their own geometric estimate.

A general actual tangent section is regular precisely when the system is not identically zero on any reduced support component. If a passive component lies in its common zero divisor, the hypothesis of the theorem fails. Dividing out such a fixed divisorial part changes the dualizing-line identity, as tracked in [the passive-separation companion](source-nonreduced-passive-separation.md); one cannot apply (1) to the residual support without that correction.

The extension-algebra companion [retains the actual orbit and nilpotent action](source-nilpotent-extension-algebra.md). Those algebraic constraints do not replace the nef adjoint and connected-block argument used in (10).

No bound on all nonreduced support degrees is claimed from the algebra alone. The new completed step is faithful control of the full global-function algebra, and hence of arbitrary residual intersection and the actual extension-space dimension, throughout the existing regular-tangent-section sector. The [multiple-support branch-jet argument](source-nonreduced-branch-jet.md) supplies the separate fixed-curve estimate when the reduced full support is irreducible.
