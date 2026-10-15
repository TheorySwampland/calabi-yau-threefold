# Divisorial obstruction to unitary holomorphic factorization

Date: 2026-10-16. Status: a direct strengthening of the [finite uniformization obstruction](quotient-null-branch-divisor.md) to arbitrary unitary monodromy on the complement of an analytic subset. The argument does not require a finite branched cover or rational local weights. The holomorphic factorization and the analytic nature of its carrier are explicit hypotheses; neither has been proved for the actual measurable pencil.

## Statement

Let \(X\) be a connected smooth projective threefold with finite fundamental group. Let

\[
L:\operatorname{Sym}_2(\mathbf R)\longrightarrow
\{\text{real closed }(1,1)\text{-currents with continuous local potentials}\}
\]

be linear and positive on positive semidefinite matrices. Set

\[
P=L(I),\qquad D=[P],
\qquad D^2\cdot B>0
\quad\text{for every prime divisor }B\subset X.
\tag{1}
\]

**Theorem.** There is no proper analytic subset \(Z\subset X\) such that on \(U=X\setminus Z\) the full fixed pencil has local holomorphic factors \(a,b\), generically linearly independent, satisfying

\[
L(M)
=i\bigl(M_{11}a\wedge\bar a
+M_{12}(a\wedge\bar b+b\wedge\bar a)
+M_{22}b\wedge\bar b\bigr)
\quad(M\in\operatorname{Sym}_2(\mathbf R)),
\tag{2}
\]

The matrix parameter \(M\) is the same globally fixed parameter on every chart. Common constant unitary transition functions follow from this full-pencil identity. The resulting character \(\chi:\pi_1(U)\to U(1)\) is allowed to have infinite image. The local result below shows that every nontrivial divisorial meridian, of finite or infinite order, forces the restriction of \(P\) to vanish generically along the corresponding divisor. Equation (1) excludes it. The character then descends to \(X\), where finite fundamental group gives the final contradiction.

## Automatic unitary transition

Compare two holomorphic factorizations on a connected overlap. Equality of the diagonal members of the fixed pencil implies, wherever the forms are nonzero,

\[
a_\alpha=u\,a_\beta,\qquad
b_\alpha=v\,b_\beta,
\qquad |u|=|v|=1.
\]

The ratios are holomorphic, so they are locally constant. The complement of a proper complex analytic subset in a connected overlap remains connected; equivalently, these equalities continue uniquely between its nonempty local pieces. On the dense locus where \(a_\beta,b_\beta\) are independent, equality of the off-diagonal member gives \(u\bar v=1\), hence \(u=v\). The identity theorem extends the equalities through the dependence and zero loci. We obtain

\[
a_\alpha=c_{\alpha\beta}a_\beta,
\qquad b_\alpha=c_{\alpha\beta}b_\beta,
\qquad c_{\alpha\beta}\in U(1).
\tag{3}
\]

The constants satisfy the cocycle relation on triple overlaps because the factors are generically nonzero. Thus they define a rank-one unitary local system on all of \(U\). No enlargement of \(Z\) by the closure of a dependence locus is needed.

## Automatic closedness

The individual holomorphic factors are closed. Indeed, the two diagonal members of (2) are closed, so

\[
0=\partial(i a\wedge\bar a)=i\,da\wedge\bar a.
\tag{4}
\]

At a point where \(a\ne0\), multiplication by the nonzero \((0,1)\)-form \(\bar a\) is injective on \((2,0)\)-forms: under the type decomposition this is tensoring an element of \(\Lambda^{2,0}\) with a nonzero element of \(\Lambda^{0,1}\). Thus \(da=0\) there. Holomorphic continuation gives \(da=0\) everywhere; if \(a\) is identically zero the conclusion is immediate. The same applies to \(b\).

The use of the full pencil ensures that the two diagonal rank-one forms are individually closed. Closedness of their sum alone would not justify (4).

## Local estimate at a divisor

Take a polydisc

\[
V=\Delta_z\times\Delta_w^2,
\qquad B\cap V=\{z=0\},
\qquad V^*=V\setminus B,
\]

around a smooth point of a divisorial component of \(Z\), avoiding its other components. Let the common monodromy be

\[
\chi(\gamma_B)=e^{2\pi i\theta},\qquad 0\leq\theta<1.
\]

After choosing a branch on the universal cover, write

\[
a=z^\theta\left(f_0(z,w)\,dz+
\sum_{j=1}^2f_j(z,w)\,dw_j\right),
\tag{5}
\]

where every \(f_j\) is single-valued and holomorphic on \(V^*\). The same expression applies to \(b\). The branch ambiguity has unit modulus, so all coefficient norms are single-valued.

Let \(\omega\) be the standard Euclidean Kähler form on \(V\). On \(V^*\), the trace identity is

\[
P\wedge\omega^2
=c\,(|a|_\omega^2+|b|_\omega^2)\,dV,
\qquad c>0.
\tag{6}
\]

