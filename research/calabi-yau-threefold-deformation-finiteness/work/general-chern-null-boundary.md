# The Chern-zero boundary and contraction

Date: 2026-10-23. Status: derived contraction criterion and two actual geometric obstructions, with complete arguments below; independent review remains pending. The positive-Chern square-zero theorem is used unchanged. The unrestricted deformation-finiteness problem remains unresolved.

## Result

Every real class in the closed movable cone with zero Chern degree is already nef on the original threefold. A nonzero rational class in this face therefore gives a \(c_2\)-contraction under accepted semiampleness. If it is non-big, this is a fibration; if it is big, it gives the classified birational endpoint. Producing such a rational movable class thus puts the finite-fundamental-group case into the previously established bounded collection.

Two actual examples delimit stronger claims.

* The Klein threefold \(X_7\) has irrational real nef square-zero classes in its Chern-zero face, but that entire face has no nonzero rational nef non-big class. Its rational interior instead gives a birational \(c_2\)-contraction. This rules out a general strategy that seeks a rational fibration class while remaining in the same Chern-zero face. It does not prove that \(X_7\) has no fibration outside that face.
* A smooth Enriques Calabi–Yau quotient has a real nef numerical-dimension-two class \(\alpha\) with \(c_2(X)\alpha>0\) which is not effective as a real divisor. It admits ample integral approximants \(D_j=t_j\alpha+o(1)\) with \(h^0(D_j)/t_j\to\infty\), and even \(h^0(D_j)\ge c t_j^2/\log t_j\) along a subsequence. Thus the square-zero linear-section-growth theorem cannot be extended to numerical dimension two with the same conclusion.

Both examples are individual threefolds, not infinite families of deformation classes. The second is explicitly fibered, while the first already lies in the classified birational \(c_2\)-contraction collection.

## A movable Chern-zero class is nef

**Proposition.** Let \(X\in\mathcal C\), and let \(D\in\overline{\operatorname{Mov}}(X)\) be a real class. If \(c_2(X)D=0\), then \(D\) is nef. Consequently

\[
\overline{\operatorname{Mov}}(X)\cap c_2(X)^\perp
=\operatorname{Nef}(X)\cap c_2(X)^\perp.
\tag{1}
\]

