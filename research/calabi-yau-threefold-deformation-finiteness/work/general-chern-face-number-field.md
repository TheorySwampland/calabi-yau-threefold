# The number field of a Chern-zero face

Date: 2026-10-27. Status: a totally real selector, an algebraic field-of-definition restriction, and an exact linear-algebra criterion for rational selection in the smooth prime-free proportional-square branch. The new deductions await independent mathematical review. A field with one real embedding and nonreal conjugates remains possible; neither universal rational selection nor unrestricted deformation finiteness follows.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Write

\[
V_{\mathbb Q}=N^1(X)_{\mathbb Q},\qquad
\ell=c_2(X)\ne0,\qquad
K_0=\ker\ell\subset V_{\mathbb R}.
\tag{NF1}
\]

Here \(\ell\) is regarded as a rational numerical curve functional. Suppose that \(0\ne\alpha\) is nef of numerical dimension two and

\[
\alpha^2=\kappa\ell,\qquad \kappa>0,\qquad \ell(\alpha)=0.
\tag{NF2}
\]

Fix a rational ample class \(H\), and put \(q_H(x,y)=Hxy\).

**Totally real selector.** If the ray of \(\alpha\) has a representative whose coordinates in \(V_{\mathbb Q}\) belong to a totally real number field, then its minimal rational envelope \(W\) satisfies

\[
W^2\subseteq\mathbb R\ell,\qquad W^3=0.
\tag{NF3}
\]

