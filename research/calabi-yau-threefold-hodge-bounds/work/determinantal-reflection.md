# Reflection of determinantal Calabi–Yau threefolds

## Result

The four infinite sequences of determinantal threefold presentations in Honma–Manabe, equation (2.27), have only two Hodge pairs:

\[
\boxed{(h^{1,1},h^{2,1})=(2,52)\quad\text{or}\quad(2,34).}
\]

More generally, let

\[
X_m(a,b)\subset
\operatorname{Gr}(a,mb)\times\operatorname{Gr}(b,ma)
\]

be the zero scheme of a general section of

\[
\bigl(\mathcal S_a^*\boxtimes\mathcal S_b^*\bigr)^{\oplus m},
\qquad mab-a^2-b^2=3,
\qquad a,b,m\in\mathbf Z_{>0}.
\tag{1}
\]

Every such model reduces by explicit linear algebra to either \(X_5(1,1)\) or \(X_4(1,2)\). Most reduction steps are isomorphisms; a step with first parameter one can be a flop of disjoint ordinary double points. Consequently every smooth regular member of each presentation has the corresponding Hodge pair above. These presentations therefore give no unbounded-Hodge sequence and no Picard-rank-one example.

The reflection argument and the arithmetic reduction below are derived here. The two initial constructions and the Hodge computation for the degree-twenty model have the primary references indicated below. No assertion is made here about a crepant resolution of an arbitrary singular special member.

## Source and translation

