# A Chern-zero face with transverse Hessian rank three

Date: 2026-10-27. Status: derived cubic-field and normal-form restriction on the actual smooth prime-free proportional-square branch. The argument uses the geometric Hessian equality and the entire real critical-locus theorem established in the companion notes. The new deductions await independent mathematical review. No rational nef selector, actual Calabi–Yau realization of a surviving normal form, or contraction of its rational negative subspace is asserted. Unrestricted deformation finiteness remains unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and suppose \(\alpha\) is nef of numerical dimension two with

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,\qquad c_2(X)\ne0.
\tag{RT1}
\]

Assume every prime divisor has strictly positive Chern degree, and exclude a nonzero rational nef Chern-zero class. Put

\[
\begin{aligned}
V_{\mathbb Q}&=N^1(X)_{\mathbb Q},&
K&=c_2(X)^\perp\subset N^1(X)_{\mathbb R},\\
F&=\operatorname{Nef}(X)\cap K,&
U&=\operatorname{span}_{\mathbb R}F,\qquad d=\dim U.
\end{aligned}
\tag{RT2}
\]

Fix an integral ample \(H\), write \(q_H(v,w)=Hvw\), and let \(f\) be the rational intersection cubic restricted to \(K\). Let

\[
N=\operatorname{rad}(f)
=\{v\in K: vxy=0\text{ for all }x,y\in K\}.
\tag{RT3}
\]

This is the radical of the polarized restricted cubic, not the radical of one Hessian. Suppose its transverse Hessian rank is three:

\[
\operatorname{rank}(q_a|_K)=3
\quad(a\in\operatorname{relint}F).
\tag{RT4}
\]

