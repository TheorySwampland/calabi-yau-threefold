# Coefficient-one core attachment equality

Date: 2026-10-27. Status: new exact full quartic count with arbitrary internal positive attachments, pending separate mathematical review. The only multiplicity assumption is that each positive prime belonging to a minimal Francia core has coefficient one in the fixed divisor. Other positive components, null components, and the minimal cores themselves may have arbitrary permitted nonreduced structure. A general canonical-multidegree line bundle has exactly one simple base point on each core, and a divisor-and-pencil argument bounds the entire multiplication cokernel by those points.

## Result

Use the actual smooth canonical resolution of the minimum-selector source, with

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad
|K|=|M|+Z,\qquad |2K|\text{ free}.
\tag{1}
$$

Let \(F_1,\ldots,F_s\le Z\) be all the minimal Francia cores, and let \(E_i\) be the unique positive prime in \(F_i\). Assume only

$$
\operatorname{coeff}_{E_i}(Z)=1\qquad(1\le i\le s).
\tag{2}
$$

Then

$$
\boxed{
q_4(R)=\dim\mathcal Q(Z)=s,
\qquad
Q_4(R)\xrightarrow{\ \sim\ }
\bigoplus_{i=1}^s\mathcal Q(F_i).
}
\tag{3}
$$

Here \(\mathcal Q(Z)=H^0(Z,4K)/\operatorname{im}\operatorname{Sym}^2H^0(Z,2K)\), and each summand on the right has dimension one. Every higher-section positive component, every intersection with a core or its null configuration, and every remaining fixed multiplicity is retained in (3). In particular \(Z\) need not be reduced, nor a disjoint union of the core blocks.

