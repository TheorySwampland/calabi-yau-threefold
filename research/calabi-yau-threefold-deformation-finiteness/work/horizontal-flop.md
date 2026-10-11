# A second fibration after a horizontal flop

Date: 2026-10-12. Status: geometric subclass deductions with complete constructions below. The result for the alternating closure uses [the previously established commutation of deformation and birational saturation](rank-two-closure.md). No theorem for every rank-two K3 or abelian-surface fibration is asserted.

## Result

Let \(\mathcal Q\) be the collection of smooth strict Calabi–Yau threefolds with \(\rho=2\) that occur as anticanonical hypersurfaces in a projective \(\mathbb P^3\)-bundle over \(\mathbb P^1\). Thus the given morphism is an actual quartic K3 fibration, including its singular fibers through this global hypersurface presentation.

**Proposition.** The full closure \(C(\mathcal Q)\) under arbitrary finite alternation of smooth deformation and smooth projective birational modification consists of exactly six smooth deformation classes. Every member is simply connected, and the whole closure is bounded.

The new terminating mechanism occurs in the two balanced scrolls

\[
Z_k=\mathbb P_{\mathbb P^1}
\bigl(\mathcal O^{\oplus(4-k)}\oplus\mathcal O(1)^{\oplus k}\bigr),
\qquad k=2,3.
\tag{1}
\]

The unique initial small contraction flops four sections for \(k=2\), or one section for \(k=3\). A second incidence resolution constructs the other model as an anticanonical hypersurface in

\[
Z_k^+=\mathbb P_{\mathbb P^{k-1}}
\bigl(\mathcal O^{\oplus(4-k)}\oplus\mathcal O(1)^{\oplus2}\bigr).
\tag{2}
\]

The new base projection closes the other end of the movable cone: it is a K3 fibration for \(k=2\), and a genus-one fibration for \(k=3\). There are consequently at most two smooth projective models of each chosen general seed. This is an explicit construction of a semiample boundary, independent of a conjectural cone theorem.

A different realization of the same mechanism is the general Gross–Popescu \((1,8)\) abelian-surface example. Its orbit has exactly two nonisomorphic smooth models; its full alternating closure is bounded and has at most two deformation classes. The two deformation classes are not proved distinct here.

## Quartic scroll reduction

Use the quotient convention for projective bundles. Normalize

\[
\mathcal E=\mathcal O\oplus\mathcal O(a_1)
\oplus\mathcal O(a_2)\oplus\mathcal O(a_3),
\qquad 0\leq a_1\leq a_2\leq a_3,
\]

and set \(e=a_1+a_2+a_3\), \(H=\mathcal O_{\mathbb P(\mathcal E)}(1)|_X\), \(L=f^*\mathcal O_{\mathbb P^1}(1)\). Then

\[
X\in|4H+(2-e)L|,
\qquad L^2=0,\quad LH^2=4,\quad H^3=3e+2.
\tag{3}
\]