Consequently rational nef Chern-zero classes span \(W\), by the [surface-duality selector](general-smooth-euler-zero-selector.md#rational-selection-and-retained-constraint). This assertion does not assume strict Chern positivity on prime divisors or absence of fully null primes.

For the remaining assertions assume in addition that

\[
\ell(E)>0\qquad\text{for every prime divisor }E\subset X.
\tag{NF4}
\]

Set

\[
F=\operatorname{Nef}(X)\cap K_0,\qquad
U=\operatorname{span}_{\mathbb R}F,\qquad
L_{\mathbb Q}=U\cap V_{\mathbb Q}.
\tag{NF5}
\]

Then:

* The real space \(U\) is defined over a number field \(K_U\subset\mathbb R\). Its minimal field of definition has exactly one real embedding. If \(U\) is not rational, then

    \[
    [K_U:\mathbb Q]=1+2s\ge3.
    \tag{NF6}
    \]

    Writing \(r=\operatorname{codim}_{K_0}U\), the field degree is at most \(2^r\). Thus a no-selector face has \(r\ge2\); at \(r=2\), its minimal definition field is cubic.
* The relative interior of \(F\) contains algebraic points, and indeed contains an algebraic basis of \(U\). Such points may replace \(\alpha\) while retaining every actual original \(\alpha\)-null curve. Algebraic here does not mean rational or totally real.
* There is a nonzero rational nef Chern-zero class if and only if the rational form \(q_H|_{L_{\mathbb Q}}\) is not negative definite, where the zero-dimensional form is regarded as negative definite.
* In the no-selector case, \(L_{\mathbb R}=\operatorname{span}_{\mathbb R}L_{\mathbb Q}\) is negative definite. Rational orthogonal projection away from \(L_{\mathbb R}\) maps \(F\) onto its intersection with \(L_{\mathbb R}^{\perp_{q_H}}\). The resulting cone spans a real subspace containing no nonzero rational vector.

The last projection is an operation on divisor classes. Its directions need not be effective, and no contraction of divisors or change of threefold is asserted.

## A totally real envelope

Rescale \(\alpha\) positively so that its coordinates lie in a totally real field \(K\). Equation (NF2) then has \(\kappa\in K\), since

\[
\kappa=\frac{H\alpha^2}{H\ell}
\]

and \(H\ell>0\). The trilinear intersection form and \(\ell\) are rational. For every embedding \(\sigma:K\hookrightarrow\mathbb R\), the real vector

\[
\alpha_\sigma=\sigma(\alpha)
\]

therefore satisfies

\[
\ell(\alpha_\sigma)=0,\qquad
\alpha_\sigma^2=\sigma(\kappa)\ell.
\tag{NF7}
\]

No nefness, orientation, or positivity of \(\sigma(\kappa)\) is claimed for a conjugate.

The form \(q_\alpha(x,y)=\alpha xy\) is a limit of ample Hodge forms. It has one positive eigenvalue; modulo its radical it is Lorentzian. The vector \(\alpha\) is isotropic and not radical, since \(\alpha^3=0\) and \(\alpha^2H>0\). Its orthogonal hyperplane is precisely \(K_0\), by (NF2). Consequently

\[
q_\alpha|_{K_0}\le0.
\tag{NF8}
\]

Equation (NF7) gives

\[
q_\alpha(\alpha_\sigma,\alpha_\sigma)
=\sigma(\kappa)\ell(\alpha)=0.
\tag{NF9}
\]

A zero-square vector for a negative semidefinite form lies in its radical. Thus

\[
\alpha\alpha_\sigma D=0\quad(D\in K_0),
\qquad
\alpha\alpha_\sigma\in\mathbb R\ell.
\tag{NF10}
\]

The conjugates \(\alpha_\sigma\) span \(W\) over \(\mathbb R\). One way to see this precisely is to write \(\alpha=\sum_j a_jv_j\) in a rational basis \(a_j\) of \(K\), with \(v_j\in V_{\mathbb Q}\). The embedding matrix \((\sigma(a_j))\) is invertible by separability. Therefore the real spans of the \(\alpha_\sigma\) and the \(v_j\) agree. The rational span of the \(v_j\) is the minimal rational envelope of \(\alpha\): a rational functional vanishes at \(\alpha\) exactly when it vanishes on every \(v_j\).

It follows from (NF10) that \(\alpha W\subseteq\mathbb R\ell\). Now fix rational \(D\in K_0\) and rational \(w\in W\). The rational functional

\[
x\longmapsto Dwx
\]

vanishes at \(\alpha\), hence on its minimal rational envelope \(W\). Therefore \(Duv=0\) for every \(u,v\in W\). Rational \(D\) span \(K_0\), so \(W^2\subseteq\mathbb R\ell\). Since \(W\subseteq K_0\), this also gives \(W^3=0\), proving (NF3).

The surface-duality theorem now produces the rational nef span. In particular, it is not necessary to take traces of nef conjugates: the conjugates have not been shown nef, and trace averaging would have no such justification.

## The entire real square fiber

Under (NF4), consider the rational algebraic set

\[
Z(\mathbb R)
=\{v\in K_0:v^2\in\mathbb R\ell\}.
\tag{NF11}
\]

It is defined by the quadratic equations \(Dv^2=0\), where \(D\) runs through a rational basis of \(K_0\). The [real square-fiber theorem](general-square-fiber-rationality.md) gives

\[
\boxed{Z(\mathbb R)=U.}
\tag{NF12}
\]

Here the scalar in \(v^2\in\mathbb R\ell\) may be negative. This is stronger than identifying only the positive, oriented part with the nef face.

For clarity, the geometric step behind (NF12) is short. For \(v\in Z(\mathbb R)\), one has \(q_\alpha(v,v)=0\), so (NF8) implies \(\alpha v\in\mathbb R\ell\). Every product of two vectors in \(\operatorname{span}_{\mathbb R}(\alpha,v)\) is then on the line \(\mathbb R\ell\). For sufficiently small \(\epsilon>0\), both \(\alpha+\epsilon v\) and \(\alpha-\epsilon v\) have positive \(H\)-square and the orientation of \(\alpha\). The [surface-duality lemma](general-smooth-euler-zero-selector.md#a-cone-from-one-dimensional-products) makes them pseudoeffective. Their Chern degree is zero; (NF4) removes their divisorial negative parts, and the smooth movable Chern-zero theorem makes them nef. Hence \(v\in U\). Conversely, products on \(U\) lie on \(\mathbb R\ell\) by the full-face product theorem, giving \(U\subseteq Z(\mathbb R)\).

We also use the previously established cone description

\[
F=\{0\}\cup
\{u\in U:q_H(u,u)\ge0,\ H^2u>0\}.
\tag{NF13}
\]

The restriction of \(q_H\) to \(U\) is Lorentzian. Its positive component has nonempty relative interior, containing \(\alpha\). In particular, \(U\) is not being recovered by assuming an arbitrary real algebraic locus is linear: its linearity is the geometric conclusion (NF12).

## Algebraic definition and its real embedding

Let \(d=\dim_{\mathbb R}U\), and choose rational coordinates on \(V_{\mathbb Q}\). The statement that there exist \(d\) linearly independent vectors satisfying (NF11) is a first-order sentence over \(\mathbb Q\): use the finitely many quadratic equations and a nonzero \(d\times d\) minor. It is true over \(\mathbb R\). The transfer principle for real closed fields makes it true over the real algebraic numbers. This is the usual consequence of [Tarski–Seidenberg quantifier elimination, as stated in Basu, Theorem 2.1](https://www.math.purdue.edu/~sbasu/raag_survey2011_final.pdf#page=4).

Thus \(U\) has a basis with real algebraic coordinates. Put a basis matrix into its unique reduced row-echelon form \(R_U\), and define

\[
K_U=\mathbb Q(\text{entries of }R_U)\subset\mathbb R.
\tag{NF14}
\]

This is a finite extension and the minimal field of definition of \(U\): \(U\) has a basis over a subfield \(k\subset\mathbb R\) exactly when \(R_U\) has all entries in \(k\). Changing the rational ambient basis does not change this minimal field.

Let \(\sigma:K_U\hookrightarrow\mathbb R\) be any real embedding. Because the equations of \(Z\) are rational and vanish identically on the row space of \(R_U\), they also vanish on the row space of \(\sigma(R_U)\). The latter has dimension \(d\), since its pivot minor is one. Equation (NF12) implies

\[
\operatorname{rowspan}_{\mathbb R}\sigma(R_U)
\subseteq Z(\mathbb R)=U.
\]

Equality follows from dimension. The matrix \(\sigma(R_U)\) is still in the same reduced row-echelon form. Uniqueness therefore gives \(\sigma(R_U)=R_U\). Its entries generate \(K_U\), so \(\sigma\) is the identity embedding. There is exactly one real embedding. The number-field identity

\[
[K_U:\mathbb Q]=r_1+2r_2
\]

now gives (NF6) whenever \(K_U\ne\mathbb Q\).

This argument does not assume that \(U_{\mathbb C}\) is an irreducible component of \(Z_{\mathbb C}\), nor that its nonreal conjugate subspaces are disjoint. Those are additional geometric questions.

To obtain an algebraic basis inside the relative interior of \(F\), add the strict rational inequalities

\[
q_H(u_i,u_i)>0,\qquad H^2u_i>0
\tag{NF15}
\]

to the independence sentence above. The open Lorentz cone spans \(U\), so the sentence is true over \(\mathbb R\), and transfer again gives an algebraic solution. Each resulting \(u_i\) is nef by (NF13), has numerical dimension two, and has square a positive multiple of \(\ell\).

Condition (NF4) also excludes every fully \(\alpha\)-null prime, since such a prime would have \(\alpha^2E=0\). The [full-face null-preservation theorem](general-smooth-euler-zero-selector.md#actual-null-curves-throughout-the-full-face) therefore shows that each chosen algebraic class annihilates every original actual \(\alpha\)-null curve. This replaces the original class inside the same geometric face, rather than claiming its original minimal rational envelope is unchanged.

## Rational selection by a quadratic form

Let \(L_{\mathbb R}=\operatorname{span}_{\mathbb R}L_{\mathbb Q}\). Suppose first that \(q_H|_{L_{\mathbb Q}}\) is negative definite. Every nonzero rational vector of \(U\) then has negative \(H\)-square, so (NF13) excludes a nonzero rational point of \(F\).

Conversely suppose the form is not negative definite. If it has a positive direction, openness and density give a rational \(v\in L_{\mathbb Q}\) with \(q_H(v,v)>0\). If it has no positive direction, it is negative semidefinite with a nonzero kernel. Its matrix is rational, so this kernel has a nonzero rational vector \(v\), with \(q_H(v,v)=0\).

For either choice, \(H^2v\ne0\). Indeed, the orthogonal complement of the positive vector \(H\) under the ample Hodge form \(q_H\) is negative definite. A nonzero vector with nonnegative square cannot belong to it. Reverse \(v\) if necessary to make \(H^2v>0\). Equation (NF13) makes \(v\) nef and Chern-zero. This proves the exact criterion

\[
\boxed{
F\cap V_{\mathbb Q}\ne\{0\}
\quad\Longleftrightarrow\quad
q_H|_{L_{\mathbb Q}}\text{ is not negative definite}.
}
\tag{NF16}
\]

As \(\ell\ne0\) is nonnegative on the pseudoeffective cone, any such class is nonbig. The accepted numerical-semiampleness input then supplies a fibration.

The criterion is effective for fixed rational intersection data under the geometric hypotheses. Real algebraic elimination recovers a basis of the linear locus \(Z(\mathbb R)\). From its algebraic row-echelon matrix, membership of a rational vector in \(U\) is a finite rational linear system: expand the entries in a rational basis of their number field and equate coefficients. This computes \(L_{\mathbb Q}\). The signature of its rational Gram matrix decides (NF16). The argument supplies no uniform bound on the underlying intersection data, and does not decide whether arbitrary proposed data are realized by a threefold satisfying (NF4).

## Removing the rational negative subspace

Assume there is no nonzero rational point of \(F\). Choose a rational basis \(e_1,\ldots,e_r\) of \(L_{\mathbb Q}\), and write

\[
M_{ij}=He_ie_j.
\]

By (NF16), \(M\) is negative definite. Define the rational orthogonal projection

\[
T(v)=v-\sum_{i,j=1}^r e_i(M^{-1})_{ij}\,Hve_j.
\tag{NF17}
\]

Because \(L_{\mathbb R}\subset U\), this maps \(U\) onto

\[
U'=U\cap L_{\mathbb R}^{\perp_{q_H}},
\qquad
U=L_{\mathbb R}\mathbin{\perp_{q_H}}U'.
\tag{NF18}
\]

For \(u\in F\setminus\{0\}\), write \(u=l+u'\) according to (NF18). Then

\[
q_H(u',u')=q_H(u,u)-q_H(l,l)\ge0.
\tag{NF19}
\]

The vector \(u'\) is nonzero, because \(L_{\mathbb R}\) contains no nonzero vector of nonnegative square. Orthogonal projection away from a negative definite subspace preserves the chosen future cone. Explicitly, for \(0\le t\le1\) the path \(u-tl\) has nonnegative square and never vanishes; its \(H^2\)-degree therefore never crosses zero, by the same Hodge argument used in (NF16). It follows that \(H^2u'>0\). Thus \(T(u)=u'\) belongs to \(F\). Every vector in \(F\cap U'\) is fixed by \(T\), proving

\[
T(F)=F\cap U'.
\tag{NF20}
\]

If a vector of \(U'\) is rational, it belongs to \(L_{\mathbb Q}\), and orthogonality to the negative definite \(L_{\mathbb R}\) makes it zero. Hence

\[
U'\cap V_{\mathbb Q}=\{0\}.
\tag{NF21}
\]

Also \(T(\alpha)\) has positive square by (NF19), so it remains a nef class of numerical dimension two. The full-face theorem preserves every original actual null curve. This gives a class with rational linear constraints imposed by \(L_{\mathbb Q}\), in a remaining span with no rational direction.

The operation resembles the simultaneous projection of Chern-zero primes, but its basis vectors here are arbitrary rational numerical classes and can all be noneffective. No use of a cone theorem, section ring, or contraction is made.

## The surviving arithmetic obstruction

The previously recorded [norm-cubic model](general-tangent-cubic-selection.md#rank-three-norm-example) has

\[
\theta=\sqrt[3]{2},\qquad
a=(\theta^2,\theta,1),\qquad
F_0(x,y,z)=x^3+2y^3+4z^3-6xyz.
\tag{NF22}
\]

Its real gradient-zero locus is \(\mathbb Ra\). The field of that line is \(\mathbb Q(\theta)\), with one real embedding and one complex-conjugate pair. Its rational part is zero. In the recorded ambient Hodge-signature extension, the square ray is nonzero and rational. Thus this formal example already has precisely the odd-degree, one-real-place structure permitted above. These arithmetic statements do not remove it.

The model supplies no smooth prime-free Calabi–Yau threefold, ample cone, or effective cone. The actual quotient example in the earlier tangent-envelope note has different global Chern-face geometry and does not supply such a realization either. A further geometric argument must exclude the permitted nonreal conjugate configuration, force a nonnegative rational direction in \(L_{\mathbb Q}\), or obtain a fibration by another mechanism.

In particular, transfer to real algebraic points is not transfer to rational points. The distinction is now explicit in the field \(K_U\) and the negative-definiteness test (NF16).

## A degree bound from the critical scheme

The additional geometric result in the [square-fiber note](general-square-fiber-rationality.md) makes \(U_{\mathbb C}\) an actual generically reduced irreducible linear component of \(Z_{\mathbb C}\). Its proof identifies the tangent space at a positive real point with

\[
U=\mathbb R\alpha+\operatorname{rad}q_\alpha
=\operatorname{rad}(q_\alpha|_{K_0}).
\tag{NF23}
\]

Thus the component property is available here, even though it was unnecessary for the earlier field-of-definition argument.

Put \(n=\dim K_0=\rho(X)-1\), \(d=\dim U\), and \(r=n-d\). The Galois orbit of \(U_{\mathbb C}\) has exactly

\[
e=[K_U:\mathbb Q]
\]

distinct linear components: an embedding changes the component exactly when it changes its unique row-echelon matrix. All lie in the rational scheme defined by the critical quadrics in (NF11).

The following elementary degree argument accommodates components of \(Z_{\mathbb C}\) of other dimensions. Work projectively in \(\mathbb P(K_{0,\mathbb C})\). Choose successively \(r\) generic rational linear combinations of the defining quadrics, with independent differentials along the generic point of every one of the \(e\) target components. Such choices exist by smoothness at a generic point of each target component. At each intermediate stage, discard any irreducible component already contained in the full base scheme \(Z_{\mathbb C}\). Every component retained at that stage is cut properly by the next generic quadric, so the sum of its intersection-cycle degrees at most doubles.

No target component is lost by this discarding operation. Before stage \(r\), the local intersection through its generic point is smooth of codimension strictly less than \(r\), by independence of the chosen differentials. If that larger component were contained in \(Z_{\mathbb C}\), the target would not be an irreducible component of \(Z_{\mathbb C}\). At stage \(r\), the local intersection is exactly the target component, with positive multiplicity. Starting from degree one and performing \(r\) proper quadric cuts on the retained cycles therefore gives

\[
\boxed{[K_U:\mathbb Q]\le2^r.}
\tag{NF24}
\]

For \(r=0\), one has \(U=K_0\), which is rational, and the bound is immediate. This argument does not assume that all defining quadrics form a regular sequence or that the full critical scheme is a complete intersection.

If \(F\) has no nonzero rational point, then \(U\) is not rational, so (NF6) and (NF24) imply

\[
3\le [K_U:\mathbb Q]\le2^r,\qquad
[K_U:\mathbb Q]\text{ odd},\qquad
r\ge2.
\tag{NF25}
\]

In particular \(r=2\) forces \([K_U:\mathbb Q]=3\). The square-fiber note gives the stronger geometric classification in that case: after its rational negative radical is removed, the restricted cubic is a ternary norm form. The degree estimate here bounds an arithmetic complexity by the codimension of the face; it does not rule out the cubic norm obstruction or bound \(\rho(X)\) universally.