By the [geometric Hessian equality](general-square-fiber-rationality.md#every-hessian-radical-direction-is-geometric), (RT4) is equivalent to

\[
\rho(X)=d+4.
\tag{RT5}
\]

Then the minimal field of definition \(k\) of \(U\) is a degree-three number field with exactly one real embedding. Moreover,

\[
\boxed{
\dim_{\mathbb Q}(U\cap V_{\mathbb Q})=d-1.
}
\tag{RT6}
\]

The ample Hodge form is negative definite on this rational subspace. Thus every nonzero rational class in \(U\) has negative \(H\)-square and is neither pseudoeffective nor anti-pseudoeffective.

There are exactly two possibilities for the quotient by the intrinsic rational radical \(N\).

| Dimension of the transverse pencil | Dimension of \(N\) | Rational normal form of the quotient cubic |
| --- | --- | --- |
| One | \(d-1\) | \(c\operatorname{Norm}_{k/\mathbb Q}(x)+z^2L(x)+a z^3\) on \(k\oplus\mathbb Q\). |
| Two | \(d-2\) | \(c\operatorname{Norm}_{k/\mathbb Q}(x)+t z^2\) on \(k\oplus\mathbb Q^2\). |

Here \(c\in\mathbb Q^*\), \(a\in\mathbb Q\), and \(L:k\to\mathbb Q\) is a nonzero rational linear functional in the first case. A rational normal form means equivalence under a rational invertible linear change of coordinates. The field variable \(x\) has three rational coordinates.

In the first case, the quotient cubic surface has three conjugate ordinary nodes, exactly one real, and \(N\) is the entire rational part of \(U\). In the second, the rational part of \(U\) contains \(N\) with codimension one. The additional rational direction is the \(t\)-direction; its coupling \(tz^2\) means that it is not in the radical of the full quotient cubic.

The preceding [rank-two classification](general-square-fiber-rationality.md#the-smallest-remaining-codimension) gives a cubic norm with a rational negative vertex when the transverse rank is two. Combining it with (RT6), a residual satisfying

\[
\dim\!\left(U/\operatorname{span}_{\mathbb R}(U\cap V_{\mathbb Q})\right)\ge2
\]

must have transverse Hessian rank at least four, hence \(\rho(X)\ge d+5\). This is a restriction on a surviving residual, not a rational selection theorem.

Neither the argument nor either normal form uses \(c_3(X)=0\); the conclusion therefore applies in particular to the smooth Euler-zero residual.

## The geometric input

The [entire real square-fiber theorem](general-square-fiber-rationality.md#the-entire-real-square-fiber) identifies

\[
\operatorname{Crit}(f)(\mathbb R)
=\{v\in K:v^2\in\mathbb R c_2(X)\}=U.
\tag{RT7}
\]

Indeed, the differential of the restricted cubic vanishes exactly when \(v^2\) annihilates \(K\). Its annihilator is the Chern line. The [full-face description](general-smooth-euler-zero-selector.md#the-whole-prime-free-face) also gives

\[
F=\overline{\mathcal P}_{\alpha,H}(U),
\qquad
uv\in\mathbb R c_2(X)\quad(u,v\in U),
\tag{RT8}
\]

where the first cone is the closed positive Lorentz cone of \(q_H|_U\), oriented by \(\alpha\).

For every \(a\in\operatorname{relint}F\), the geometric Hessian theorem gives

\[
\operatorname{rad}(q_a|_K)=U,
\qquad -q_a\text{ is positive definite on }K/U.
\tag{RT9}
\]

The complexification \(U_{\mathbb C}\) is a smooth linear component of the complex critical locus at its positive real points, by [the polar-fiber argument](general-square-fiber-rationality.md#a-smooth-linear-component-of-the-polar-fiber).

The [field-of-definition theorem](general-chern-face-number-field.md#algebraic-definition-and-its-real-embedding) makes \(U\) algebraic over a number field \(k\subset\mathbb R\), with exactly one real embedding. Under the no-selector assumption \(U\) is not rational: a rational \(U\) would have rational points in its open positive cone. Consequently

\[
[k:\mathbb Q]\text{ is odd and at least three}.
\tag{RT10}
\]

Every Galois conjugate \(V\) of \(U_{\mathbb C}\) lies in \(K_{\mathbb C}\) and satisfies

\[
V^2\subseteq\mathbb C c_2(X).
\tag{RT11}
\]

These are properties of the actual geometric face already established in the cited notes. They are stronger than specifying a rational cubic and a Hodge signature at one point.

## A common eigenplane for the transverse pencil

Choose a real complement \(K=U\oplus Y\), with \(\dim Y=3\). Because every product of two vectors of \(U\) annihilates \(K\), the restricted cubic has the form

\[
f(u,y)=y^{\mathsf T}A(u)y+g(y),
\tag{RT12}
\]

where \(A:U\to\operatorname{Sym}^2(Y^*)\) is linear and \(g\) is cubic. For this real pencil calculation, replace \(f\) by \(-f\) if needed; its critical locus, radical and fields are unchanged, and the final rational scalar absorbs this sign. Whiten one interior form so that, for a chosen \(a\in\operatorname{relint}F\),

\[
A(a)=I_3.
\tag{RT13}
\]

This is a real coordinate choice for the argument; rational coordinate changes are used later for the normal forms.

Take a distinct Galois conjugate \(V\ne U_{\mathbb C}\). For every \(u\in U\), equation (RT11) gives \(q_u|_{V\times V}=0\). Its image in \((K/U)_{\mathbb C}\) is therefore totally isotropic for the complexification of a definite real form. In dimension three such an isotropic subspace has dimension at most one. The image is nonzero because \(V\) and \(U_{\mathbb C}\) have the same dimension. Write it as \(\mathbb Cw\). Thus

\[
\dim(V\cap U_{\mathbb C})=d-1,
\qquad w^{\mathsf T}w=0.
\tag{RT14}
\]

The intersection supplies more information than isotropy alone. If \(u\in V\cap U_{\mathbb C}\) and \(v\in V\) projects to \(w\), then \(u,v\in V\), so \(uv\) annihilates all of \(K\). Evaluating on \(Y\) gives

\[
A(u)w=0.
\tag{RT15}
\]

The linear map \(u\mapsto A(u)w\) has a kernel of codimension at most one, and its value at \(a\) is \(w\ne0\). Hence it has rank exactly one and

\[
A(u)w=\ell(u)w,
\qquad \ell(a)=1,
\qquad
(\ker\ell)_{\mathbb C}=V\cap U_{\mathbb C}.
\tag{RT16}
\]

Initially \(\ell\) is complex linear. For real \(u\), however, \(A(u)\) is real symmetric and hence Hermitian. Therefore

\[
\ell(u)=\frac{w^*A(u)w}{w^*w}\in\mathbb R.
\]

So \(\ell\) is defined over \(\mathbb R\). Write \(w=p+iq\). The isotropy in (RT14) says that \(p,q\) are orthogonal real vectors of the same nonzero length. Both are common eigenvectors with eigenvalue \(\ell(u)\). Symmetry preserves their orthogonal complement as well. In an orthonormal basis,

\[
\boxed{
A(u)=\operatorname{diag}\bigl(\ell(u),\ell(u),\mu(u)\bigr)
}
\tag{RT17}
\]

for another real linear functional \(\mu\), with \(\mu(a)=1\). In particular,

\[
1\le s:=\dim A(U)\le2.
\tag{RT18}
\]

The kernel of this pencil is exactly the intrinsic cubic radical. One inclusion is immediate from (RT12). Conversely, a real vector in \(\operatorname{rad}(f)\) is a real critical vector, hence belongs to \(U\) by (RT7); there its radical condition is precisely \(A(u)=0\). Thus

\[
N=\ker A,
\qquad \dim N=d-s.
\tag{RT19}
\]

Because \(f\) is rational, \(N\) is rational. Only this intrinsic radical is quotiented in the subsequent argument.

## A rational triangle and its derivative

We will use the following elementary fact twice. Let a rational ternary cubic \(F_0\) have three noncollinear singular points forming one Galois orbit of degree three. The line joining any two singular points is a component: restriction to that line has zeros of multiplicity at least two at both points, which exceeds degree three. Consequently

\[
F_0=cL_1L_2L_3,
\tag{RT20}
\]

where the \(L_i\) are the three sides of their triangle.

The correspondence between a node and its opposite side is Galois-equivariant and has the same stabilizers. Thus the field of a node is exactly the field of its opposite side. If this field is \(k\), choose an equation \(L\) for that side over \(k\). Its three conjugates give (RT20), so

\[
F_0=c\operatorname{Norm}_{k/\mathbb Q}(L),
\qquad c\in\mathbb Q^*.
\tag{RT21}
\]

The three coefficients of \(L\) are linearly independent over \(\mathbb Q\). Otherwise a nonzero rational vector would lie on all three sides, contradicting their nonconcurrence. Therefore \(L\) identifies the rational three-dimensional vector space with \(k\), and (RT21) is a cubic field norm in rational coordinates.

There is also a rational derivative isomorphism:

\[
v\longmapsto D_vF_0
\quad\text{from the coordinate space onto the quadrics vanishing at all three nodes}.
\tag{RT22}
\]

Over a splitting field, take \(F_0=cx_1x_2x_3\). Its derivatives span \(x_1x_2,x_1x_3,x_2x_3\), exactly the quadrics vanishing at the three coordinate points. Both spaces and the map in (RT22) are defined over \(\mathbb Q\), so this is an isomorphism over \(\mathbb Q\) as well. It permits removal of a mixed term \(zq_2(x)\) by a rational change \(x\mapsto x+zb\).

## A one-dimensional pencil

Suppose \(s=1\). Then \(N\) has dimension \(d-1\), and the rational quotient \(K/N\) has dimension four. The cubic descends to a rational homogeneous cubic \(\bar f\), with

\[
\operatorname{Crit}(\bar f)(\mathbb R)=U/N.
\tag{RT23}
\]

This equality follows because quotient by a cubic radical preserves the entire critical locus. The real line \(U/N\) gives one real projective singular point \(P\) of the cubic surface. Its transverse Hessian is nondegenerate by (RT9), so \(P\) is an ordinary node. The field of \(P\) is exactly \(k\): the radical is rational and \(U\) is the inverse image of this line. Thus its orbit consists of \([k:\mathbb Q]\) ordinary nodes.

### An ordinary-node bound

A cubic surface has at most four ordinary nodes. For the needed argument, choose one of them as \([1:0:0:0]\) and write

\[
F=x_0Q_2(x_1,x_2,x_3)+C_3(x_1,x_2,x_3).
\tag{RT24}
\]

The conic \(Q_2=0\) is smooth because the node is ordinary. Any other node \([a:b]\) satisfies

\[
Q_2(b)=C_3(b)=0,
\qquad a\nabla Q_2(b)+\nabla C_3(b)=0.
\tag{RT25}
\]

Projection to \([b]\) is injective on these nodes: two different values of \(a\) would make \(\nabla Q_2(b)=0\). Their projected points are nontransverse intersections of the conic and cubic, each of multiplicity at least two. If they have no common component, Bézout gives at most three such points.

If \(Q_2\) divides \(C_3\), then \(F=Q_2(x)(x_0+L(x))\). The quadric cone has only its vertex as an ordinary node. At the intersection of the two components the tangent quadratic is a product of two linear forms, of rank at most two, so no further ordinary node occurs. This proves the bound in all cases relevant here.

Combining the bound with (RT10) gives

\[
[k:\mathbb Q]=3.
\tag{RT26}
\]

There is no fourth ordinary node. The three conjugates form a full Galois orbit; under the bound of four, any sole remaining ordinary node would be Galois-fixed and hence rational. It would give another real critical point, contradicting the unique irrational real point in (RT23).

The three conjugate nodes are noncollinear. If they lay on one line, each of the four quadratic partial derivatives of \(\bar f\) would vanish at three points of that line and hence on the entire line. That would make the nodes nonisolated, contrary to their nondegenerate transverse Hessians.

### The four-variable normal form

The three conjugate nodes span a rational projective plane \(\Pi\). It is not a component of the cubic surface. Indeed, if \(F=LQ\) with \(\Pi=\{L=0\}\), a point of \(\Pi\) is either smooth, when \(Q\ne0\), or has a tangent quadratic of rank at most two, when \(Q=0\). It cannot be any of the ordinary nodes under discussion.

Thus restriction to \(\Pi\) is a nonzero ternary cubic with those three singular points. The triangle argument gives a cubic norm over the same field \(k\). Choose a rational transverse coordinate \(z\); then

\[
\bar f(x,z)
=c\operatorname{Norm}_{k/\mathbb Q}(x)
+zq_2(x)+z^2L(x)+a z^3.
\tag{RT27}
\]

Because the three points are singular on the whole surface, differentiation in the \(z\)-direction shows that \(q_2\) vanishes at all three nodes. Use (RT22) and a rational change \(x\mapsto x+zb\) to remove this mixed term. The change only modifies \(L\) and \(a\) in the higher powers of \(z\). This gives the asserted form

\[
\boxed{
\bar f(x,z)=c\operatorname{Norm}_{k/\mathbb Q}(x)+z^2L(x)+a z^3.
}
\tag{RT28}
\]

Here \(L\ne0\). If it were zero, the transverse Hessian at each node would have a zero \(z\)-direction. More precisely, \(L\) is nonzero at every node; the tangent quadratic splits into the nondegenerate rank-two tangent quadratic of the triangle and the term \(L(P)z^2\).

The actual real critical-locus and Hodge-sign conditions remain imposed on this normal form. The assertion does not say that arbitrary choices of \(L\) and \(a\) satisfy them or occur geometrically.

## A two-dimensional pencil

Suppose \(s=2\), so \(\ell\) and \(\mu\) in (RT17) are independent. Their simultaneous complex isotropic lines are exactly

\[
\mathbb C(1,i,0),
\qquad
\mathbb C(1,-i,0).
\tag{RT29}
\]

Indeed, isotropy for all \(u\) forces \(y_3^2=0\) and \(y_1^2+y_2^2=0\).

There is at most one \(d\)-dimensional linear critical subspace, distinct from \(U_{\mathbb C}\), with either prescribed projected line. To see this, write a vector in its span as \(u+tw\). The tangential derivatives vanish because \(w\) is a common isotropic vector. The normal gradient condition is

\[
2tA(u)w+t^2\nabla g(w)=0.
\tag{RT30}
\]

For \(t\ne0\), this is solvable only when \(\nabla g(w)\) is proportional to \(w\); when solvable, it imposes one uniquely determined equation

\[
\ell(u)=c_wt.
\tag{RT31}
\]

The resulting linear subspace is unique. Consequently there are at most two distinct conjugates besides \(U_{\mathbb C}\). By (RT10), its orbit has exactly three members,

\[
U_{\mathbb C},\quad V,\quad\overline V,
\qquad [k:\mathbb Q]=3.
\tag{RT32}
\]

Their common intersection is

\[
B_{\mathbb C}
=U_{\mathbb C}\cap V\cap\overline V
=(\ker\ell)_{\mathbb C},
\qquad \dim B=d-1.
\tag{RT33}
\]

It is Galois-stable, hence \(B\) is rational. Their span is also rational:

\[
W_{\mathbb C}=U_{\mathbb C}+V+\overline V,
\qquad \dim W=d+2,
\qquad \operatorname{codim}_K W=1.
\tag{RT34}
\]

The two projected lines in (RT29) are independent, which gives the dimension count.

The intrinsic radical \(N=\ker\ell\cap\ker\mu\) has dimension \(d-2\). Quotient by \(N\), retaining bars implicitly below. Then \(K\) has dimension five, \(U,V,\overline V\) have dimension two, and their common rational subspace \(B\) has dimension one.

The polarized cubic vanishes on

\[
B\times W\times K.
\tag{RT35}
\]

For if \(b\in B\) and \(w\) belongs to any of the three conjugate subspaces, then \(b,w\) belong to that same subspace. Their product is a multiple of \(c_2(X)\), which annihilates \(K\); now sum over the three subspaces spanning \(W\).

Thus \(f|_W\) descends to a ternary cubic on \(W/B\). It is nonzero: in the real pencil coordinates its restriction includes \(\ell(u)(y_1^2+y_2^2)\). The images of \(U,V,\overline V\) give three noncollinear singular points. They form a Galois orbit of degree three, so the triangle lemma identifies this cubic with \(c\operatorname{Norm}_{k/\mathbb Q}(x)\).

Choose a rational coordinate \(t\) along \(B\) and a rational coordinate \(z\) transverse to \(W\). Equation (RT35) forces the full cubic to have the form

\[
\bar f(x,t,z)
=c\operatorname{Norm}_{k/\mathbb Q}(x)
+zq_2(x)
+z^2\bigl(L(x)+bt\bigr)+a z^3.
\tag{RT36}
\]

The coefficient \(b\) is nonzero. Otherwise the \(t\)-direction would lie in the radical of the full cubic, contradicting that the intrinsic radical has already been quotiented out.

Again the normal derivative vanishes on each singular component, so \(q_2\) vanishes at the three norm nodes. A rational shift of \(x\) removes \(zq_2\) by (RT22). Rescale and translate \(t\) rationally to absorb the remaining terms multiplied by \(z^2\). The resulting normal form is

\[
\boxed{
\bar f(x,t,z)=c\operatorname{Norm}_{k/\mathbb Q}(x)+tz^2.
}
\tag{RT37}
\]

The rational \(t\)-direction is a vertex of the cubic restricted to \(W=\{z=0\}\), but it is not a vertex of the full cubic (RT37). Removing it as though it were part of \(N\) would change the critical-locus problem.

## The rational part and its geometric meaning

In the first case set \(B=N\); in the second use (RT33). In both cases \(B\subset U\) is rational of dimension \(d-1\). If a rational vector of \(U\) lay outside \(B\), it and a rational basis of \(B\) would make \(U\) rational. The open positive cone would then give a rational nef selector, contrary to the standing assumption. Hence

\[
U\cap V_{\mathbb Q}=B\cap V_{\mathbb Q}.
\tag{RT38}
\]

Its ample Hodge form is negative definite. A positive direction would have nearby rational positive directions in \(B\), one orientation of which lies in \(F\). If there is no positive direction but the form is degenerate, its rational negative-semidefinite matrix has a nonzero rational kernel vector. That vector has square zero; one of its orientations lies in the closed positive cone \(F\), again giving a selector. Both possibilities are excluded.

For a nonzero rational \(D\in B\), the full-face product formula therefore gives

\[
D^2=\frac{HD^2}{Hc_2(X)}\,c_2(X)
\quad\text{with a strictly negative coefficient}.
\tag{RT39}
\]

Neither \(D\) nor \(-D\) is pseudoeffective. In the prime-free branch a pseudoeffective Chern-zero class has no divisorial negative part and is nef by the [real closed-movable theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef), which would contradict \(HD^2<0\).

Thus the rational subspace produced here consists of genuine rational numerical divisor classes, but it supplies no effective exceptional support and no contraction. Orthogonal projection along a rational negative subspace is numerical. The algebraic quotient of the cubic used in this note is justified only for its intrinsic radical \(N\).

The normal forms are necessary restrictions on an actual Calabi–Yau residual satisfying the hypotheses. They do not show that such a residual exists, and they do not exclude it. Transverse rank four permits a different regime with a higher-dimensional complex isotropic projection; the rank-three common-eigenplane argument no longer classifies that regime.