First, the Chern functional is nonnegative on the closed movable cone. For a rational big movable class, the established [directed-flop Chern budget](general-polarization-reduction.md#flop-calculation) ends on a smooth model where its transform is nef and writes its original Chern degree as the final nonnegative degree plus positive flop contributions. Rational big movable classes are dense in the closed movable cone after arbitrarily small ample perturbation, so continuity gives nonnegativity on the entire cone, on every smooth model involved.

Suppose that \(D\) is not nef, and choose a curve \(C\) with \(DC<0\). For an ample class \(A\) and sufficiently small \(\epsilon>0\), the class \(D+\epsilon A\) is big movable and remains negative on \(C\). Choose a nearby rational big movable class \(L\) with

\[
L-D\text{ ample},\qquad LC<0.
\]

Such a choice is possible because ample perturbation places \(D+\epsilon A\) in the interior of the movable cone, and all the displayed strict conditions are open. Take the first flop in an \(L\)-directed sequence. If \(\eta\) is its primitive contracted curve class, then \(L\eta<0\), and ampleness of \(L-D\) implies \(D\eta<0\).

Let \(X'\) be the flopped model and \(D'\) the real strict transform. The Chern transformation law is linear in the divisor class and therefore applies to \(D\):

\[
c_2(X)D-c_2(X')D'
=-2(D\eta)\sum_{d>0}d\,n_d>0,
\tag{2}
\]

where the local multiplicities \(n_d\ge0\) have a nonzero sum for a nontrivial flop. Since \(c_2(X)D=0\), this gives \(c_2(X')D'<0\). But flops preserve the closed movable cone, so \(D'\) is movable and its Chern degree is nonnegative by the first paragraph. This contradiction proves the proposition. \(\square\)

The accompanying [rational movable descent theorem](general-exceptional-selection.md) proves that every integral class in the closed movable cone becomes nef after at most \(\lfloor c_2(X)D/2\rfloor\) directed flops, without a bigness or effectivity hypothesis. For rational classes, clear denominators before applying that integer bound. The proof above additionally treats irrational Chern-zero classes and shows that no flop is needed for them.

For a rational big class \(D\) in (1), ordinary basepoint freeness on a smooth \(K\)-trivial threefold gives a birational contraction

\[
f:X\longrightarrow Y,
\qquad D\sim_{\mathbb Q}f^*A,
\quad A\text{ ample rational},
\quad c_2(X)f^*A=0.
\tag{3}
\]

If it is non-isomorphic, the classification used in [the earlier quotient note](quotient-c2.md#descent-of-a-null-class) applies: its source is one of the Klein and Calabi quotient resolutions in [Oguiso–Sakurai, Theorem (3.4)](https://arxiv.org/pdf/math/9909175). If (3) is an isomorphism, the same source's Theorem (3.3) identifies the abelian-cover case. In particular, for finite fundamental group the isomorphism case is excluded and this is the previously established bounded endpoint. A nonzero rational non-big class in (1) instead yields a fibration by the accepted semiampleness input.

By [Kawamata, Corollary 2.7](https://arxiv.org/pdf/alg-geom/9701006), the movable cone is locally rational polyhedral inside the big cone. Intersecting with the rational supporting hyperplane \(c_2(X)^\perp\), any real big movable Chern-zero point is a convex combination of nearby rational big movable Chern-zero points. Thus a real big point in (1) supplies a rational big point and the actual contraction (3). Bigness is used for this rational-point argument and the birational endpoint, not for the nefness assertion (1). No argument here produces a rational point from an arbitrary non-big real point of that face.

## The Klein quotient

Let \(A_7\) be the Jacobian of the Klein quartic, with its order-seven automorphism \(g\) acting on holomorphic one-forms with eigenvalues \(\zeta_7,\zeta_7^2,\zeta_7^4\). Write

\[
q:A_7\longrightarrow Y_7=A_7/\langle g\rangle,
\qquad p:X_7\longrightarrow Y_7
\tag{4}
\]

for the quotient and its unique crepant resolution. To avoid the overbar ambiguity in the PDF, \(Y_7\) always denotes the singular quotient here, and \(X_7\) the smooth resolution.

The classification in [Oguiso–Sakurai, Theorem (3.4)(1), preprint p. 26](https://arxiv.org/pdf/math/9909175) gives

\[
\rho(X_7)=24,\qquad\rho(Y_7)=3,\qquad\pi_1(X_7)=\{1\},
\tag{5}
\]

and identifies \(p\) as a birational \(c_2\)-contraction. Thus \(X_7\) belongs to the exact smooth strict Calabi–Yau class.

The same source's Lemma (4.2), preprint pp. 33–34, says that **the quotient \(Y_7\)** has no nontrivial contraction. One can also see the relevant obstruction from the order-seven action. A contraction of the quotient lifts, after Stein factorization, to an equivariant quotient of \(A_7\) by an abelian subvariety. An induced positive-dimensional quotient of dimension one or two would have a nontrivial order-seven representation on rational first cohomology. Such a representation has dimension at least \(\varphi(7)=6\), exceeding the dimensions two and four available. A birational contraction of an abelian variety is an isomorphism. This explains why no smaller quotient target occurs.

This statement concerns \(Y_7\). It must not be read as a statement that the smooth resolution \(X_7\) has no fibration.

## The whole Chern-zero face on the resolution

Put

\[
F_7=\operatorname{Nef}(X_7)\cap c_2(X_7)^\perp.
\]

We claim

\[
F_7=p^*\operatorname{Nef}(Y_7).
\tag{6}
\]

First, \(p\) is the maximal \(c_2\)-contraction of \(X_7\). [Oguiso–Sakurai, Lemma-Definition (4.1)](https://arxiv.org/pdf/math/9909175) gives a maximal contraction \(p_0:X_7\to W_0\) through which \(p\) factors. Because \(p\) is birational, \(p_0\) is birational. It is not an isomorphism: the isomorphism case is the abelian-cover case, excluded by \(\pi_1(X_7)=1\). Theorem (3.4) then forces \(p_0\) to be of Klein type, since the other listed sources have Picard numbers \(36,12,4\), rather than \(24\). Thus \(\rho(W_0)=3=\rho(Y_7)\). The factorization \(W_0\to Y_7\) is a projective birational contraction with no Picard-number drop, hence is an isomorphism. Therefore every \(c_2\)-contraction of \(X_7\) factors through \(p\).

Choose an ample rational \(A\) on \(Y_7\) and set \(A_0=p^*A\). For any \(\gamma\in F_7\), the class \(B=A_0+\gamma\) is big, nef and Chern-zero. The nef cone is locally rational polyhedral inside the big cone, by [Kawamata, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006). Intersect with the rational Chern-zero hyperplane. It follows that \(B\) is a convex combination of rational big nef Chern-zero classes \(B_i\), chosen in a sufficiently small big neighborhood.

Each \(B_i\) is semiample by ordinary big basepoint freeness and defines a \(c_2\)-contraction. Maximality of \(p\) makes its morphism factor through \(p\), so \(B_i\in p^*N^1(Y_7)_{\mathbb Q}\). Therefore \(B\), and then \(\gamma=B-A_0\), lies in \(p^*N^1(Y_7)_{\mathbb R}\). If \(p^*\beta\) is nef, lifting a curve of \(Y_7\) to a curve dominating it proves that \(\beta\) is nef. This proves one inclusion in (6).

For the converse, \(c_2(X_7)p^*A=0\) at an ample class \(A\) on \(Y_7\), while this Chern functional is nonnegative on all pullbacks of nef classes. A nonnegative linear functional vanishing at an interior point of a cone vanishes on its entire vector space. Thus \(c_2(X_7)\) annihilates \(p^*N^1(Y_7)_{\mathbb R}\), proving the converse inclusion.

The face identity (6) uses only big rational basepoint freeness and the stated maximal-contraction theorem. It is not obtained by applying semiampleness to an irrational class.

## Real square-zero rays without a rational fibration class in the face

In eigen-coordinates on the universal cover of \(A_7\), a \(g\)-invariant real \((1,1)\)-form has diagonal Hermitian matrix

\[
\operatorname{diag}(a_1,a_2,a_3).
\tag{7}
\]

The three eigencharacters are distinct, so the invariant real \((1,1)\)-space has dimension three. The injective pullback of \(N^1(Y_7)_{\mathbb R}\) also has dimension three by (5); hence it equals this entire diagonal space. On an abelian variety, averaging a Kähler form under translations identifies the ample cone with the positive-definite constant forms, and its closure with the semipositive forms. Nefness is detected by finite pullback. Consequently

\[
q^*\operatorname{Nef}(Y_7)
=\{\operatorname{diag}(a_1,a_2,a_3):a_i\ge0\}.
\tag{8}
\]

Each coordinate axis in (8) is a nonzero nef square-zero real class. Its pullback to \(X_7\) also squares to zero: the square vanishes on the quotient after finite pullback, and the pulled-back class restricts trivially to the exceptional divisors over its isolated singularities. Since the quotient is \(\mathbb Q\)-factorial, pullbacks and exceptional divisors span the divisor space on the resolution. Thus these axes give real classes

\[
\alpha_i\ne0,\qquad\alpha_i\text{ nef},
\qquad\alpha_i^2=0,
\qquad c_2(X_7)\alpha_i=0.
\tag{9}
\]

There is nevertheless no nonzero rational nef non-big class in \(F_7\). Indeed, by accepted semiampleness such a class would give a \(c_2\)-fibration of \(X_7\). It factors through \(p\), giving a nontrivial contraction of \(Y_7\), contrary to Lemma (4.2). In particular, the rays in (9) are irrational. The coordinate orthant in (8) is a real simplicial cone; these coordinates are not a rational basis of the numerical divisor lattice.

The actual Chern-zero face therefore contains real numerical-dimension-one and numerical-dimension-two boundary points, while every nonzero rational point in it is big and gives a birational contraction. Producing a rational point in that face can still solve the boundedness reduction through (3), but it cannot be required to give a lower-dimensional base.

No assertion is made here about fibrations of \(X_7\) with positive Chern degree. Hence this example does not refute the statement that existence of an irrational Chern-zero square-zero ray might force some fibration elsewhere on the threefold.

## A numerical-dimension-two growth obstruction

Let \(T\) be an unnodal complex Enriques surface, let \(\pi:S\to T\) be its K3 cover with free involution \(\sigma\), and let \(E\) be an elliptic curve. Form the free quotient

\[
X=(S\times E)/\langle(\sigma,-1)\rangle.
\tag{10}
\]

It is smooth and projective. The two involutions act by \(-1\) on the holomorphic two-form of \(S\) and the holomorphic one-form of \(E\), respectively, so their product preserves the holomorphic three-form. The invariant parts of \(H^1(\mathcal O_{S\times E})\) and \(H^2(\mathcal O_{S\times E})\) vanish. Thus \(X\in\mathcal C\).

There are morphisms

\[
f:X\to T,
\qquad g:X\to E/\langle-1\rangle\simeq\mathbb P^1,
\qquad L=g^*\mathcal O_{\mathbb P^1}(1).
\tag{11}
\]

The second is a K3 fibration. The standard Enriques lattice is \(\operatorname{Num}(T)\simeq U\oplus E_8(-1)\), and unnodal surfaces exist; see [Dolgachev, A brief introduction to Enriques surfaces, §§3 and 5](https://arxiv.org/pdf/1412.7744). On an unnodal Enriques surface the ample cone is a component of the positive-square cone and the nef cone its closure, as recorded in [Nuer, §12](https://arxiv.org/pdf/1406.0908).

Choose a standard basis \(e,f_0\) of \(U\), with \(e^2=f_0^2=0\), \(ef_0=1\), and a root \(v\in E_8(-1)\), with \(v^2=-2\). Choose the sign of the positive component so that

\[
h=e+2f_0\quad\text{is ample},
\qquad h^2=4,
\qquad hv=0.
\]

Then

\[
\beta=h+\sqrt2\,v
\tag{12}
\]

is a nonzero irrational nef square-zero class on \(T\). Set

\[
\alpha=f^*\beta+L.
\tag{13}
\]

The class is nef, has zero cube, and has numerical dimension two. Its Chern degree is

\[
c_2(X)\alpha=24.
\tag{14}
\]

Indeed, the pullback of \(L\) to \(S\times E\) has elliptic-factor degree two, while the cover has degree two, and \(c_2(S)=24\). The Chern pairing with \(f^*\beta\) vanishes.

The real class \(\alpha\) is not effective. Pulling an alleged effective representative to \(S\times E\) and restricting to \(S\times\{z\}\) for general \(z\) would make \(\pi^*\beta\) an effective real class on a K3 surface. A nef effective real square-zero class on a surface spans a rational ray: its finite prime support lies in its intersection-orthogonal hyperplane, and the rational intersection form on that support has the ray as its radical. This contradicts irrationality of \(\pi^*\beta\).

Now put

\[
m_n=\lfloor\sqrt2\,n\rfloor,
\qquad\varepsilon_n=\sqrt2\,n-m_n,
\qquad A_n=nh+m_nv,
\qquad D_n=f^*A_n+nL.
\tag{15}
\]

We have

\[
A_n^2=4\sqrt2\,n\varepsilon_n-2\varepsilon_n^2>0,
\qquad A_nh=4n>0.
\]

Thus \(A_n\) is ample on \(T\), and \(D_n\) is ample on \(X\): its pullback to \(S\times E\) is the sum of ample classes from both factors. The exact intersection and section formulas are

\[
D_n-n\alpha=-\varepsilon_n f^*v,
\qquad D_n^3=6nA_n^2,
\qquad c_2(X)D_n=24n,
\]

\[
h^0(X,D_n)=\chi(X,D_n)=nA_n^2+2n.
\tag{16}
\]

The last equality uses Kodaira vanishing and Riemann–Roch on the ample integral divisor \(D_n\).

By density of the irrational rotation \(n\sqrt2\bmod1\), choose increasing \(n_k\ge e^k\) with

\[
\frac1{2k}<\varepsilon_{n_k}<\frac1k.
\tag{17}
\]

Then \(D_{n_k}-n_k\alpha\to0\) in absolute numerical error, but (16) gives

\[
\frac{h^0(X,D_{n_k})}{n_k}\longrightarrow\infty,
\qquad
h^0(X,D_{n_k})\ge c\frac{n_k^2}{\log n_k}
\tag{18}
\]

for some \(c>0\). At the same time \(h^0(X,D_{n_k})/n_k^2\to0\). The limiting class remains irrational and noneffective, even though the Chern degree is positive and the approximants are ample with vanishing higher cohomology.

Thus superlinear growth, and even this growth arbitrarily close to quadratic order, does not replace the numerical-dimension-one section theorem. The example already has the fibration \(g\) in (11), so it does not obstruct a theorem producing some different fibration class. It isolates the failure of a conclusion about the particular real numerical-dimension-two limit.

## Remaining route

The general Chern-zero problem now has two distinct targets within the common movable and nef face (1). A nonzero rational non-big point gives a fibration, while a big point supplies a rational big point and the classified birational endpoint. The Klein example shows why the second target is essential and why a rational fibration class cannot always be sought inside the Chern-zero face.

The surface-restriction construction still supplies integral approximants with vanishing second cohomology in the irrational square-zero case. When \(c_2(X)\alpha=0\), however, Riemann–Roch loses the positive linear term that drove the completed theorem. No argument here turns those approximants into a big movable Chern-zero class or a rational nef non-big class. In numerical dimension two, (10)–(18) show that a direct extension based only on superlinear section growth would be false. The existence of some bounded endpoint or some fibration for the unrestricted residual remains unresolved.
