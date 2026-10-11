# Solvable stabilizers and finite quotients

Date: 2026-10-12. Status: proved sufficient conditions, including an application to the full Schoen covering deformation class. The determinant cone example below is numerical; no strict Calabi–Yau realization of that example is asserted.

## The criterion

For a fixed simply connected strict Calabi–Yau threefold deformation class, retain the notation

\[
\Lambda=H^2(Y,\mathbf Z),\quad V=\Lambda_{\mathbf Q},\quad F(D)=D^3,\quad c(D)=c_2(Y)D,
\]

and let \(C\) be its transported very-general nef cone. Define

\[
H=\operatorname{Stab}_{\operatorname{GL}(V)}(F,c),\qquad
\Gamma=H(\mathbf Q)\cap\operatorname{GL}(\Lambda)\cap\operatorname{Aut}(C).
\tag{1}
\]

**Theorem.** Suppose either of the following equivalent solvability tests holds:

* The algebraic identity component \(H^\circ\) is solvable.
* Its rational Lie algebra \(\mathfrak h\) is solvable.

Then \(\Gamma\) is virtually polycyclic and has finitely many \(\Gamma\)-conjugacy classes of finite subgroups. Consequently all finite free strict Calabi–Yau quotients of members of the covering deformation class are algebraically bounded.

More generally, the same conclusion holds if the Killing form of

\[
\mathfrak s_{\mathbf R}
=\bigl(\mathfrak h/\operatorname{rad}(\mathfrak h)\bigr)\otimes_{\mathbf Q}\mathbf R
\tag{2}
\]

is negative definite. The zero-dimensional quotient is allowed. This is the condition that the semisimple quotient is of compact real type.

The geometric implication is precisely the chamber-folding finite-conjugacy criterion in [quotient-cone-action.md](quotient-cone-action.md) and [quotient-cone-criterion.md](quotient-cone-criterion.md). The group-theoretic argument below supplies finite conjugacy **inside the cone stabilizer itself**. It does not require that this subgroup be arithmetic, finitely generated a priori, or of finite index in the full integral stabilizer.

## The integral group argument

If \(H^\circ\) is solvable, then

\[
\Gamma_0=\Gamma\cap H^\circ
\]

is a solvable subgroup of \(\operatorname{GL}(\Lambda)\) of finite index in \(\Gamma\). Every solvable subgroup of \(\operatorname{GL}_r(\mathbf Z)\) is polycyclic. This is [Mal’cev, *On certain classes of infinite solvable groups*, Theorem 2, original pp. 572–573](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=rus&paperid=5675&what=fullt), Mat. Sb. 28(70):3 (1951), 567–588; English translation, Amer. Math. Soc. Transl. (2) 2 (1956), 1–21. The original theorem is stated for solvable automorphism groups of finitely generated abelian groups. A modern explicit restatement is [Bustamante–Krannich–Kupers, Lemma 1.8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11315762/).

Thus no separate assertion about finite generation of an arithmetic subgroup is needed. In particular, taking an arbitrary subgroup that additionally preserves a cone causes no difficulty in this solvable case.

### Finite subgroup conjugacy

Here is a proof that every virtually polycyclic group \(E\) has only finitely many conjugacy classes of **finite subgroups**, rather than merely finite-order elements.

First consider an extension

\[
1\longrightarrow A\longrightarrow E\xrightarrow{\pi} Q_0\longrightarrow1
\tag{3}
\]

with \(A\) finitely generated abelian, and assume the result for \(Q_0\). For a finite subgroup \(P\le E\), conjugate its image to one of finitely many representative finite subgroups \(Q\le Q_0\). Also

\[
B=P\cap A\le\operatorname{Tor}(A),
\]

so there are only finitely many choices for \(B\). Fix \(Q,B\), and put \(E_Q=\pi^{-1}(Q)\). If such a \(P\) exists, then \(E_Q=AP\), hence \(B\) is normal in \(E_Q\). The quotient \(P/B\) is a complement to \(A/B\) in \(E_Q/B\). Conversely, the inverse image of each such complement is a finite subgroup with the prescribed image and intersection.

Once one complement is chosen, its conjugacy classes under \(A/B\) are classified by

\[
H^1(Q,A/B).
\]

