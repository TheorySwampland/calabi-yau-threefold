# Singular tangent support and the null-divisor locus

Date: 2026-10-28. Status: new deduction at the retained actual ideal-kernel scope, awaiting independent review. This note treats a component on which every first-order source determinant section vanishes, and separates that case from a nonzero pencil. It also records the supporting residual and multiple-support reductions. The smooth integral residual-free branch is handled separately in [source-fixed-tangent-curve.md](source-fixed-tangent-curve.md) and [its genus-two continuation](source-genus-two-surface.md).

## Scope and result

Retain the actual common-point ideal-kernel equivalence and the bounded parameter sector of the [pinned source theorem][source]. In particular, \(X\) and \(Y\) are smooth strict projective Calabi–Yau threefolds, the integral incidence \(\mathcal Z\subset X\times Y\) is locally a complete intersection, and

\[
e:\mathcal Z\longrightarrow Y
\]

is flat with connected reduced nodal curve fibers \(C_y\), generally smooth. The transposed projection is \(p:\mathcal Z\to X\). Its ordinary fibers \(D_z\subset Y\) are generally smooth integral, have numerical class \(\gamma\), and have Hilbert polynomial

\[
P_{D_z}(n)=dn-b,\qquad d=H\gamma\le K,\qquad 1\le b\le49
\tag{S1}
\]

in the fixed bounded family \((Y,H)\). The [all-genus ordinary-chain result](kernel-genus-two-exclusion.md) is used as an input: chains of two ordinary smooth integral members dominate \(Y\times Y\). In particular the established nef-functional bound is

\[
H^2N\le18d^2(N\gamma)
\qquad\text{for every nef real divisor }N.
\tag{S2}
\]

At a noncommon nonflat point \(x\), use the actual decomposition

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1},
\tag{S3}
\]

where \(S\) is the full effective Cartier divisorial fiber, \(C\) the residual locally complete-intersection curve, and \(\lambda=s_S^*\omega_{\mathcal Z/Y}\) is nef on the full \(S\). Set

\[
\mathcal A=T^{-1},\qquad
V=\operatorname{im}\bigl(T_xX\longrightarrow H^0(S,\mathcal A)\bigr).
\tag{S4}
\]

The following new support statement requires no regular section of \(\mathcal A\), no integrality of \(S\), and no proper-intersection condition on \(C\).

**Theorem.** There is a constant \(K_{\mathrm{null}}\), depending only on the bounded parameter family and the finitely many polynomials in (S1), with the following properties.

* All effective prime divisors \(P\subset Y\) satisfying \(P\gamma=0\) are contained in a uniformly bounded proper closed locus. Their reduced union has \(H\)-degree at most \(K_{\mathrm{null}}\).
* If \(P\) is a reduced irreducible component of the actual \(S\) and the restriction \(V|_P\) is identically zero, then \(P\gamma=0\). Consequently the reduced union of all such components has \(H\)-degree at most \(K_{\mathrm{null}}\).

This bounds the embedded reduced support of the components with identically zero first-order tangent system. A further node-gradient calculation bounds their full coefficients when they have no contained residual curve and the remaining support is bounded. For components meeting contained residual curves, the reduced-support conclusion does not by itself bound their coefficients. The separate regular-section theorem below controls the full coefficient of a zero-degree component when the positive-degree part is bounded.

## A uniform locus containing every null prime divisor

The argument in this section only needs a bounded polarized family, finitely many curve Hilbert polynomials, and dominance of ordinary two-step chains. It does not need the curves in the Hilbert boundary to remain irreducible.

Fix \((Y,H,\gamma)\) for the moment. Let \(M\) be the connected component of \(\operatorname{Hilb}^{dn-b}(Y)\) containing the actual ordinary curve family. It is enough to use a connected component rather than to select its three-dimensional irreducible component. The numerical class of a flat curve is constant on a connected Hilbert component: for every line bundle \(F\) on \(Y\), the Euler characteristics of \(\mathcal O_D\) and \(\mathcal O_D\otimes F\) are locally constant, and their difference is \(F[D]\). Thus every curve parameterized by \(M\) has numerical class \(\gamma\).

