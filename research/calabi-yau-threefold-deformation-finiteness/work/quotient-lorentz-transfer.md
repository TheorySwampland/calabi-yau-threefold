# The Lorentz null face under deformation

Date: 2026-10-12. Status: derived theorem with a complete argument below, pending independent review. This closes the remaining rank-four quotient step when the covering Euler characteristic is nonzero. The zero-Euler reflection case remains explicit.

## Result

Fix a smooth deformation class \(\mathcal D\) of simply connected projective strict Calabi–Yau threefolds with Picard number four. Under parallel transport, write
\[
\Lambda=H^2(Y,\mathbb Z),\qquad
F(v)=v^3,\qquad c(v)=c_2(Y)\cdot v.
\]
Assume the residual form
\[
F=cQ,\qquad
W=\ker c,\qquad q=Q|_W
\quad\text{has signature }(1,2).
\tag{1}
\]
Let \(C\) be the common full very-general nef cone, and put
\[
\Gamma=\operatorname{Aut}(\Lambda,C,F,c).
\tag{2}
\]

**Theorem.** If \(e(Y)\ne0\), all finite free strict Calabi–Yau quotients of all members of \(\mathcal D\) are algebraically bounded.

There is a stronger conclusion in the non-elementary branch. If \(\Gamma\) is not virtually cyclic and \(e(Y)\ne0\), every member \(Y\) admits a nontrivial semiample \(c_2\)-null divisor of numerical dimension two, and every finite free strict quotient of \(Y\) admits a fibration onto a surface.

Together with [the preceding rank-four stabilizer theorem](quotient-rank-four-group.md), this proves the free-quotient boundedness statement for **every fixed simply connected rank-four covering deformation class of nonzero Euler characteristic**.

The deformation-class hypothesis remains fixed throughout. No finiteness of the number of simply connected covering classes is claimed.

## The Lorentz coordinate