A positive current has locally finite trace mass. Therefore, on every relatively compact smaller polydisc, all coefficients of \(a,b\) are square-integrable with respect to ordinary Euclidean volume. In particular, for \(K\Subset\Delta^2\) a smaller polydisc and \(0<R<1\),

\[
\int_K\int_{0<|z|<R}|z|^{2\theta}|f_j(z,w)|^2\,dA(z)\,dV(w)<\infty.
\tag{7}
\]

Expand the holomorphic function into its Laurent series,

\[
f_j(z,w)=\sum_{m\in\mathbf Z}c_{jm}(w)z^m,
\qquad c_{jm}\in\mathcal O(\Delta^2).
\]

Angular Parseval on every annulus, followed by Tonelli and exhaustion toward \(z=0\), gives

\[
\begin{aligned}
&\int_K\int_{0<|z|<R}|z|^{2\theta}|f_j|^2\,dA(z)\,dV(w)\\
&\qquad=2\pi\sum_{m\in\mathbf Z}
\left(\int_K|c_{jm}(w)|^2\,dV(w)\right)
\left(\int_0^R r^{2(m+\theta)+1}\,dr\right).
\end{aligned}
\tag{8}
\]

This is an equality of nonnegative quantities, interpreted first with a positive inner radius. The radial integral is finite precisely when \(m+\theta>-1\). Any nonzero holomorphic coefficient has positive squared norm on \(K\). Consequently

\[
c_{jm}=0\quad\text{whenever }m+\theta\leq-1.
\tag{9}
\]

If \(\theta=0\), equation (9) removes every negative Laurent coefficient. Thus a single-valued holomorphic one-form with this finite trace bound extends holomorphically across \(B\). This proves the removability needed later without assuming a priori bounded coefficients.

Suppose now that \(0<\theta<1\). Equation (9) allows only \(m\geq-1\), so (5) becomes

\[
a=z^{\theta-1}\left(F(z,w)\,dz+
\sum_{j=1}^2G_j(z,w)\,dw_j\right),
\qquad F,G_j\in\mathcal O(V).
\tag{10}
\]

The coefficient of \(dz\wedge dw_j\) in \(da=0\), multiplied by \(z^{2-\theta}\), is

\[
(\theta-1)G_j+z\partial_zG_j-z\partial_{w_j}F=0.
\tag{11}
\]

Restricting (11) to \(z=0\) gives \((\theta-1)G_j(0,w)=0\). Since \(\theta\ne1\), each \(G_j\) is divisible by \(z\). Write \(G_j=zH_j\). Then

\[
a=z^{\theta-1}F\,dz+z^\theta\sum_jH_j\,dw_j,
\qquad
(\theta+z\partial_z)H_j=\partial_{w_j}F.
\tag{12}
\]

If \(F=\sum_{m\geq0}F_m(w)z^m\), define

\[
h(z,w)=\sum_{m\geq0}\frac{F_m(w)}{m+\theta}z^m.
\tag{13}
\]

This series converges normally on smaller polydiscs because \((m+\theta)^{-1}\leq\theta^{-1}\), so \(h\) is holomorphic. Comparing coefficients in (12) shows \(H_j=\partial_{w_j}h\). Hence

\[
a=d(z^\theta h),
\qquad b=d(z^\theta k)
\quad\text{for }h,k\in\mathcal O(V).
\tag{14}
\]

No rationality of \(\theta\) has entered the argument.

## Continuous potential and restriction

For \(0<\theta<1\), equation (14) gives on \(V^*\)

\[
P=i\partial\bar\partial q,
\qquad
q=|z|^{2\theta}(|h|^2+|k|^2).
\tag{15}
\]

The function \(q\) is single-valued, plurisubharmonic on \(V^*\), and extends continuously to \(V\) with \(q|_B=0\). Its extension is plurisubharmonic, by removable extension across an analytic subset for locally bounded above plurisubharmonic functions. Set \(Q=i\partial\bar\partial q\) on all of \(V\).

Both \(P\) and \(Q\) are positive closed currents with continuous local potentials and agree on \(V^*\). Their difference is a closed current of order zero supported on the smooth hypersurface \(B\cap V\). The support theorem gives

\[
P-Q=c[B\cap V]
\]

for a real constant \(c\), after shrinking to a connected chart. Continuous plurisubharmonic potentials have zero Lelong numbers; thus both \(P\) and \(Q\) have zero generic Lelong number along \(B\). It follows that \(c=0\). This is the precise reason that no extra divisorial current can be hidden in the extension of (15). The support theorem is treated in [Demailly, *Complex Analytic and Differential Geometry*, Chapter III, §2.C](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf).

Restriction is defined by restricting a continuous local potential. Equation (15), now valid across \(B\), therefore implies

\[
P|_{B\cap V}=i\partial_B\bar\partial_B(q|_B)=0.
\tag{16}
\]

In fact, each member of the pencil has the continuous local potential

\[
q_M=|z|^{2\theta}
\left(M_{11}|h|^2+2M_{12}\operatorname{Re}(h\bar k)+M_{22}|k|^2\right),
\tag{17}
\]