This group is finitely generated because its cocycles form a subgroup of the finitely generated abelian group \((A/B)^{|Q|}\). It is annihilated by \(|Q|\): if \(f\) is a cocycle and \(S=\sum_{h\in Q}f(h)\), then

\[
|Q|f(g)=S-gS.
\]

Therefore \(H^1(Q,A/B)\) is finite. This proves that finite-subgroup conjugacy finiteness passes through (3).

Now choose a normal polycyclic subgroup \(P_0\triangleleft E\) of finite index, by taking the core of any polycyclic finite-index subgroup. Induct on its derived length. If the length is zero, \(E\) is finite. Otherwise take the last nonzero derived subgroup of \(P_0\): it is characteristic in \(P_0\), normal in \(E\), and finitely generated abelian. Apply the extension argument and the induction hypothesis. This proves the claim.

## Compact semisimple quotient

Write \(\mathfrak r=\operatorname{rad}(\mathfrak h)\) and \(\mathfrak s=\mathfrak h/\mathfrak r\). Conjugation by \(\Gamma\subset\operatorname{GL}(\Lambda)\) preserves the integral Lie lattice

\[
M=\mathfrak h\cap\operatorname{End}(\Lambda)
\]

and its saturated subgroup \(N=M\cap\mathfrak r\). Thus \(M/N\) is a full free lattice in \(\mathfrak s\), preserved by \(\Gamma\). Lie algebra automorphisms preserve the Killing form. If its negative is positive definite on \(\mathfrak s_{\mathbf R}\), the image of \(\Gamma\) lies in

\[
\operatorname{GL}(M/N)\cap O(-B_{\mathfrak s}),
\]

which is finite: an integral lattice has only finitely many vectors of bounded length, so the possible images of a basis are finite.

Let \(K\) be the algebraic kernel of the conjugation action \(H\to\operatorname{Aut}(\mathfrak s)\). Its differential is the adjoint action of \(\mathfrak h\) on \(\mathfrak h/\mathfrak r\). Since a semisimple Lie algebra is centerless,

\[
\operatorname{Lie}(K)=\mathfrak r.
\]

Hence \(K^\circ\) is solvable. The preceding integral argument makes \(\Gamma\cap K\) virtually polycyclic. Its index in \(\Gamma\) is finite by the positive-definite lattice argument. Thus \(\Gamma\) is virtually polycyclic and the theorem follows.

This proof avoids any assertion that the image of an arithmetic group under an arbitrary projection is discrete.

## A finite coefficient test

In a rational basis of \(V\), solve the linear system for \(A\in\operatorname{Mat}_r(\mathbf Q)\)

\[
\sum_i (Ax)_i\frac{\partial F}{\partial x_i}=0,
\qquad cA=0.
\tag{4}
\]

The first equality is coefficientwise in the degree-three monomials. Its solution space is exactly \(\mathfrak h\). Starting with a rational basis \(\mathcal B_0\), repeatedly replace its span by the span of all matrix commutators of basis elements:

\[
\mathfrak h^{(0)}=\mathfrak h,\qquad
\mathfrak h^{(j+1)}=[\mathfrak h^{(j)},\mathfrak h^{(j)}].
\tag{5}
\]

If the series reaches zero, the solvable criterion applies. If a nonzero dimension repeats, the descending series has stabilized and the Lie algebra is not solvable. This is an exact rational linear-algebra test. In particular, \(\dim\mathfrak h\le2\) is sufficient, and the earlier zero-dimensional stabilizer test is a special case.

The equivalence with solvability of \(H^\circ\) holds in characteristic zero. One direct argument is Lie’s theorem: a solvable \(\mathfrak h_{\mathbf C}\) preserves a complete flag. The stabilizer of that flag intersects \(H^\circ\) in a subgroup with the same Lie algebra and dimension, hence contains \(H^\circ\). Thus \(H^\circ\) is triangularizable and solvable.

The compact extension is also decidable from the same structure constants. The solvable radical can be computed as

\[
\mathfrak r=[\mathfrak h,\mathfrak h]^{\perp_{B_{\mathfrak h}}}.
\tag{6}
\]