Since \(q\) is nondegenerate, completing the square gives a rational splitting
\[
V:=\Lambda_{\mathbb R}=\mathbb R e\oplus W,\qquad
c(e)=1,\qquad
F(t,w)=t\bigl(q(w)+\delta t^2\bigr).
\tag{3}
\]
Every transformation preserving \(F,c\) fixes \(e\) and acts orthogonally on \(W\); its full rational stabilizer is \(O(q)\), as proved in [quotient-rank-four-group.md](quotient-rank-four-group.md#the-nondegenerate-quadratic-case). Let
\[
p:V\longrightarrow W,\qquad p(t,w)=w.
\]

For an ample class \(a=(t,w)\) on a very general member, \(t=c(a)>0\), \(F(a)>0\), and the Hessian has signature \((1,3)\). Its restriction to \(W\) is \(2tq\), of signature \((1,2)\). The remaining Schur complement must be negative:
\[
6\delta t-\frac{2}{t}q(w)<0.
\]
Consequently
\[
q(w)>3\delta t^2,\qquad q(w)>-\delta t^2,
\qquad q(w)>0.
\tag{4}
\]
The last implication holds for every sign of \(\delta\).

The connected ample cone therefore projects into one component \(\mathcal P\) of the positive cone \(q>0\). By closure,
\[
p(C)\subseteq\overline{\mathcal P}.
\tag{5}
\]
Every element of \(\Gamma\) preserves \(\mathcal P\). Its restriction to \(W\) preserves the lattice \(\Lambda\cap W\) and is faithful, so \(\Gamma\) is a discrete subgroup of \(O^+(q)\).

## A full null face

Put
\[
K=C\cap W.
\tag{6}
\]
The new group argument in [quotient-lorentz-group.md](quotient-lorentz-group.md) proves the following dichotomy:
\[
\Gamma\text{ is virtually cyclic}
\quad\text{or}\quad
\operatorname{span}_{\mathbb R}K=W.
\tag{7}
\]

Here is the mechanism in the second branch. A non-elementary discrete Lorentz group contains a hyperbolic element. Its attracting and repelling null eigenrays belong to \(K\), by applying its positive and negative powers to a point of \(\operatorname{int}C\). Their span is a rational Lorentz plane because the two nontrivial eigenvalues satisfy an integral quadratic polynomial. A rational positive combination is therefore a timelike rational point of \(K\).

If the span of its \(\Gamma\)-orbit were a proper subspace of \(W\), its stabilizer would be virtually solvable: a degenerate invariant subspace has an invariant isotropic radical, while a nondegenerate proper invariant subspace splits \(q\) into forms of dimension at most two. Discreteness then makes the subgroup elementary and virtually cyclic. This contradicts the branch under consideration. Thus finitely many rational orbit points span \(W\); their positive sum lies in the interior of \(K\) relative to \(W\).

In particular, the second branch supplies rational timelike points
\[
L\in\operatorname{int}_W K\cap\mathcal P.
\tag{8}
\]
The issue is that \(C\) is the generic cone. The next step moves a point of (8) into the actual nef cone of every special member.

## Mirror finiteness at the null face

**Lemma 1.** The mirrors of all integral reflections in \(\Gamma\) are locally finite on
\[
p^{-1}(\mathcal P)\subset V,
\tag{9}
\]
including its points with \(c=0\).

**Proof.** A reflection \(s\in\Gamma\) fixes \(e\), so its mirror is
\[
H_s=\mathbb R e\oplus\ker(s|_W-1).
\tag{10}
\]
The discrete group \(\Gamma\subset O^+(q)\) acts properly on \(\mathcal P\). One way to see this is to normalize each timelike vector to \(q=1\): this is the hyperbolic plane, whose orthogonal stabilizers are compact and on which its isometry group acts properly. Normalization of a compact subset of \(\mathcal P\) is compact. Alternatively the same statement follows by bounding an orthogonal matrix after the images of a timelike vector stay in a compact set.

If \(H_s\) meets a compact set \(B\subset p^{-1}(\mathcal P)\), then \(s|_W\) fixes a point of the compact set \(p(B)\). Properness permits only finitely many such group elements. This proves local finiteness. \(\square\)

This is stronger, in the present Lorentz setting, than local finiteness only inside \(\operatorname{int}C\). The extension to \(c=0\) is the reason the following boundary argument works.

## Transfer to an actual nef cone

**Lemma 2.** If \(K\) spans \(W\), then for every marked member \(Y\in\mathcal D\),
\[
K_Y:=\operatorname{Nef}(Y)\cap W
\]
also spans \(W\), and its relative interior contains an integral timelike class.

**Proof.** Choose a rational point \(L\) as in (8) avoiding every \(\Gamma\)-reflection mirror. Such a choice is possible: a small closed ball in \(W\) inside \(\operatorname{int}_W K\cap\mathcal P\) meets only finitely many mirrors by Lemma 1, and a finite union of rational proper hyperplanes cannot contain all its rational points.

Choose a convex ball \(B\subset V\) about \(L\) small enough that
\[
p(B)\subset\mathcal P,\qquad
B\cap W\subset K,
\tag{11}
\]
and \(B\) avoids every \(\Gamma\)-reflection mirror. For the last condition first apply local finiteness to a compact neighborhood and then shrink away from its finitely many mirrors.

Choose an actual ample integral class \(A\) on \(Y\). It lies in \(\operatorname{int}C\), because its actual ample cone is open and is contained in \(C\). For a sufficiently small positive rational \(\varepsilon\),
\[
D=L+\varepsilon A\in B\cap\operatorname{int}C.
\tag{12}
\]
Thus \(D\) is ample on a very general member, hence big there.

Let \(W_Y^{\mathrm{sm}}\) be the small Wilson group. [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) gives an element \(w\in W_Y^{\mathrm{sm}}\) such that
\[
wD\in\operatorname{Nef}(Y)\cap\operatorname{Big}(Y).
\tag{13}
\]
The small Wilson group lies in \(\Gamma\), preserving the cubic and Chern form as in [quotient-cone-action.md](quotient-cone-action.md#a-common-cone-for-the-deformation-class).

[Lutz, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS2) expresses the actual nef cone as
\[
\operatorname{Nef}(Y)=
C\cap\bigcap_E\{v:v\cdot\ell_E\ge0\},
\tag{14}
\]
where each boundary hyperplane is a small-Wilson reflection mirror.

For each defining inequality in (14), the function
\[
v\longmapsto (wv)\cdot\ell_E
\]
vanishes on the mirror obtained by conjugating the corresponding reflection by \(w\). This is again a \(\Gamma\)-reflection mirror. It does not meet \(B\), so its sign is constant throughout the convex ball \(B\). At \(D\) its value is strictly positive: it is nonnegative by (13) and cannot be zero because \(D\) avoids that mirror. Thus all these inequalities hold throughout \(wB\).

If \(v\in B\cap W\), (11) gives \(v\in C\); hence \(wv\in C\), and (14) gives
\[
w(B\cap W)\subseteq\operatorname{Nef}(Y)\cap W.
\tag{15}
\]
The left side is a neighborhood of \(wL\) in \(W\). This proves full dimensionality. The point \(wL\) is rational and timelike. Scale it to an integral class. \(\square\)

The proof applies the big-cone folding theorem only to (12), which is big on the generic member. It does not assume that Lutz's stated theorem already covers a nonbig boundary class. The transfer of the boundary neighborhood is the separate sign argument (14)–(15).

## No orthogonal prime divisor

**Lemma 3.** Let \(Y\) be any smooth member with \(K_Y\) spanning \(W\). An integral timelike divisor class
\[
D\in\operatorname{int}_W K_Y
\tag{16}
\]
has numerical dimension two, and no prime divisor \(S\subset Y\) satisfies \(D|_S\equiv0\).

**Proof.** Its cube and Chern degree vanish because \(c(D)=0\). Polarizing (3) gives, for any ample \(H\),
\[
D^2\cdot H=\frac{c(H)}3q(D)>0.
\tag{17}
\]
Thus \(D\) is nef of numerical dimension two.

Suppose \(D|_S\equiv0\). For every \(u\in W\), sufficiently small positive \(\eta\) gives \(D\pm\eta u\in K_Y\). On a resolution of \(S\), their restrictions are nef and sum to a numerically trivial divisor. The nef cone of a projective surface is pointed, so both restrictions are numerically trivial. Consequently
\[
u|_S\equiv0
\quad\text{for every }u\in W.
\tag{18}
\]

Let \(T\) be the symmetric trilinear form with \(F(v)=T(v,v,v)\), and let \(B_Q\) be the bilinear form with \(Q(v)=B_Q(v,v)\). Since \(F=cQ\),
\[
3T(u,S,h)
=c(S)B_Q(u,h)+c(h)B_Q(u,S)
\quad(u\in W).
\tag{19}
\]
The left side vanishes by (18). Taking \(h\in W\) and using nondegeneracy of \(q\) gives \(c(S)=0\). Now \(S\in W\), and taking \(c(h)=1\) gives
\[
B_q(u,S)=0\qquad(u\in W).
\]
Thus the numerical divisor class of \(S\) is zero. This contradicts \(S\cdot H^2>0\) for an effective prime divisor and an ample \(H\). \(\square\)

This argument uses the full-dimensional null face, not an assertion that a rigid nonmovable prime must have \(\chi(\mathcal O_S)=1\) on the original model. That latter assertion can fail after flops; [quotient-lorentz-fibration.md](quotient-lorentz-fibration.md) records the precise failed shortcut.

## Semiampleness and the quotient

Assume \(e(Y)\ne0\). [Liu–Svaldi, *Rational Curves and Strictly nef Divisors on Calabi–Yau Threefolds*, Theorem 1.3 (=Theorem 4.2), printed pp. 1582 and 1592](https://ems.press/content/serial-article-files/26684?nt=1) gives semiampleness of a nef divisor \(D\) of numerical dimension two when
\[
\frac{c_3(Y)}2\ne r-\sum_{j=1}^r g_j,
\tag{20}
\]
where the \(S_j\) are all prime divisors numerically orthogonal to \(D\), and \(g_j\) are the irregularities of their resolutions.

The source's definition includes simple connectedness; it applies to our covering members. Lemma 3 gives \(r=0\), so (20) is exactly the hypothesis \(e(Y)\ne0\). Every member therefore carries a semiample \(D\) satisfying (16)–(17).

Let \(\pi:Y\to X=Y/G\) be any finite free strict Calabi–Yau quotient. Choose a line-bundle lift of \(D\), and form its norm bundle
\[
N=\bigotimes_{g\in G}g^*\mathcal O_Y(D).
\tag{21}
\]
Its canonical permutation linearization descends it to a line bundle \(A\) on \(X\). The tensor factors are nef and semiample, so the same is true of \(N\), and these properties descend through the finite map. For semiampleness, one may choose a section nonvanishing at every point of a finite orbit and multiply all its translates; a suitable power descends and has no base point.

We have \(c(N)=0\), so \(N^3=0\) by (1). All mixed intersections of nef divisors are nonnegative, and (21) includes \(D\), so
\[
N^2\cdot H\ge D^2\cdot H>0
\]
for an ample \(H\). Therefore \(\nu(A)=\nu(N)=2\). A basepoint-free power of \(A\), followed by Stein factorization, gives a fibration from \(X\) onto a surface.

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8), already used in [quotient-c2.md](quotient-c2.md), bounds fibered Calabi–Yau threefolds in this smooth strict scope. This proves the non-elementary branch.

If \(\Gamma\) is virtually cyclic, it has finitely many conjugacy classes of finite subgroups, so the earlier chamber-polarization criterion already gives boundedness of all free quotients. Combining the two branches proves the theorem.

## The zero-Euler residual

When \(e(Y)=0\), Lemmas 1–3 still hold in the non-elementary branch. Every covering member has a rational nef \(c_2\)-null class of numerical dimension two with no orthogonal prime divisors. However (20) becomes the equality \(0=0\), so the cited semiampleness theorem gives no conclusion.

The finite-image classification gives a further exact reduction. For a deck group \(G\), let \(P\subset\Gamma\) be its image on \(H^2\).

* If \(P=1\), the established cohomologically trivial quotient theorem applies.
* If \(P\) is nontrivial and is not generated by one Lorentz reflection, its invariant subspace in \(V\) has dimension two. The quotient has Picard number two, and the fixed-cover rank-two quotient result in [quotient-family.md](quotient-family.md) applies.
* The only remaining image is \(P\simeq C_2\), generated by a reflection on \(W\). Its invariant subspace in \(V\) has dimension three, so the quotient has Picard number three.

The last assertion is about the cohomological image. The original deck group may have a nontrivial kernel on \(H^2\). After quotienting by that kernel, the residual map is a free double cover between strict Calabi–Yau threefolds.

There is no Euler or Lefschetz contradiction in this case. The intermediate cover has Hodge numbers \((4,4)\), and its quotient has \((3,3)\). For the residual involution, the traces on \(H^2,H^4\) are both \(2\), so freeness requires trace \(6\) on the ten-dimensional \(H^3\), which is consistent. Its negative eigenspace on \(H^3\) has dimension two. The more detailed Hodge-lift obstruction is recorded in [quotient-lorentz-hodge.md](quotient-lorentz-hodge.md).

Thus the new theorem closes every nonzero-Euler rank-four covering class. The remaining rank-four quotient problem is confined to the zero-Euler Lorentz case with a cohomological reflection, when neither the existing semiampleness theorem nor finite generic automorphism criterion applies.