and its restriction vanishes. The conclusion for \(P\) already suffices for the numerical obstruction.

## Global meridian argument

Fix a prime divisor \(B\) contained in \(Z\). Remove the singular locus of \(B\), its intersections with the other divisorial components of \(Z\), and the remaining components of \(Z\). This leaves a connected smooth analytic open subset \(B^\circ\), with a proper analytic complement in \(B\). Meridians based near any two points of \(B^\circ\) are conjugate in \(\pi_1(U)\), so their values under the rank-one character \(\chi\) agree.

If this common value is not \(1\), the local argument applies at every point of \(B^\circ\) and gives \(P|_{B^\circ}=0\). Let \(j:\widetilde B\to B\hookrightarrow X\) be a resolution. Then

\[
(j^*P)^2=0
\quad\text{outside a proper analytic subset of }\widetilde B.
\]

The [restriction lemma](quotient-null-branch-divisor.md#restriction-to-a-divisor) applies: the Bedford–Taylor square has no mass on that analytic exceptional set, and its integral is \(D^2\cdot B\). Consequently \(D^2\cdot B=0\), contradicting (1). Thus

\[
\chi(\gamma_B)=1
\quad\text{for every divisorial meridian of }Z.
\tag{18}
\]

The natural homomorphism \(\pi_1(U)\to\pi_1(X)\) is surjective and its kernel is normally generated by these meridians. Here is the relevant transversality argument. A loop in \(X\) can be moved away from \(Z\). A null-homotopy in \(X\) of a loop in \(U\) can be moved away from all strata of complex codimension at least two and made transverse to the smooth divisor strata. The homotopy disc then meets those divisors in finitely many interior points. Deleting small discs around these points expresses its boundary loop as a product of conjugates of divisorial meridians. This also explains why codimension-two components introduce no additional generators of the kernel.

By (18), the character therefore factors as

\[
\pi_1(U)\longrightarrow\pi_1(X)
\mathbin{\mathop{\longrightarrow}^{\bar\chi}}U(1).
\tag{19}
\]

Since \(\pi_1(X)\) is finite, \(\bar\chi\) has finite image. Let \(p:Y\to X\) be the connected finite étale cover corresponding to \(\ker\bar\chi\). It is smooth and projective, and \(\pi_1(Y)\) is finite. On \(Y\setminus p^{-1}(Z)\), the pulled-back factors become single-valued holomorphic one-forms. The pullback of \(P\) still has continuous local potentials and locally finite trace mass. The \(\theta=0\) case of (9) extends these forms across every generic smooth point of the divisorial part of \(p^{-1}(Z)\). The remaining excluded subset has complex codimension at least two; Hartogs extension of their holomorphic coefficients extends both forms to all of \(Y\).

Finally, finiteness of \(\pi_1(Y)\) and the Hodge decomposition of the smooth projective variety \(Y\) imply

\[
H^1(Y,\mathbf C)=0,
\qquad H^0(Y,\Omega_Y^1)=0.
\]

The extended factors must both vanish, contradicting their generic independence. This proves the theorem.

## Irrational local model

Continuity alone does not prohibit infinite unitary monodromy. Choose any irrational \(0<\theta<1\) and, on \(\Delta_z^*\times\Delta_w\times\Delta_t\), set

\[
a=d(z^\theta),\qquad b=d(z^\theta w).
\tag{20}
\]

Both forms acquire the common phase \(e^{2\pi i\theta}\) around \(z=0\), and

\[
a\wedge b=\theta z^{2\theta-1}\,dz\wedge dw\ne0
\quad(z\ne0).
\]

The full pencil has continuous potentials

\[
u_M=|z|^{2\theta}
\left(M_{11}+2M_{12}\operatorname{Re}w+M_{22}|w|^2\right),
\qquad L(M)=i\partial\bar\partial u_M.
\tag{21}
\]

For positive semidefinite \(M\), this potential is locally a sum of squared absolute values of multivalued holomorphic functions with a common unitary phase, hence is single-valued and plurisubharmonic. It extends continuously across \(z=0\). The trace is integrable because its worst normal coefficient is proportional to \(|z|^{2\theta-2}\), whose transverse integral is finite for \(\theta>0\). Nevertheless,

\[
P=i\partial\bar\partial\bigl(|z|^{2\theta}(1+|w|^2)\bigr),
\qquad P|_{z=0}=0.
\]

Thus irrational branching is a genuine local possibility with continuous potentials and finite trace mass. Its unavoidable collapse on the divisor, combined with (1), is what removes it from the global setting of the theorem.

## Remaining hypothesis

The theorem eliminates holomorphic factorization of the full fixed pencil on an analytic complement, extending the finite-cover conclusion without a rationality or finite-monodromy assumption. The unitary local system is automatic from that factorization. The theorem does not establish such a factorization for the accepted measurable pencil, and it does not show that a measurable degeneration set is analytic. Promoting the measurable common-phase structure to the holomorphic factorization (2) on an analytic complement remains a separate unresolved step.