The [actual adjoint budget](weighted-francia-adjoint-budget.md#result) consequently gives

$$
\boxed{2q_4(R)\le10+V-3r
=10+\frac{2V-c_2(X)H}{4}.}
\tag{4}
$$

Thus \(c_2(X)H\ge2V\) gives \(q_4\le5\) in this scope. No bound on the unresolved Chern deficit is inferred.

## A general nonspecialness variant

We first record the precise generic line-bundle fact used for restriction. Let \(C\) be any effective Cartier curve on a smooth surface, with all multiplicities retained. Fix a multidegree \(d\) such that

$$
\deg(P|_B)\ge p_a(B)-1
\quad\text{for every nonzero subcycle }B\le C
\tag{5}
$$

for a line bundle \(P\) of that multidegree. Then a general line bundle of this class has \(H^1(C,P)=0\).

Here is the dimension argument, including the endpoint \(p_a(B)-1\). If a dual section is nonzero, automatic adjunction gives an annihilator subcycle \(B\le C\) and a generically regular injection

$$
P|_B\hookrightarrow\omega_B.
\tag{6}
$$

Since both sheaves are invertible, its cokernel is a finite Cartier divisor \(\Delta\), with

$$
0\le\delta=\operatorname{length}\Delta
=2p_a(B)-2-\deg(P|_B)
\le p_a(B)-1<h^1(B,\mathcal O_B).
\tag{7}
$$

The class \(P|_B=\omega_B(-\Delta)\) is determined by that divisor. The Hilbert scheme of length \(\delta\) clusters on a surface divisor has dimension at most \(\delta\), while the corresponding Picard component has dimension \(h^1(\mathcal O_B)\). Restriction of Picard classes from \(C\) to \(B\) is surjective. There are finitely many coefficientwise subcycles, so their bad loci cannot fill the Picard component.

The two geometric inputs are [Franciosi, *Adjoint divisors on algebraic curves*, Remark 2.1 and Proposition 2.2, pp. 7–8](https://people.dm.unipi.it/franciosi/lavori/aim02-038.pdf#page=7). The argument is the same Abel-map method as his Theorem 3.1, with the displayed strict dimension comparison (7). The stated endpoint is proved here; it is not quoted as the hypothesis of that theorem. Negative component degrees are allowed in (5).

## General canonical multidegree restricts onto a core

The actual [genus inequality and degree-two exclusion](fixed-cycle-francia-multiplication.md#equality-in-the-aggregate-genus-inequality) give, for every nonzero \(B\le Z\),

$$
p_a(B)\le KB,\qquad
KB\ge2\Longrightarrow p_a(B)\le KB-1,
\tag{8}
$$

and a null subcycle has genus at most zero. Thus a general line bundle \(G\) with the multidegree of \(K|_Z\) is nonspecial by (5).

Fix one minimal core \(F\). For \(0<A\le Z-F\), genus additivity and (8) give

$$
p_a(F+A)=p_a(A)+FA\le1+KA,
\qquad (K-F)A\ge p_a(A)-1.
\tag{9}
$$

The variant (5), applied to \((G-F)|_{Z-F}\), therefore proves

$$
\boxed{H^1(Z-F,G-F)=0,\qquad
H^0(Z,G)\twoheadrightarrow H^0(F,G|_F).}
\tag{10}
$$

These generic conditions can be imposed simultaneously for all cores. The Picard restriction surjection used above makes each pulled-back open condition nonempty.

## The support of the general base scheme

We determine all base points of a general \(G\) as above. If \(x\) is a base point, \(H^1(Z,G)=0\) and duality give a nonzero map \(\mathfrak m_xG\to\omega_Z\). Automatic adjunction factors it generically onto \(\omega_B\) for a subcycle \(B\le Z\). A factor whose support avoids \(x\) is excluded by general nonspecialness on that subcycle. Otherwise it is an injection

$$
\mathfrak m_{x,B}G|_B\hookrightarrow\omega_B,
\qquad
\delta=2p_a(B)-1-KB\ge0.
\tag{11}
$$

If \(KB=0\), then \(p_a(B)\le0\), making \(\delta<0\). If \(KB\ge2\), the strict inequality in (8) gives

$$
\delta+1=2p_a(B)-KB
\le p_a(B)-1<h^1(B,\mathcal O_B).
\tag{12}
$$

The required incidence bound is at most \(\delta+1\); it does not require cancellation of a noninvertible ideal. Write \(\Delta\) for the cokernel cluster in (11), so that \(\mathfrak m_{x,B}G|_B\simeq I_\Delta\omega_B\). If \(x\) is regular on \(B\), its ideal is invertible. Fixed \(x,\Delta\) then determine the line class, and these pairs have dimension at most \(\delta+1\).

If \(x\) is nonregular, put \(\mathcal E_x=\mathcal End_B(\mathfrak m_{x,B})\). This is a finite \(\mathcal O_B\)-algebra, equal to \(\mathcal O_B\) away from \(x\). The curve \(B\) is Gorenstein. Dualizing the ideal sequence at \(x\) gives

$$
0\longrightarrow\mathcal O_B
\longrightarrow\mathcal Hom_B(\mathfrak m_{x,B},\mathcal O_B)
\longrightarrow k_x
\longrightarrow0.
$$

Since \(\mathcal O_B\subseteq\mathcal E_x\subseteq\mathcal Hom_B(\mathfrak m_{x,B},\mathcal O_B)\), the quotient \(\mathcal E_x/\mathcal O_B\) has length at most one. A line bundle \(P\) stabilizing \(\mathfrak m_{x,B}\) pulls back trivially to \(B'_x=\operatorname{Spec}_B\mathcal E_x\): in local line-bundle frames, an isomorphism \(\mathfrak m_{x,B}\otimes P\simeq\mathfrak m_{x,B}\) is given by units of \(\mathcal E_x\), whose transition identities trivialize that pullback. The stabilizer is therefore contained in \(\ker[\operatorname{Pic}(B)\to\operatorname{Pic}(B'_x)]\). The tangent space of this kernel is \(\ker[H^1(\mathcal O_B)\to H^1(\mathcal E_x)]\), of dimension at most one by the preceding length bound. Thus the stabilizer has dimension at most one, and for fixed \(x,\Delta\) the possible line classes form an empty set or a torsor under that stabilizer.

Noninvertibility at \(x\) also forces \(x\in\operatorname{Supp}\Delta\). The incidence of such pairs \((x,\Delta)\) maps finitely to \(\operatorname{Hilb}^{\delta}(B)\), since its fibre is a subset of the finite support of \(\Delta\); equivalently it is contained in the universal finite cluster. Its dimension is at most \(\delta\). Adding the at-most-one-dimensional stabilizer gives the same bound \(\delta+1\). When \(\delta=0\), the nonregular case is empty. Consequently (12) excludes all these supports for a general \(G\), as required in the [general-Picard base-point argument](fixed-cycle-francia-multiplication.md#a-general-canonical-multidegree-is-free-without-an-elliptic-equality-cycle).

The only remaining support is a Francia cycle:

$$
KB=p_a(B)=1,\qquad B^2=-1,\qquad\delta=0.
\tag{13}
$$

Equation (11) is now an isomorphism. Thus \(\mathfrak m_{x,B}\) is invertible, so \(x\) is a regular point of the scheme \(B\), and

$$
G|_B\simeq\omega_B(x).
\tag{14}
$$

Let \(F\) be the unique minimal core contained in \(B\), and write \(B=F+N\), with \(N\) null. If \(N\ne0\), then

$$
0=B^2-F^2=2FN+N^2,
\qquad FN=-N^2/2\ge1.
\tag{15}
$$

Restrict (14) to the full core. Since \(\omega_F\simeq\mathcal O_F\), adjunction gives \(\omega_B|_F=\mathcal O_F(N)\). If \(x\in F\), then it is also a regular point of \(F\), and degrees on \(F\) would give

$$
1=\deg(G|_F)=FN+1,
\tag{16}
$$

contrary to (15). If \(x\notin F\), the same restriction instead forces

$$
G|_F\simeq\mathcal O_F(N).
\tag{17}
$$

This is one fixed Picard class for each of the finitely many nonminimal Francia cycles. Since \(h^1(\mathcal O_F)=1\), a general restriction avoids all these classes. Thus every base point is supported by a minimal core itself, where (14) becomes

$$
\boxed{G|_F\simeq\mathcal O_F(x),\qquad x\text{ a smooth point of }E.}
\tag{18}
$$

The last assertion follows from multidegree: \(G\) has degree one on the unique positive prime \(E\) and zero on every null prime. A regular point on a null component would give the wrong multidegree in (18).

## One simple Cartier point on each core

A general line bundle of this multidegree on \(F\) is \(\mathcal O_F(p)\) for a unique general smooth point \(p\) of \(E\). Indeed the [full-core line-bundle calculation](minimal-elliptic-cycle-image-obstruction.md#the-line-bundle-calculation-with-the-full-curve-retained) gives \(h^0(F,\mathcal O_F(p))=1\). If \(\mathcal O_F(p)\simeq\mathcal O_F(q)\), its two defining sections must be scalar multiples, so \(p=q\). The Abel map from the smooth open part of \(E\) to the one-dimensional Picard component is therefore dominant and contains a nonempty open image.

Choose these points away from all intersections and intrinsic singularities. All sections of \(G\) vanish at \(p_i\), since their restrictions to \(F_i\) are multiples of the unique section of \(\mathcal O_{F_i}(p_i)\). Conversely, (10) lifts that section. Assumption (2) makes \(Z\) itself reduced and smooth near \(p_i\), so its lifted section has a simple zero there. The complete base ideal is exactly

$$
\boxed{
\mathfrak b_G=\mathcal O_Z(-S_G),\qquad
S_G=p_1+\cdots+p_s,\qquad \operatorname{length}S_G=s.
}
\tag{19}
$$

There is no base point elsewhere by the preceding argument. Thus \(G(-S_G)\) is free and has the same complete section space as \(G\). This uses coefficient one only at the core positive primes; it imposes no reducedness on the rest of \(Z\).

## The finite base divisor bounds quadratic multiplication

We give the short multiplication argument on the full curve \(Z\). Put \(L=2K|_Z\). Choose a general line bundle \(H\) of canonical multidegree and set \(G=L\otimes H^{-1}\). The involution on the Picard component lets both satisfy the established generic conditions. In particular

$$
H^1(Z,H)=H^1(Z,G)=0,
\quad B=S_H\text{ has length }s,
\quad F=H(-B)\text{ is free},\quad H^0(F)=H^0(H).
\tag{20}
$$

Choose two sections generating \(F\); independence is unnecessary if it is trivial on a connected component. The pencil sequence tensored by \(L\) is

$$
0\longrightarrow G(B)
\longrightarrow L^{\oplus2}
\longrightarrow FL\longrightarrow0.
\tag{21}
$$

Adding the finite Cartier divisor \(B\) preserves \(H^1(G)=0\). Hence the image of multiplication \(H^0(H)\otimes H^0(L)\to H^0(HL)\) contains \(H^0(HL(-B))\), and its cokernel has dimension at most \(s\).

Choose a section \(\sigma\in H^0(G)\) that is a unit at every generic Artin stalk. It exists because the base scheme is finite. Its zero divisor \(\Delta\) is finite Cartier, and

$$
0\longrightarrow H\xrightarrow{\sigma}L
\longrightarrow L|_\Delta\longrightarrow0
\tag{22}
$$

is onto on global sections by \(H^1(H)=0\). A section of the free line bundle \(L\) can be chosen to be a unit on \(\Delta\). Its products with the sections in (22) fill every restriction of \(L^2\) to \(\Delta\). After subtracting such products, any quadratic target lies in \(\sigma H^0(HL)\). Modulo products \(\sigma H^0(H)H^0(L)\), the only possible cokernel is therefore a quotient of the cokernel bounded just after (21). We obtain

$$
\boxed{\dim\mathcal Q(Z)\le s.}
\tag{23}
$$

The [independent core quotient theorem](francia-block-adjoint-contraction.md#independent-quartic-contributions) gives the opposite inequality and a surjection \(\mathcal Q(Z)\twoheadrightarrow\bigoplus_i\mathcal Q(F_i)\). Equality of dimensions makes it an isomorphism. Finally the [actual fixed-quotient theorem](canonical-quartic-fixed-quotient.md#result) identifies \(Q_4(R)\) with \(\mathcal Q(Z)\), proving (3). The all-core adjoint estimate proves (4).

## The remaining multiplicity boundary

The proof controls all internal attachments in the coefficient-one-core scope. It does not require the fixed scheme away from the chosen points to be reduced or normally generated on each component separately.

If a core positive prime has coefficient greater than one in \(Z\), the same generic-Picard argument still locates the set-theoretic base point on that prime. Its complete base ideal can then be a non-Cartier cluster in a local ring \(\mathbf C[[x,t]]/(t^m)\), so (19) no longer follows. The weighted block theorem computes the expected contribution \(b_i\), and [weighted simultaneous lifting](weighted-francia-section-lifting.md#result) supplies the corresponding independent actual quotient. Controlling the full non-Cartier base ideal, or the remaining twisted multiplication kernel, is the remaining step for arbitrary core multiplicity.