Let \(T\subset M\) be the open locus of smooth integral curves, and let \(\mathcal C\to T\) be the universal family. Enlarge the actual ordinary family to this whole open locus. The enlargement preserves the class \(\gamma\) and preserves two-step dominance. Form the finite-type chain space

\[
W=\{(t_1,t_2,y,z,w):
y,z\in D_{t_1},\ z,w\in D_{t_2},\ t_1,t_2\in T\}
\tag{S5}
\]

and its endpoint morphism \(f:W\to Y\times Y\), \((t_1,t_2,y,z,w)\mapsto(y,w)\). It is not necessary that \(W\) be proper. Its image \(R\) is constructible by [Chevalley's theorem][chevalley], and dominance gives a dense open

\[
O\subset R\subset Y\times Y.
\]

Put \(Z=(Y\times Y)\setminus O\), with its reduced closed structure, and set

\[
E=\{y\in Y:\{y\}\times Y\subset Z\}.
\tag{S6}
\]

The projection \(Z\to Y\) is proper. Because \(Y\) is integral of dimension three, the condition in (S6) is exactly \(\dim Z_y\ge3\). Hence \(E\) is closed by [upper semicontinuity of the dimension of a proper fiber][dimension]. It is proper, since \(O\) is dense.

Now let \(P\) be an effective prime divisor with \(P\gamma=0\). A smooth integral curve \(D_t\) that meets \(P\) must lie inside \(P\): otherwise the restriction of the canonical section of \(\mathcal O_Y(P)\) has a nonempty effective zero divisor of degree \(P\gamma=0\), which is impossible. Both members of any chain starting in \(P\) therefore remain in \(P\). Consequently

\[
P\times(Y\setminus P)\subset(Y\times Y)\setminus R\subset Z.
\]

Taking closure yields \(P\times Y\subset Z\), and hence

\[
P\subset E.
\tag{S7}
\]

Every such prime is therefore a two-dimensional irreducible component of the proper closed set \(E\). In particular there are only finitely many of them on this fixed \((Y,\gamma)\).

The same enclosure is uniform in the bounded family. Here are the finite-type details needed for that assertion.

* The relative Hilbert schemes for the finitely many polynomials in (S1) are projective of finite type over the supplied bounded base. Their geometric connected components can be selected after a finite stratification and finite covers of the strata. One construction is to split the finitely many generic geometric components over a finite field extension, spread out their open-and-closed closures, apply generic flatness, and repeat on the smaller-dimensional complement. The geometric connectedness of the resulting proper flat pieces persists after shrinking; see [the proper-flat connected-component statement][connected]. This gives finitely many finite-type families containing every relevant \(M\).
* The smooth-integral open \(T\), the chain space \(W\), and the endpoint morphism (S5) are then all defined in finite type. No family of source threefolds, and no bounded inverse Fourier–Mukai generator, has been assumed in making them.
* Work over an integral stratum of this parameter base. If the endpoint map is generically dominant, Chevalley gives a dense open \(O\) of the total relative product contained in its image. Shrink the base so that \(O\) is dense in every product fiber. This last step uses proper fiber-dimension semicontinuity on its closed complement. If the endpoint map is not generically dominant, take the closure of its image and shrink so that its fibers remain proper subsets of the product; that open stratum contains no case to which the ordinary-chain theorem applies. Repeat on the closed complement. Noetherian induction produces finitely many strata with an appropriate \(O\) for every actual case.
* On each retained stratum the relative version of (S6) is closed, has proper fibers, and contains every null prime by the same argument. Its projective fibers have bounded degree: flatten its structure sheaf on a finite stratification, so only finitely many Hilbert polynomials occur. The sum of the degrees of the distinct two-dimensional reduced components is no larger than the degree of the two-dimensional fiber cycle.

Taking the maximum over these finitely many families gives \(K_{\mathrm{null}}\) and proves the first assertion of the theorem. This is a bound in the original \(H\)-frame. It is not an assertion that a fixed rational quotient or a nef cone is uniform across the bounding family.

Only the smooth integral open was used in (S7). Adding a reducible boundary curve could allow one component to lie in \(P\) and another to leave \(P\); the proof deliberately does not add such a curve to the endpoint relation.

## A component with zero tangent system consists of fixed nodes

Let \(P\subset S_{\mathrm{red}}\) be integral and suppose \(V|_P=0\). Locally write the restricted incidence equations at \(x\) as

\[
ha,\quad hb,
\qquad I_C=(a,b),
\tag{S8}
\]

where \(h\) is the equation of the full \(S\). For a source tangent vector \(v\), the determinant section is

\[
k_v=a\,\partial_vg-b\,\partial_vf\pmod h.
\tag{S9}
\]

At the generic point of \(P\), the residual pair \((a,b)\) is not simultaneously zero, because \(C\) has codimension two in \(Y\). Thus the vanishing of every (S9) on \(P\) says that the two source gradients have rank at most one at \((x,y)\) for generic \(y\in P\). The rank condition is closed and extends over all \(P\). Every original curve is reduced nodal, so the rank cannot be zero: \(x\) is a node of \(C_y\) for every \(y\in P\).

This deduction allows singular, reducible, and multiple \(S\), and allows components of \(C\) inside \(S\). It only uses the generic point of the chosen reduced prime in the determinant computation.

## A projective family of fixed nodes cannot sweep the source

**Lemma.** Let \(P\) be an integral projective surface in \(Y\). If \(x\) is a node of every \(C_y\) for \(y\in P\), then

\[
p(e^{-1}(P))\subsetneq X.
\tag{S10}
\]

**Proof.** At each node, the two distinct tangent branches are lines in

\[
\mathbf P(T_xX)\simeq\mathbf P^2.
\]

The rank-one source gradient gives a rank-two tangent plane bundle over \(P\), and the ordinary-node quadratic form on it is everywhere nondegenerate. Its two isotropic lines form a finite étale double cover of \(P\). On that cover the branches are ordered. Resolve the normalization of each component of the cover. We obtain a smooth projective surface \(\widetilde P\) with two morphisms

\[
u,v:\widetilde P\longrightarrow\mathbf P^2,
\qquad u(t)\ne v(t)\text{ for every }t.
\tag{S11}
\]

Put \(a=c_1(u^*\mathcal O(1))\) and \(c=c_1(v^*\mathcal O(1))\). Both are nef. The image of \((u,v)\) avoids the diagonal in \(\mathbf P^2\times\mathbf P^2\), whose codimension-two class pulls back to

\[
a^2+ac+c^2.
\]

Its degree on \(\widetilde P\) is zero. Each summand is nonnegative, hence \((a+c)^2=0\). Since \(\mathcal O(1,1)\) is ample on the product, the image of \((u,v)\) has dimension at most one. Therefore the union \(B_x\subset\mathbf P(T_xX)\) of all branch directions, over every component of the cover, has dimension at most one.

Suppose instead that the proper map \(p:e^{-1}(P)\to X\) were dominant. It would be surjective. Choose a smooth source arc through \(x\) whose tangent direction is outside \(B_x\). A point of the generic fiber of the arc lifts after a finite extension of its function field, and properness extends the lift over the corresponding discrete valuation ring. Write the lifted parameter as \(y(s)\in P\), with limit \(y_0\).

The source incidence equations have zero constant term along all of \(P\). Near \((x,y_0)\), eliminate the equation with nonzero linear source derivative. The remaining equation has zero linear part for every parameter on \(P\), and its quadratic part is the nondegenerate binary form defining the two branches. If the lifted source arc has leading term \(s^m w\), substitution first puts \(w\) in the node tangent plane, and then gives \(q_{y_0}(w)=0\). Its tangent direction is one of the two branches at \(y_0\), contrary to the choice outside \(B_x\). This proves (S10). \(\square\)

For a general ordinary source point \(z\) outside (S10), the transposed curve \(D_z\) is disjoint from \(P\). Hence

\[
\boxed{V|_P=0\quad\Longrightarrow\quad P\gamma=0.}
\tag{S12}
\]

Together with (S7), this proves the second assertion of the theorem. Projectivity of the whole parameter surface and nodality at every parameter are essential in the node-branch lemma; an argument confined to a local parameter chart would not supply the proper lifting step.

## The residual intersection of a passive component

There is an additional actual-kernel constraint on a prime \(P\) satisfying \(V|_P=0\). Write \(E_S=s_S^*(I_{\mathcal Z}/I_{\mathcal Z}^2)\). The rank-one node gradient on \(P\) gives vector-bundle sequences

\[
0\longrightarrow L_0\longrightarrow E_S|_P
\longrightarrow G\longrightarrow0,
\qquad G\hookrightarrow\mathcal O_P^{\oplus3},
\tag{S12a}
\]

where the last map is a line subbundle inclusion. In particular \(G^{-1}\) is globally generated.

The canonical torsion map \(T\to E_S\) has local column \((-b,a)\). After restriction to the integral \(P\), it is generically nonzero and is killed by every source derivative, by (S9). It therefore factors as a nonzero map of line bundles \(T|_P\to L_0\). Let \(D_P\) be its effective Cartier zero divisor. A local generator of \(L_0\) is unimodular in the rank-two \(E_S|_P\), so its two coordinates generate the unit ideal. Consequently the local column factorization shows

\[
(a,b)\mathcal O_P=\mathcal O_P(-D_P),
\qquad D_P=C\cap P
\quad\text{scheme-theoretically}.
\tag{S12b}
\]

Thus \(C\cap P\) is either empty or a pure effective Cartier curve on \(P\). It cannot be a nonempty finite intersection, and it has no isolated intersection points in addition to its Cartier curve. This statement remains valid for a singular or nonnormal reduced \(P\).

Taking determinants in (S12a), and using \(\det E_S=\lambda^{-1}\) and \(T=\mathcal O_S(S)\otimes\lambda^{-1}\), gives the exact line-bundle identity

\[
\boxed{G^{-1}\simeq\mathcal O_P(S+D_P).}
\tag{S12c}
\]

In particular, if \(C\) has no component contained in \(P\), then \(D_P=\varnothing\), and \(\mathcal O_P(S)\) is globally generated and nef. This includes every passive component of a residual-free fiber.

**Conditional coefficient bound.** Write \(S=P_{\mathrm{pass}}+B\), where \(P_{\mathrm{pass}}\) includes full multiplicities of passive components that have no contained residual component. Suppose all remaining divisors \(B\) are bounded in the original frame. Choose a uniform \(q>0\) with \(qH-B\) ample. By (S12c), \(P_{\mathrm{pass}}+qH=S+(qH-B)\) is nef on curves in \(P_{\mathrm{pass}}\), and effectivity handles all other curves. Equation (S12) gives \(P_{\mathrm{pass}}\gamma=0\). Hence

\[
H^2P_{\mathrm{pass}}+qH^3\le18qd^3.
\tag{S12d}
\]

This bounds all these coefficients without assuming a regular section on the full \(S\). When \(D_P\ne\varnothing\), the generated line in (S12c) includes the residual correction. A bound for the degree or line bundle of \(D_P\) has not been established here. In particular, without a regular tangent section the identity \(HC\le K\) from (S13) is unavailable; it cannot be inserted into (S12b) by assertion.

## The regular-section reduction keeps multiplicity

The companion [multiple-support note](source-multiple-tangent.md) proves a complementary statement. Assume explicitly that \(V\) is nonzero on every reduced component of \(S\), so a general \(k_v\) is a nonzerodivisor on the full Cartier \(S\). Let \(A\subset S\) be its Cartier zero curve, write \(S=\sum m_iP_i\), and put

\[
d_i=H|_{P_i}\,c_1(\mathcal A|_{P_i})\ge0.
\]

The [actual excess-fiber calculation](source-excess-fiber.md) gives the cycle and polynomial identities

\[
\gamma=[A]+[C],\qquad
\sum_i m_id_i=HA\le K,\qquad
-b\le\chi(\mathcal O_A)\le0.
\tag{S13}
\]

Write \(S=P_0+B\), where \(P_0\) includes, with their full multiplicities, precisely the components with \(d_i=0\), and \(B\) includes the components with \(d_i>0\). On a zero-degree reduced component the regular section is nowhere zero; it follows that \(A\) and \(C\) are both disjoint from that component. The assertion for \(C\) uses the actual local equation \(k_v\in I_C\), not the curve degree alone. Consequently

\[
P_i\gamma=0,\qquad
\mathcal A|_{P_i}\simeq\mathcal O_{P_i},\qquad
\mathcal O_{P_i}(S)\simeq\lambda|_{P_i}\text{ is nef}
\quad(d_i=0).
\tag{S14}
\]

If the positive-degree part \(B\) is bounded, choose a uniform positive integer \(q\) with \(qH-B\) ample. For a curve in \(P_0\), the divisor \(P_0+qH=S+(qH-B)\) has nonnegative degree by (S14). For a curve outside \(P_0\), use effectivity of \(P_0\). Therefore \(P_0+qH\) is nef on \(Y\), while \(P_0\gamma=0\). Applying (S2) gives

\[
\boxed{H^2P_0+qH^3\le18qd^3.}
\tag{S15}
\]

Thus boundedness of \(B\) bounds the full \(S\), including every coefficient of the zero-degree part. Since each positive integer \(d_i\) is at least one, the positive-degree multiplicities already have total at most \(K\). It is enough to bound the reduced positive-degree supports. For a component on which the tangent map has two-dimensional image, the existing componentwise Hodge argument supplies \(H^2P_i\le d_i^2\).

The regular-section hypothesis is not met when \(V|_P=0\). Equation (S12) supplies a reduced-support bound in that separate case, but does not give \(\mathcal A|_P\simeq\mathcal O_P\). Its coefficient bound when no residual component is contained in \(P\) comes instead from (S12a)–(S12d); when there is a contained residual component, that proof retains the correction \(D_P\).

## Residual and conductor correction

The companion [conductor note](source-conductor-tangent.md) supplies a distinct integral-support reduction. Let \(S\) be integral, possibly singular or nonnormal, and assume a nonzero tangent section exists. Put \(B_A=\mathcal O_S(A)\), \(b_A=-\chi(\mathcal O_A)\), and \(\mathcal R=I_C\otimes\mathcal O_S\). For arbitrary residual \(C\), including contained components, the complete derived-duality calculation gives

\[
\operatorname{Ext}^j_Y(I_C(-S),i_*\mathcal O_S(-A))
\simeq H^{2-j}(S,\mathcal R\otimes B_A)^*.
\tag{S16}
\]

Actual simplicity and the extension-family embedding in the at-most-one-dimensional nonflat locus imply

\[
h^2(S,\mathcal R\otimes B_A)=0,\qquad
r=h^1(S,\mathcal R\otimes B_A)\in\{1,2\}.
\]

Writing \(s_{\mathcal R}=h^0(S,\mathcal R\otimes B_A)\), the exact Euler and curve-pairing identities are

\[
\chi(\mathcal O_S)=b_A+SC+s_{\mathcal R}-r-A^2,
\qquad
S\gamma=2b_A-A^2+SC.
\tag{S17}
\]

If no residual component lies in \(S\), then \(SC=\ell\) is the length of the finite intersection. Outside the already-bounded case where the complete \(|B_A|\) has two-dimensional image, the extension budget gives \(\ell\le K+2\), improved to \(K+1\) when the actual tangent space has dimension at least two. If moreover \(C\ne\varnothing\) and \(b_A>0\), every support with \(A^2\le0\) is movable; the square-zero branch satisfies

\[
H^2S\le18K^2(2b+K+1).
\tag{S18}
\]

The positive-square branch satisfies \(H^2S\le K^2\). In this stated sector, an unbounded sequence is reduced to \(A^2\to-\infty\). For contained residual components, (S16)–(S17) still hold, but the excess sheaf prevents replacing \(SC\) by a finite intersection length. The conductor note records the normalization correction explicitly; a ruled resolution does not imply \(p_g(S)=0\).

For nonintegral \(S\), the multiple-support note replaces the incorrect bound \(\dim\operatorname{Ext}^1\le2\) by the actual module statement. If \(R=H^0(\mathcal O_S)\), \(E=\operatorname{Ext}^1(I_C(-S),i_*T)\), and \(e\in E\) is the actual extension class, simplicity makes \(R\to E\), \(a\mapsto ae\), injective, and

\[
0\le\dim E-\dim R\le1.
\tag{S19}
\]

This retains nilpotent endomorphisms and the full multiplicity of \(S\). Replacing \(R\) by \(\mathbf C\) on a nonreduced support would discard part of the actual orthogonality constraint.

## Remaining boundary

The new reductions separate three concrete questions.

* With a regular first-order tangent section, only reduced positive-degree supports with tangent image of dimension at most one need a new degree estimate. Once those reduced supports are bounded, (S15) bounds every additional zero-degree component and its full multiplicity, for arbitrary residual intersection.
* Without a regular first-order section, each component on which the whole system vanishes lies in the bounded reduced null-divisor locus of (S12). If there is no contained residual component and the remaining part is bounded, (S12d) bounds its multiplicity too. For a passive component with contained residual curve, the unresolved term is the explicit Cartier correction \(D_P=C\cap P\) in (S12c), together with its interaction with the active part.
* For integral singular support with nonempty proper residual curve and positive \(b_A\), the residual length is bounded and square-zero supports are bounded; the remaining numerical obstruction is negative \(A^2\). With contained residual curves or \(b_A=0\), the retained excess term in (S17) is an additional issue.

A local nodal model explains why no order bound follows from the local node condition alone, before using the global nef-functional constraint in (S12d). With source coordinates \((u,v,w)\), target normal coordinate \(h\), and two further target coordinates, the equations

\[
u=h,\qquad vw=h^k,\qquad k\ge2
\tag{S20}
\]

give smooth curve fibers for \(h\ne0\) and a node for \(h=0\). At the source origin the transposed fiber has divisorial equation \(h=0\), while every first-order determinant section vanishes on it. The total hypersurface \(vw=h^k\) is a normal local complete intersection, and \(k\) is arbitrary. This is a local contact model only. It is not a compact ideal-kernel equivalence, and is not offered as a counterexample to the actual orthogonality or finiteness question. Its role is to identify the higher-order parameter contact that still needs an actual global or derived constraint.

All common-point objects are already bounded by the all-genus shared-curve theorem. Together with the [full-support degree completion criterion](point-object-moduli.md), the present results therefore narrow the noncommon source obstruction. They do not yet prove boundedness of every actual source point object or solve the original finiteness problem.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[chevalley]: https://stacks.math.columbia.edu/tag/054K
[dimension]: https://stacks.math.columbia.edu/tag/0D4I
[connected]: https://stacks.math.columbia.edu/tag/0BUI