[Honma–Manabe, *Determinantal Calabi–Yau varieties in Grassmannians and the Givental I-functions*, arXiv:1810.03685](https://arxiv.org/pdf/1810.03685), equation (2.6), constructs the kernel incidence variety of a square map \(\mathcal O^p\to F\) on a Grassmannian. Equation (2.27) lists the following sequences, separately for \(F=(\mathcal S^*)^{\oplus m}\) and \(F=\mathcal Q^{\oplus m}\):

| \(m\) | Initial pair \((a,b)\) | Successor |
| --- | --- | --- |
| \(5\) | \((4,19)\) | \((b,5b-a)\) |
| \(4\) | \((7,26)\) | \((b,4b-a)\) |

The paper explicitly leaves their irreducibility and topological reduction open after that equation. Its initial numerical classification does not impose the vanishing of intermediate \(H^i(\mathcal O)\); see footnote 2.

For \(F=(\mathcal S_a^*)^{\oplus m}\) on \(\operatorname{Gr}(a,mb)\), one has \(p=ma\). Selecting a \(b\)-dimensional kernel subspace gives precisely (1). Indeed, a general bundle map corresponds to \(m\) bilinear forms on vector spaces of dimensions \(mb\) and \(ma\); the forms must vanish on the chosen pair of subspaces.

The ambient dimension minus the bundle rank is

\[
a(mb-a)+b(ma-b)-mab=mab-a^2-b^2.
\]

Writing \(h_1,h_2\) for the two Plücker classes, the ambient anticanonical class and the first Chern class of the bundle are both

\[
mb\,h_1+ma\,h_2.
\]

Thus a smooth regular zero scheme has trivial canonical bundle. Its connectedness and intermediate structure-sheaf vanishing will follow from the reduction, rather than being assumed from this numerical calculation.

## Geometric reflection

Set

\[
r=ma-b.
\]

Equation (1) implies \(b<ma\), so \(r>0\). Let \(V,W,M\) have dimensions \(mb,ma,m\), respectively. After replacing the second Grassmannian by its annihilator Grassmannian, a general tensor describes

\[
X_m(a,b)=
\{(U,Z)\in\operatorname{Gr}(a,V)\times\operatorname{Gr}(r,W):
A(U)\subset Z\otimes M\},
\tag{2}
\]

where \(A:V\to W\otimes M\) is general. It is injective, since

\[
\dim(W\otimes M)-\dim V=m(ma-b)=mr>0.
\]

Put \(C=\operatorname{coker}A\), choose the quotient map

\[
B:W\otimes M\longrightarrow C,
\qquad \dim C=mr,
\]

and identify \(V\) with \(\ker B\). On \(G=\operatorname{Gr}(r,W)\), consider the square bundle map

\[
B_G:\mathcal S_r\otimes M\longrightarrow C\otimes\mathcal O_G
\]

and its degeneracy locus

\[
D=\{Z\in G:\dim\ker B_Z\ge a\}.
\tag{3}
\]

The map in (2) to \(G\) is the kernel incidence resolution of (3): its fiber is

\[
\operatorname{Gr}(a,\ker B_Z).
\]

The other incidence resolution chooses a codimension-\(a\) subspace \(T\subset C\) containing \(\operatorname{im}B_Z\). Equivalently, choose \(T^\perp\in\operatorname{Gr}(a,C^*)\), and require

\[
\langle T^\perp,B(Z\otimes M)\rangle=0.
\]

This is the zero scheme of \(m\) bilinear forms on

\[
\operatorname{Gr}(r,ma)\times\operatorname{Gr}(a,mr),
\]

which is \(X_m(r,a)\). The required size \(mr-a\) of \(T\) is positive: applying (1) after reflection gives

\[
r(ma-r)-a^2=3,
\qquad mra-r^2-a^2=3,
\]

and hence \(mr>a\).

This construction preserves genericity. A general injection \(A\), after choosing a basis of its cokernel, produces a general surjection \(B\). Conversely, the kernel of a general surjection \(B\), together with a choice of basis, gives a general injection \(A\). Both descriptions are frame bundles over the same open Grassmannian of subspaces of \(W\otimes M\). Therefore the reflected tensor has no additional algebraic constraint.

### Rank stratum

The parameter space of maps \(B:W\otimes M\to C\) evaluates surjectively onto \(\operatorname{Hom}(Z\otimes M,C)\) for every \(Z\). A general map is consequently transverse to every matrix-rank stratum. The corank-at-least-\(t\) locus has expected codimension \(t^2\), or is empty.

Here

\[
\dim G=r(ma-r)=rb=a^2+3.
\]

The locus of corank at least \(a+1\) therefore has expected dimension

\[
a^2+3-(a+1)^2=2-2a.
\tag{4}
\]

If \(a\ge2\), this locus is empty. The degeneracy locus \(D\) is then smooth, and its kernel and image have constant rank. Both incidence maps are isomorphisms: their inverse maps select the kernel or image subbundle. Thus

\[
\boxed{X_m(a,b)\simeq X_m(ma-b,a)\quad(a\ge2)}
\tag{5}
\]

for corresponding general tensors.

If \(a=1\), the next stratum consists of finitely many transverse corank-two points. There is no corank-three stratum. Locally (3) is the determinant-zero hypersurface of a \(2\times2\) matrix in four transverse coordinates, hence an ordinary threefold double point. The two incidence models are its two small resolutions. They are related by simultaneous ordinary flops and have equal Hodge numbers.

For the last assertion one can use the common blow-up along the disjoint exceptional \(\mathbf P^1\)'s. Blowing up a smooth threefold along a \(\mathbf P^1\) adds one to \(h^{1,1}\) and adds nothing to \(h^{2,1}\), \(h^{1,0}\), or \(h^{2,0}\). The same common blow-up is obtained from either small resolution, so these Hodge numbers agree. The local common exceptional divisor is \(\mathbf P^1\times\mathbf P^1\).

In particular, the reflection uses isomorphisms or flops; it does not cross a smoothing transition that could change the Hodge pair.

## Arithmetic descent

Swapping the two factors interchanges \(a,b\), and the reflection replaces \((a,b)\) by \((ma-b,a)\). Both preserve

\[
mab-a^2-b^2=3.
\]

First arrange \(a\le b\). If \(b>ma/2\), replace \(b\) by \(ma-b\) and reorder. The replacement is a positive integer smaller than \(b\), so the maximum of the pair strictly decreases. The process terminates at

\[
a\le b\le\frac{ma}{2}.
\tag{6}
\]

There are no solutions for \(m\le2\). For \(m\ge3\), the function \(mab-a^2-b^2\), as a function of \(b\), is increasing on the interval (6). Hence

\[
3=mab-a^2-b^2\ge(m-2)a^2.
\]

This forces \(a=1\) and \(m\in\{3,4,5\}\). Direct substitution into (6) leaves precisely

\[
(m,a,b)=(5,1,1),\qquad (4,1,2).
\tag{7}
\]

Thus every positive integer solution of (1) lies in one of these two reflection orbits. Combining this finite descent with (5) and the corank-one flop case proves that the entire class has only two possible Hodge pairs.

For the sequences explicitly displayed in Honma–Manabe, the terminal chains are

\[
\begin{aligned}
m=5:&\quad (4,19)\longmapsto(1,4)\longmapsto(1,1),\\
m=4:&\quad (7,26)\longmapsto(2,7)\longmapsto(1,2).
\end{aligned}
\]

All arrows here except \((1,4)\mapsto(1,1)\) are isomorphisms for general tensors. Higher terms of the two sequences reduce by further isomorphisms.

## Base model

### Five bilinear equations

The first base is

\[
X_5(1,1)=(1,1)^5\subset\mathbf P^4\times\mathbf P^4.
\]

It is a smooth complete intersection of ample divisors, so the Lefschetz theorem gives \(\pi_1=0\), \(h^{1,1}=2\), and the intermediate structure-sheaf vanishings. Let \(x,y\) denote the two hyperplane classes. The normal sequence gives

\[
c(TX)=\frac{(1+x)^5(1+y)^5}{(1+x+y)^5},
\]

and consequently

\[
c_2(X)=5xy,
\qquad c_3(X)=-5(x^2y+xy^2).
\]

Since \([X]=(x+y)^5\),

\[
x^3=y^3=5,
\qquad x^2y=xy^2=10,
\qquad e(X)=-100.
\]

Therefore

\[
\boxed{(h^{1,1},h^{2,1})(X_5(1,1))=(2,52).}
\]

In the final reflection, the common singular variety is the determinantal quintic of a general \(5\times5\) matrix of linear forms on \(\mathbf P^4\). Its corank-two locus has length

\[
c_2(\mathcal O(1)^{\oplus5})^2-
c_1(\mathcal O(1)^{\oplus5})c_3(\mathcal O(1)^{\oplus5})
=100-50=50.
\]

Thus that reflection is a flop of fifty disjoint exceptional curves. This count is not needed for the Hodge invariance argument.

### Degree-twenty determinantal threefold

The second base is

\[
X_4(1,2)\subset\mathbf P^7\times\operatorname{Gr}(2,4).
\]

Projecting to \(\mathbf P^7\) identifies it with the rank-at-most-two locus of a general \(4\times4\) matrix of linear forms. The corank-three locus has codimension nine and misses \(\mathbf P^7\), so the projection is an isomorphism onto a smooth threefold.

[Kapustka–Kapustka, *A cascade of determinantal Calabi–Yau threefolds*, Theorem 3.8 and Proposition 3.10](https://arxiv.org/pdf/0802.3669), prove that this threefold has Picard rank two and \(h^{2,1}=34\). It is the degree-twenty Gulliksen–Negård threefold. Thus

\[
\boxed{(h^{1,1},h^{2,1})(X_4(1,2))=(2,34).}
\]

## Quotient-bundle sequence

On \(\operatorname{Gr}(a,mb)\), Grassmann duality identifies

\[
\mathcal Q\longleftrightarrow\mathcal S_{mb-a}^*
\quad\text{on}\quad
\operatorname{Gr}(mb-a,mb).
\]

It identifies the complete spaces of sections as well. Therefore the kernel incidence variety associated with \(F=\mathcal Q^{\oplus m}\) and corank \(b\) is the \(\mathcal S^*\)-model

\[
X_m(mb-a,b)\simeq X_m(b,mb-a),
\]

where the last isomorphism swaps the two Grassmannian factors and the bilinear tensor. The pair \((b,mb-a)\) is precisely the successor in the displayed sequence. Hence the two quotient-bundle sequences introduce no additional Hodge type.

## Scope of the conclusion

For each fixed triple \((m,a,b)\), sections form an irreducible affine space. The subset with smooth zero scheme of the expected dimension is a nonempty Zariski-open set. The universal zero scheme over this set is a smooth proper family, so all its fibers have the same Hodge numbers and number of connected components. The generic reduction therefore determines every smooth regular member, including special tensors within this open set.

The unbounded Grassmannian dimension and bundle rank in these sequences measure the complexity of a presentation. Reflection removes that complexity without increasing the topology. This closes this particular proposed source of unbounded Hodge numbers. It does not bound arbitrary determinantal constructions with mixed bundles, arbitrary Pfaffian formats, or general Calabi–Yau threefolds.