After forming the quotient, compute its adjoint matrices and its own Killing form, then test negative definiteness over \(\mathbf Q\). Formula (6) is the characteristic-zero radical algorithm, also documented in the [Maplesoft `LieAlgebras[Radical]` reference](https://www.maplesoft.com/support/help/Maple/view.aspx?path=DifferentialGeometry%2FLieAlgebras%2FRadical), citing Fulton–Harris, Proposition C.22, p. 484. One must recompute the Killing form on the quotient; the Killing form on \(\mathfrak h\) is not in general a form descending to that quotient.

## A singular cubic outside polyhedral type

Take \(\Lambda=\operatorname{Sym}_3(\mathbf Z)\), with coordinates

\[
X=\begin{pmatrix}x&u&v\\u&y&w\\v&w&z\end{pmatrix},\qquad
F(X)=6\det X,\qquad c(X)=12(x+y),
\tag{7}
\]

and let \(C\) be the positive semidefinite cone. This is a numerical example, not an asserted strict Calabi–Yau intersection form. It nevertheless satisfies the relevant elementary numerical conditions:

* \(F>0\) on \(\operatorname{int}C\), and the Hessian there has signature \((1,5)\).
* \(c\ge0\) on \(C\), with nonzero null face \(\mathbf R_{\ge0}E_{33}\).
* \(F(D)/6+c(D)/12=\det D+x+y\) is integral on \(\Lambda\).
* The cubic hypersurface is singular along its rank-one matrices.

Solving (4) gives the span of the following three linear operators, with coordinates ordered as \((x,y,z,u,v,w)\):

\[
\begin{aligned}
R(X)&=(-2u,2u,0,x-y,-w,v),\\
P(X)&=(0,0,2v,0,x,u),\\
Q(X)&=(0,0,2w,0,u,y).
\end{aligned}
\]

The derived dimensions are \(3,2,0\), with \([\mathfrak h,\mathfrak h]=\langle P,Q\rangle\). The exact coefficient calculation is reproduced in [quotient-solvable.py](quotient-solvable.py). The Hessian of \(F\) at the identity has eigenvalues \(12,-6,-6,-12,-12,-12\); congruence transformations give the same signature throughout the positive definite cone.

This integral cone group is infinite. For any \(a,b\in\mathbf Z\), congruence by

\[
g_{a,b}=\begin{pmatrix}1&0&0\\0&1&0\\a&b&1\end{pmatrix}
\]

preserves \(\Lambda,F,c,C\). These transformations form a copy of \(\mathbf Z^2\).

Nevertheless \((C,\Gamma)\) is **not of polyhedral type**. Indeed, every \(\gamma\in\Gamma\) fixes the primitive null vector \(E_{33}\). Differentiating \(F\) in that direction shows that it preserves

\[
q=xy-u^2.
\]

The radical of this quadratic form is \(\{x=y=u=0\}\). On the integral quotient with coordinates \((x,y,u)\), \(\Gamma\) preserves both \(q\) and \(x+y\), hence the positive definite form

\[
(x+y)^2-2q=x^2+y^2+2u^2.
\]

Its quotient action is therefore finite. The projection of \(C\) to this quotient is the nonpolyhedral cone \(\operatorname{Sym}_2(\mathbf R)_{\ge0}\). If a rational polyhedral \(\Pi\subset C^+\) had \(\Gamma\Pi\supset\operatorname{int}C\), finitely many translates of its polyhedral projection would cover all positive definite \(2\times2\) matrices. Taking closures and the convex conical hull would make the entire positive semidefinite \(2\times2\) cone polyhedral, a contradiction.

Thus the solvable criterion is strictly weaker than polyhedral type for numerical cone data of this kind. It allows both a nonzero null face and an infinite cone group.

## An actual Schoen deformation class

The compact semisimple extension also applies to an actual high-rank covering family. Let

\[
Y=S_1\times_{\mathbf P^1}S_2
\]

be the smooth generic Schoen fiber product of rational elliptic surfaces with sections and disjoint sets of critical values. Its integral Picard group is

\[
\operatorname{Pic}(Y)=
\frac{\operatorname{Pic}(S_1)\oplus\operatorname{Pic}(S_2)}
{\mathbf Z(f_1,-f_2)},
\]

and \(h^{1,1}=h^{2,1}=19\). See [Hosono–Saito–Stienstra, Lemma 2.1(4), equation (4), p. 5](https://arxiv.org/pdf/alg-geom/9709027#page=5).

Choose sections \(s_i\). Each surface lattice decomposes as \(\langle s_i,f_i\rangle\oplus E_8(-1)\), with \(s_i^2=-1\), \(s_if_i=1\). Write

\[
D_1=a s_1+b_1f_1+u,\qquad D_2=b s_2+b_2f_2+v,
\]

where \(q(u)=-u^2\) and \(q(v)=-v^2\) are positive definite \(E_8\) forms. For \(t=b_1+b_2\), projection formula gives

\[
F=3\bigl(D_1^2(D_2f_2)+(D_1f_1)D_2^2\bigr)
=6abt-3a^2b-3ab^2-3bq(u)-3aq(v).
\]

The Chern form is

\[
c=12(a+b).
\]

For example, [Donagi–Ovrut–Pantev–Waldram, *Standard-model bundles*, p. 25](https://arxiv.org/pdf/math/0008010#page=25) records the corresponding second Chern class. It also follows by adjunction: \(Y\) is the anticanonical divisor of class \(f_1+f_2\) in \(S_1\times S_2\); the cross term \(f_1f_2\) restricts to zero, leaving the pullbacks of \(c_2(S_i)=12[\mathrm{pt}]\).

Use the rational coordinate \(Z=2t-a-b\). Then

\[
F=3\bigl(abZ-bq(u)-aq(v)\bigr),\qquad c=12(a+b).
\tag{8}
\]

The actual lattice still imposes \(Z+a+b\in2\mathbf Z\); the coordinate change does not replace the integral lattice.

The Lie algebra preserving (8) can be determined directly. Since \(c\) is fixed, write \(\delta b=-\delta a\). Comparing the coefficients of \(Z^2\), \(Zu_i\), \(Zv_i\), \(a^2Z\), and \(b^2Z\) in \(\delta F\) forces

\[
\delta a=\delta b=0.
\]

The remaining coefficients give exactly

\[
\begin{aligned}
\delta u&=a p+Mu,& M&\in\mathfrak{so}(q),\\
\delta v&=b r+Nv,& N&\in\mathfrak{so}(q),\\
\delta Z&=2B(u,p)+2B(v,r),&&
\end{aligned}
\]

where \(B\) is the bilinear form associated with \(q\), and \(p,r\) are arbitrary eight-dimensional vectors. Thus

\[
\mathfrak h_{\mathbf R}
\simeq(\mathfrak{so}(8)\oplus\mathfrak{so}(8))\ltimes\mathbf R^{16}.
\tag{9}
\]

Its semisimple quotient is compact. The theorem therefore proves algebraic boundedness of **all finite free strict quotients of all members of the Schoen covering deformation class**, using only its intersection cubic, Chern form, and the chamber-folding criterion. It does not require a computation of the generic nef cone.

The accompanying coefficient script also verifies the dimension \(28+28+16=72\) after putting the two positive quadratic forms into their real sum-of-squares normal form. The displayed coefficient argument identifies the Lie algebra itself and its compact semisimple quotient.

This is a nontrivial infinite-group application: the sixteen translation directions are geometrically realized by the Mordell–Weil group \(E_8\oplus E_8\), with translation automorphisms described in [Hosono–Saito–Stienstra, Propositions 3.1–3.2 and p. 8](https://arxiv.org/pdf/alg-geom/9709027#page=6). The result is an additional numerical route for a family whose cone geometry is already extensively studied, not a claim of new Schoen geometry.

## A group-level weakening

It is enough to assume directly that \(\Gamma\) contains no nonabelian free subgroup. The characteristic-zero form of [Tits, *Free subgroups in linear groups*, Theorem 1, p. 250](https://doi.org/10.1016/0021-8693(72)90058-0) applies to arbitrary linear subgroups, without a finite-generation hypothesis: such a subgroup is virtually solvable or contains a nonabelian free subgroup. Mal’cev then gives virtual polycyclicity in the integral case. In particular, abstract amenability of \(\Gamma\) is sufficient.

This last formulation is less directly computable than the tests (4)–(6). None of these sufficient conditions has been established for every Calabi–Yau threefold intersection cubic and Chern form.