[Kühnel, Theorems 5.1 and 5.3](https://arxiv.org/html/math/0201295#S5) give \(\operatorname{Nef}(X)=\langle L,H\rangle\) and

\[
\rho(X)=2+h^1(\mathbb P(\mathcal E),-K_{\mathbb P(\mathcal E)}).
\]

Since the direct image of the anticanonical bundle is \(\operatorname{Sym}^4\mathcal E\otimes\mathcal O(2-e)\), the rank-two condition is \(e\leq3\). Enumerating the normalized splitting types leaves

\[
0000,\quad0001,\quad0002,\quad0011,\quad0003,\quad0012,\quad0111.
\]

Two cannot contain a smooth connected anticanonical hypersurface. For \(0003\), every equation is divisible by the coordinate of the \(\mathcal O(3)\) summand, so the hypersurface is reducible. For \(0012\), use coordinates \(x_0,x_1,y,z\) of classes \(H,H,H-L,H-2L\). An anticanonical equation has class \(4H-L\), so it vanishes on

\[
E=\{y=z=0\}\cong\mathbb P^1\times\mathbb P^1.
\]

Its only possibly nonzero first derivatives along \(E\) are

\[
\partial_yF=p_3(x_0,x_1),\qquad
\partial_zF=sq_3(x_0,x_1)+tr_3(x_0,x_1).
\]

The first is a homogeneous cubic on the second \(\mathbb P^1\), so it has a zero. At any such zero, the second is linear in \([s:t]\), hence vanishes somewhere too. All other first derivatives vanish on \(E\). Thus every such hypersurface is singular. This exclusion is a direct calculation; the necessary alternatives in Kühnel's contraction description alone should not be read as existence statements.

The five remaining types do have smooth members. The first three balanced types \(0000,0001,0011\) have basepoint-free anticanonical systems. For \(0002\), choose the restriction to its minimal subscroll to be a smooth plane quartic. For \(0111\), the local calculation below gives smoothness along its base section, and Bertini gives it elsewhere.

There are only four source deformation classes. The sole unbalanced extra type \(0002\) deforms to \(0011\): use a family of extensions of \(\mathcal O(2)\) by \(\mathcal O\), whose zero extension is \(\mathcal O\oplus\mathcal O(2)\) and whose nonzero extension is \(\mathcal O(1)^{\oplus2}\), and add \(\mathcal O^{\oplus2}\). Throughout this bundle family,

\[
H^1(\mathbb P(\mathcal E_t),-K_{\mathbb P(\mathcal E_t)})=0.
\]

Cohomology and base change therefore extend any anticanonical section on the special scroll locally in the parameter. Smoothness persists near a smooth special member. The smooth locus in each fixed anticanonical linear system is a connected Zariski open set, so every such member is deformation-equivalent to a general member. Hence choose four general seeds \(X_e\), \(e=0,1,2,3\), with balanced bundle \(\mathcal O^{4-e}\oplus\mathcal O(1)^e\).

## Incidence construction for the two new cases

The calculation is uniform for \(k=2,3\). Give Cox coordinates on \(Z_k\) the divisor classes

\[
\deg(s)=\deg(t)=L,\qquad
\deg(x_i)=H,\qquad
\deg(y_j)=H-L,
\]

where there are \(4-k\) variables \(x_i\) and \(k\) variables \(y_j\). The morphism defined by \(H\) records

\[
[x_i;\ sy_j;\ ty_j].
\tag{4}
\]

The \(2\times k\) block has rank one. Retaining its row direction \([s:t]\) gives the original resolution. Retaining its column direction \([y_1:\cdots:y_k]\) gives (2). On their common open set the divisor correspondence is

\[
H^+=H,\qquad J:=f_+^*\mathcal O_{\mathbb P^{k-1}}(1)=H-L.
\tag{5}
\]

Indeed in the new grading the variables \(y_j\) have degree \(J\), the \(x_i\) degree \(H\), and \(s,t\) degree \(H-J\). Therefore

\[
4H+(2-k)L=(6-k)H+(k-2)J=-K_{Z_k^+}.
\tag{6}
\]

The same homogeneous equation defines the strict transform \(X_k^+\) in (2). This supplies projective global models on both sides, not just an analytic surgery.

### Four sections and a second K3 fibration

For \(k=2\), the image of (4) is a rank-four quadric in \(\mathbb P^5\), with vertex \(\mathbb P^1\). The anticanonical equation has class \(4H\), so is the pullback of a quartic section of that image. A general quartic meets the vertex at four distinct points. Over each, the two incidence resolutions restrict to the two small resolutions of a threefold ordinary double point. Thus the induced map \(X_2\dashrightarrow X_2^+\) is the flop of four disjoint sections.

Both scrolls in this case have the same bundle type \(0011\). Their anticanonical hypersurfaces are therefore in the same smooth deformation class. This incidence description also occurs in [Szendrői, §2.1](https://people.maths.ox.ac.uk/szendroi/tcex_IJM.pdf).

On \(X_2^+\), \(J\) defines an actual quartic K3 fibration over the new \(\mathbb P^1\). The class \(H\) contracts the four flopped curves. Since \(\rho=2\), these two non-ample nef classes determine the entire nef cone:

\[
\operatorname{Nef}(X_2)=\langle L,H\rangle,
\qquad
\operatorname{Nef}(X_2^+)=\langle H,H-L\rangle.
\tag{7}
\]

Each model has only the common small wall; its other boundary is fiber type. Flop connectivity now exhausts the whole smooth projective birational orbit. It represents one deformation class, even if the two models are nonisomorphic.

### One section and a genus-one fibration

For \(k=3\), there is one variable \(x\), and the equation of class \(4H-L\) has the form

\[
F=\sum_{m=1}^4 x^{4-m}
\sum_{|I|=m} p_I(s,t)y^I,
\qquad \deg p_I=m-1.
\tag{8}
\]

It contains the section \(C=\{y_1=y_2=y_3=0\}\). The terms with \(m=1\) are \(x^3\ell(y_1,y_2,y_3)\), where \(\ell\) is a nonzero constant-coefficient linear form for every smooth member. Along \(C\), the normal sequence is

\[
0\longrightarrow N_{C/X_3}
\longrightarrow\mathcal O_{\mathbb P^1}(-1)^{\oplus3}
\xrightarrow{\ell}\mathcal O_{\mathbb P^1}(-1)
\longrightarrow0,
\]

so \(N_{C/X_3}=\mathcal O(-1)^{\oplus2}\).

The new ambient bundle is

\[
Z_3^+=\mathbb P_{\mathbb P^2}
(\mathcal O\oplus\mathcal O(1)^{\oplus2}).
\]

Its exceptional section is a \(\mathbb P^2\), and (8) restricts there to \(\ell=0\), a line. The hypersurface is smooth along this line because \(d\ell\ne0\), and is identified with \(X_3\) away from the exceptional loci. Hence the incidence modification restricts to the ordinary flop of \(C\).

Equation (6) gives \(X_3^+\in|3H+J|\). The projection to \(\mathbb P^2\) has plane cubic fibers, smooth connected genus-one curves generically. Thus \(J\) is semiample and fiber type. Again

\[
\operatorname{Nef}(X_3)=\langle L,H\rangle,
\qquad
\operatorname{Nef}(X_3^+)=\langle H,H-L\rangle,
\tag{9}
\]

and the only possible flop from either model returns across \(H\). This proves there are exactly two marked chambers and at most two isomorphism classes.

## The remaining balanced seed

For \(e=0\), a general \((2,4)\) hypersurface in \(\mathbb P^1\times\mathbb P^3\) has equation

\[
a_4(z)s^2+b_4(z)st+c_4(z)t^2=0.
\]

Projection to \(\mathbb P^3\) has a double-cover Stein factor, with 64 nodes at the transverse common zero set of \(a_4,b_4,c_4\). Exchanging the two quadratic roots induces the flop of the 64 sections and identifies the other smooth model with the original one. The transform of \(L\) is \(4H-L\): the pullback of the quartic image of a fiber splits into that fiber and its conjugate. Thus the two marked nef cones are \(\langle L,H\rangle\) and \(\langle H,4H-L\rangle\), and both outside boundaries are K3 fibrations. The orbit has one isomorphism class.

For \(e=1\), the scroll \(\mathbb P(\mathcal O^3\oplus\mathcal O(1))\) is the incidence hypersurface of bidegree \((1,1)\) in \(\mathbb P^1\times\mathbb P^4\). Its anticanonical hypersurface is precisely the \((1,1),(1,4)\) family already solved in [the explicit flop note](flop-volume.md). Its two models are separated by 16 ordinary flopping sections, and the second model ends in a divisorial contraction. This case is used here as an established component of the complete quartic-scroll collection, rather than reproved.

## Six deformation classes and boundedness

First, all five possible smooth scroll types are simply connected. Each has a section of its quartic K3 fibration: the sections above cover the balanced types; for \(0002\), the exceptional ruled surface \(\mathbb P^1\times C\), with \(C\) a plane quartic, supplies one after choosing a point of \(C\). Alternatively its deformation to \(0011\) suffices. Over the complement \(U\) of the finitely many singular fibers, the smooth proper fibration has simply connected K3 fibers, so \(\pi_1(X_U)\cong\pi_1(U)\). The inclusion \(X_U\hookrightarrow X\) surjects on fundamental groups. The section extends over \(\mathbb P^1\), killing all these base loops in \(X\). Hence \(\pi_1(X)=0\).

For each general seed, \(L,H\) form an integral basis of its divisor lattice. One can see primitivity without relying on a rational intersection calculation: the quartic hyperplane class on a K3 fiber is primitive, since its square is four and the K3 intersection form is even. Restricting an integral divisor \(aH+bL\) to the fiber forces \(a\in\mathbb Z\); evaluating the remainder on a section contracted by \(H\) forces \(b\in\mathbb Z\). Rank two gives the claimed basis.

The four source cubics are

\[
F_e(a,b)=12ab^2+(3e+2)b^3,
\qquad e=0,1,2,3.
\tag{10}
\]

These are pairwise inequivalent under \(\mathrm{GL}_2(\mathbb Z)\). Each has a unique double linear factor \(b=0\). An integral equivalence must therefore have \(b_{\rm old}=\pm b_{\rm new}\), \(a_{\rm old}=a_{\rm new}+kb_{\rm new}\). Comparing the mixed coefficient gives the displayed sign of \(a\), and comparing the final coefficient requires

\[
3e'+2\equiv\pm(3e+2)\pmod{12}.
\]

The four residues \(2,5,8,11\) are distinct even after allowing this sign.

The \(e=1\) and \(e=3\) additional models have inherited-coordinate cubics

\[
\begin{aligned}
F_1^+(a,b)&=-16a^3+12ab^2+5b^3,\\
F_3^+(a,b)&=-a^3+12ab^2+11b^3.
\end{aligned}
\tag{11}
\]

Their binary-cubic discriminants are respectively \(-62208\) and \(3645\), whereas all four cubics in (10) have discriminant zero. Thus these two additional deformation classes are distinct from one another and from all four source classes. The \(e=0\) flop is isomorphic to its source; the \(e=2\) flop is deformation-equivalent to its source by the incidence construction. There are exactly six deformation classes among the four fixed seed orbits.

Now use \(C=DB=BD\) from the closure note. The source reduction to four deformation seeds, followed by the complete orbit descriptions, yields exactly those six classes in \(C(\mathcal Q)\). Smooth deformation preserves the integral cubic, so the lower bound of six persists under the exact relation in the problem.

Simple connectedness and rank two persist throughout the closure. There are only the six integral cubic/\(c_2\) pairs of its six representatives. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) therefore bounds the entire closure. This conclusion does not require any deformed member to retain a quartic-scroll presentation.

For orientation, the minimum integral ample cubes on the chosen general seed models are

| Source degree \(e\) | Source minimum | Other model minimum | Deformation class count in its orbit |
| --- | ---: | ---: | ---: |
| 0 | 14 | 14 | 1 |
| 1 | 17 | 341 | 2 |
| 2 | 20 | 20 | 1 |
| 3 | 23 | 41 | 2 |

For \(e=2,3\), substitute \(a=-q,b=p+q\) in the flopped cubic to obtain respectively \(8p^3+12p^2q\) and \(11p^3+21p^2q+9pq^2\). Since \(p,q\geq1\) are the ample integral classes in the unimodular nef basis, these minima follow directly. The table's explicit bound 341 concerns these chosen models; the boundedness theorem gives an unspecified bound for their entire deformation closure.

## An abelian-surface realization

The general Gross–Popescu \((1,8)\) threefold \(X_1\) has \(\rho=2\), abelian fiber class \(A\), and hyperplane class \(H\), with

\[
A^2=0,\qquad H^2A=16,\qquad H^3=16.
\]

Its 64 exceptional sections flop to a smooth projective model \(X_2\). [Gross–Popescu, Remark 6.10 and Proposition 6.14](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C9CB61D826AC4B82D0BBA3D020BBC51F/S0010437X01000422a.pdf/calabi-yau-threefolds-and-moduli-of-abelian-surfaces-i.pdf#page=47) construct a basepoint-free pencil

\[
|4H-2A|=|2B|,\qquad B=2H-A,
\]

from determinant quartics vanishing twice on the abelian surface. They also show \(|B|=\varnothing\). The resulting connected pencil is an abelian-surface fibration.

Testing on an exceptional section and a curve in a fiber gives

\[
\operatorname{Nef}(X_1)=\langle A,H\rangle,
\qquad \operatorname{Nef}(X_2)=\langle H,B\rangle.
\]

The only small wall is \(H\) on each side. Flop connectivity gives at most two models. They are not isomorphic: the unique connected fibration on the first model has primitive fiber class \(A\), as witnessed by a degree-one section. On the second its fiber class is \(2B\), divisible by two in the integral Picard group. An isomorphism would have to identify their unique fiber-type nef boundaries and their connected fibrations, contradicting this divisibility. Thus the orbit has exactly two isomorphism classes.

[Gross–Pavanelli, Theorem 1.4](https://arxiv.org/pdf/math/0512182#page=5) proves \(X_1\) simply connected. Consequently the closure theorem and Wilson give boundedness of its entire alternating closure and at most two deformation classes. The divisibility argument above does not distinguish deformation classes. Indeed, in bases \((H,A)\) and \((H,B)\), the two models have identical cubic and \(c_2\) data:

\[
(xH+yA)^3=(xH+yB)^3=16x^3+48x^2y,
\qquad c_2(xH+yA)=c_2(xH+yB)=64x.
\]

## A constraint from translation

There is an actual restriction for a general rank-two abelian-surface fibration, even without a chosen section. Let \(G\) be the group of rational points of its generic fiber's abelian variety acting by translations on that fiber or torsor. These translations inject into \(\operatorname{Bir}(X)\), which is finite because the fibration gives a rational movable boundary ray. Each translation fixes that ray; a finite integral linear transformation preserving both rays and fixing one is the identity on \(N^1(X)\). It therefore preserves an ample class and extends to a regular automorphism. This is also consistent with [Bogomolov–Halle–Pazuki–Tanimoto, Theorem 2.11 and Corollary 2.12](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2018/0025/0002/MRL-2018-0025-0002-a002.pdf).

Suppose an initial ordinary flop contracts disjoint horizontal rational curves. The group \(G\) preserves its extremal center. If a curve has degree \(m\) over the base and stabilizer \(S\subset G\), then \(S\) acts freely on its \(m\) intersection points with a general smooth fiber, because nonzero translations of an abelian variety have no fixed points. Hence \(|S|\mid m\). Its orbit consists of \(|G|/|S|\) curves, so its contributions to both

\[
-\Delta(A^3)=\sum m^3,
\qquad \frac12\Delta(c_2\cdot A)=\sum m
\]

are divisible by \(|G|\). In particular, sections occur in full translation orbits. In the Gross–Popescu example, \(G=(\mathbb Z/8)^2\), as recorded in the same paper's Proposition 9.4, and the 64 sections form the expected orbit.

This divisibility restriction gives no upper bound on curve degree or chain length. Nor does the initial \(c_2\)-null fiber provide a conserved budget. In the example, after the 64 section flops,

\[
A_{X_2}^3=-64,\qquad c_2(X_2)\cdot A_{X_2}=128.
\]

The strict transform of a general original abelian fiber is its blowup at those 64 points. The new null class \(B\) and its effective multiple are supplied by the determinant construction, not by persistence of the old null condition. No argument here constructs an analogous second semiample ray for an arbitrary abelian-surface or K3 fibration.
