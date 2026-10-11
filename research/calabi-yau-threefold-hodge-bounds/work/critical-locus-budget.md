# Critical locus budget

## Status

This note extends the original-model Chern budget beyond the semistable hypothesis in [semistable-abelian-budget.md](semistable-abelian-budget.md). Its main mechanism is a rank-one quotient of the tangent sheaf, combined with Bogomolov's inequality for a mixed nef polarization. It requires no base change, semistable reduction, or change of the given ample divisor.

The statements below are derived from the cited primary theorems and the displayed local calculations. Independent review remains pending.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\equiv0\), and let \(f:X\to B\) be a surjective morphism with connected fibers onto a smooth projective curve. Write
\[
f^*p=\sum_i m_{p,i}D_{p,i},
\qquad
R=\sum_{p,i}(m_{p,i}-1)D_{p,i}.
\]
Divide the differential \(df:T_X\to f^*T_B\) by its divisorial zero \(R\). Its image has the form
\[
\mathcal I_Z\otimes L,
\qquad L=f^*T_B\otimes\mathcal O_X(-R),
\]
where \(Z\) has codimension at least two. Denote its effective one-dimensional cycle by
\[
[Z]_1=\sum_C z_C[C],
\qquad z_C=\operatorname{length}_{\mathcal O_{X,\eta_C}}(\mathcal O_Z)_{\eta_C}.
\]
For every ample Cartier divisor \(H\), put \(c=c_2(X)\cdot H\). Then
\[
\boxed{
H\cdot[Z]_1+\frac34(-R^2\cdot H)\le c,
\qquad -R^2\cdot H\ge0.
}
\tag{1}
\]
If \(r_p\) is the number of irreducible components of the fiber over \(p\), this implies the original-model component bound
\[
\boxed{\sum_p(r_p-1)\le H\cdot[Z]_1\le c.}
\tag{2}
\]
These conclusions apply to K3 surface fibrations as well as abelian surface fibrations.

Now assume additionally that \(K_X\simeq\mathcal O_X\), \(h^1(X,\mathcal O_X)=0\), and the general fiber is an abelian surface. Then \(B\simeq\mathbf P^1\), and
\[
\boxed{\rho(X)=h^{1,1}(X)\le5c+13.}
\tag{3}
\]
For very ample \(H\), Kanazawa's Chern inequality additionally gives
\[
\boxed{h^{2,1}(X)\le8c+13.}
\tag{4}
\]
Thus fixed \(c_2H\) gives explicit Hodge bounds in the entire abelian surface fibration branch, including nonreduced fibers and fibers which are not normal crossings. The constants are not optimized.

## Quotient lemma

The following form separates the sheaf mechanism from the existence of a fibration.

Let \(X\) be a smooth projective threefold with \(K_X\equiv0\). Suppose that
\[
0\longrightarrow\mathcal F\longrightarrow T_X
\longrightarrow\mathcal I_Z\otimes L\longrightarrow0
\tag{5}
\]
is exact, with \(\mathcal F\) saturated of rank two and \(L\) a line bundle. Put \(\ell=c_1(L)\). Let \(D\) be nef and \(H\) ample, with \(D\cdot H\not\equiv0\), and assume
\[
\ell\cdot D\cdot H=0.
\tag{6}
\]
Then
\[
\boxed{
 c_2(X)\cdot H
 \ge H\cdot[Z]_1-\frac34\ell^2\cdot H
 \ge H\cdot[Z]_1.
}
\tag{7}
\]

Indeed, \(D\cdot H\) is a movable curve class, being a limit of complete intersections of ample divisors. [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456#page=3), with zero boundary, gives nonnegative degree to every torsion-free quotient of \(\Omega_X^1\) for this class. Since \(c_1(\Omega_X^1)\equiv0\), both \(\Omega_X^1\) and its dual \(T_X\) are slope-semistable of slope zero. By (6), the subsheaf \(\mathcal F\) also has slope zero and is therefore semistable.

For the ordered nef pair \((D,H)\), [Langer, Theorem 3.13, p.8](https://arxiv.org/pdf/2107.03125v2#page=8) gives
\[
\bigl(4c_2(\mathcal F)-c_1(\mathcal F)^2\bigr)\cdot H\ge0.
\tag{8}
\]
The order of the pair matters: the remaining intersection factor in (8) is \(H\). The theorem requires only that \(D\cdot H\) be numerically nonzero; it does not require \(D\) to be big.

The Chern identity of (5), in numerical codimension two, is
\[
c_1(\mathcal F)\equiv-\ell,
\qquad
c_2(X)=c_2(\mathcal F)-\ell^2+[Z]_1.
\tag{9}
\]
Combining (8) and (9) proves the first inequality in (7). The second follows from the mixed Hodge index inequality \(\ell^2H\le0\) under (6); see [Langer, Lemma 2.1, p.2](https://arxiv.org/pdf/2107.03125v2#page=2).

In particular, the obstruction to using this lemma away from fibrations is the existence of a rank-one tangent quotient whose first Chern class has zero degree against an appropriate mixed nef curve class. The inequality itself does not require a morphism to a curve.

## Saturated differential

At the generic point of a component \(D_{p,i}\), choose a local equation \(x=0\). The map has the form \(t=u x^{m_{p,i}}\), where \(u\) is a unit. In characteristic zero, its differential has divisorial vanishing exactly \(m_{p,i}-1\). Thus the divisorial greatest common factor of \(df\) is exactly \(R\).

After dividing by this factor, the image is \(\mathcal I_Z\otimes L\), with no codimension-one support in \(Z\), and the kernel gives (5). The quotient is torsion-free, so the kernel is saturated. It is reflexive: the depth lemma applied to a kernel of a vector bundle mapping onto a torsion-free sheaf gives the \(S_2\) condition, and the kernel is locally free in codimension one on the smooth variety \(X\).

Let \(F\) denote the numerical divisor class of a general fiber. The class \(F\) is nef, \(F\cdot H\) is numerically nonzero, and every vertical divisor \(V\) satisfies \(V\cdot F\equiv0\). Consequently
\[
\ell=c_1(f^*T_B)-R
\quad\text{satisfies}\quad
\ell\cdot F\cdot H=0,
\qquad \ell^2\equiv R^2.
\]
The quotient lemma applied with \(D=F\) proves (1).

For an abelian surface fibration, semistability of the kernel has an additional direct explanation. On a general fiber \(A\), it restricts to \(T_A\simeq\mathcal O_A^{\oplus2}\). A subsheaf restricts generically injectively and has nonpositive \(H|_A\)-degree. This is precisely semistability for the mixed class \(F\cdot H\).

## Multiplicity difference

The nonnegative term in (1) has an explicit expression. Fix a fiber and suppress its subscript \(p\). Write
\[
F_p=\sum_i m_iD_i,
\qquad I_{ij}=H\cdot D_i\cdot D_j.
\]
For \(i\ne j\), \(I_{ij}\ge0\), and \(F_p\cdot D_i\cdot H=0\). For any vertical divisor \(A=\sum_i a_iD_i\), eliminating the diagonal entries with these relations gives
\[
-A^2\cdot H
=\sum_{i<j}m_im_j I_{ij}
\left(\frac{a_i}{m_i}-\frac{a_j}{m_j}\right)^2.
\]
Taking \(a_i=m_i-1\) yields
\[
\boxed{
-R^2\cdot H
=\sum_{p}\sum_{i<j}
\frac{(m_{p,i}-m_{p,j})^2}{m_{p,i}m_{p,j}}
\,H\cdot D_{p,i}\cdot D_{p,j}.
}
\tag{10}
\]
Thus the Chern pairing controls both the residual critical cycle and differences between adjacent component multiplicities.

A common multiplicity on an entire fiber contributes zero to (10). For example, the local map \(t=x^m\) has \(R=(m-1)(x=0)\) and no residual critical locus. This explains why a Chern budget alone cannot count smooth multiple fibers. They are handled separately by the canonical bundle formula below.

Because (1) holds for every ample \(H\), the numerical curve class
\[
4c_2(X)+3R^2-4[Z]_1
\]
is pseudoeffective. Formula (10) also expresses \(-R^2\) numerically as an effective rational combination of intersections of distinct fiber components. This gives a numerical effective-cycle lower bound for \(c_2(X)\), rather than only positivity of its total pairing.

## Component count

At a generic critical curve \(C\), let \(k\) be the number of distinct irreducible fiber components containing \(C\). Work in the regular local ring \(A=\mathcal O_{X,\eta_C}\), which has dimension two, with maximal ideal \(\mathfrak m\). Write the local fiber equation as
\[
t=u\prod_{i=1}^{k}g_i^{m_i}.
\]
After division by its divisorial greatest common factor, the differential is a unit times
\[
\sum_{i=1}^{k}m_i\Bigl(\prod_{j\ne i}g_j\Bigr)dg_i
+\Bigl(\prod_{i=1}^{k}g_i\Bigr)\frac{du}{u}.
\tag{11}
\]
Every coefficient lies in \(\mathfrak m^{k-1}\). Since \(Z\) has no divisorial support, its ideal at \(\eta_C\) has finite colength whenever \(k\ge2\). It follows that
\[
z_C\ge\operatorname{length}(A/\mathfrak m^{k-1})
=\frac{k(k-1)}2\ge k-1.
\tag{12}
\]
This argument permits singular components, tangencies, and more than two components sharing the same curve. It uses the scheme multiplicity of \(Z\), not just the reduced number of critical curves.

The incidence hypergraph of a connected fiber has one vertex for each irreducible surface component, and a hyperedge for every curve shared by two or more components. It is connected: distinct divisors on a smooth threefold cannot meet only in an isolated point. A connected hypergraph with \(r_p\) vertices satisfies
\[
r_p-1\le\sum_{C\subset f^{-1}(p)}(k_C-1).
\]
Using (12), summing over fibers, and using \(H\cdot C\ge1\) for every integral curve, we obtain
\[
\sum_p(r_p-1)
\le\sum_C z_C
\le\sum_C z_C(H\cdot C)
=H\cdot[Z]_1\le c.
\]
This proves (2).

The same local expression also lies in \((g_i,g_j)\) for each distinct pair. Hence each individual intersection number \(H D_iD_j\) is at most the total degree \(H[Z]_1\). This is another original-model control that does not require a normal crossing assumption.

## Nonreduced fiber count

Assume from now on that \(X\) is a strict projective Calabi–Yau threefold and the general fiber is an abelian surface. Connected fibers and \(h^1(X,\mathcal O_X)=0\) force \(B\simeq\mathbf P^1\).

The morphism \(f:(X,0)\to\mathbf P^1\) is a klt-trivial fibration. Its discriminant and moduli divisors satisfy
\[
K_{\mathbf P^1}+B_{\mathrm{disc}}+M\sim_{\mathbf Q}0,
\qquad B_{\mathrm{disc}}\ge0,
\qquad\deg M\ge0.
\]
Here the coefficient at \(p\) is
\[
b_p=1-\operatorname{lct}_{p}(X,f^*p).
\]
These assertions follow from the definition and canonical bundle formula in [Fujino–Gongyo, Definition 3.1 and §3.4, pp.4–6](https://arxiv.org/pdf/1210.5052v2#page=4), and the nefness of the moduli part in [Theorem 3.5, p.6](https://arxiv.org/pdf/1210.5052v2#page=6). A smooth curve has no nontrivial proper birational model, so b-nefness gives nefness on this base itself.

If the fiber is nonreduced, some component has multiplicity \(m\ge2\). Testing log canonicity at its generic point gives
\[
\operatorname{lct}_{p}(X,f^*p)\le\frac1m\le\frac12,
\qquad b_p\ge\frac12.
\]
Since \(\deg B_{\mathrm{disc}}\le2\),
\[
\boxed{\#\{p:f^*p\text{ is nonreduced}\}\le4.}
\tag{13}
\]
No bound on individual multiplicities is asserted here.

## Isolated critical point and cohomology

Let \(P\subset\mathbf P^1\) be the union of the values carrying a curve in \([Z]_1\) and the values with nonreduced fibers. Each curve has positive integral \(H\)-degree, so (1) and (13) give
\[
s:=|P|\le c+4.
\tag{14}
\]
Set \(U=\mathbf P^1\setminus P\) and \(X_U=f^{-1}(U)\). Every nonsmooth fiber retained over \(U\) is reduced and has only isolated critical points: here \(R=0\), and no critical curve is present. It is also irreducible, since distinct surface components would meet along a critical curve.

At an isolated critical point of a holomorphic map from a smooth threefold to a curve, the local Milnor fiber is homotopy equivalent to a bouquet of two-spheres. This is [Milnor, Singular Points of Complex Hypersurfaces, Theorem 6.5, pp.57–58](https://djvu.online/file/kCFrJq27uCPRi). Thus its reduced cohomology is concentrated in degree two.

The nearby/vanishing-cycle triangle and proper specialization sequence consequently give, for a retained singular fiber \(X_p\) and a nearby smooth fiber \(A\),
\[
H^1(X_p,\mathbf Q)\xrightarrow{\sim}H^1(A,\mathbf Q),
\qquad
H^2(X_p,\mathbf Q)\hookrightarrow H^2(A,\mathbf Q).
\tag{15}
\]
Indeed, the vanishing-cycle complex is supported at finitely many points and has cohomology only in degree two, so its hypercohomology in degrees zero and one vanishes. The specialization image is monodromy invariant. The nearby/vanishing-cycle construction and its exact triangle are in [SGA 7 II, Exposé XIII, §2.1.8](https://grothendiecksga.com/read/sga7/fr/13-2.html).

It follows that \(R^1f_*\mathbf Q|_U\) is a local system \(V\) of rank four, with trivial monodromy around every retained isolated-critical value. Also, restriction of \(R^2f_*\mathbf Q|_U\) to the smooth locus has no skyscraper kernel. A section of this sheaf is therefore determined by its value on a general fiber.

This proof only uses the indicated cohomological behavior. It does not require proving that isolated critical points cannot occur for abelian fibers.

## Horizontal Picard count

The invariant subspace \(H^0(U,V)\) is the same as the invariant subspace over the entire smooth locus, because the additional loops just filled in have trivial monodromy on \(H^1\). The global invariant cycle theorem and \(H^1(X,\mathbf Q)=0\) imply
\[
H^0(U,V)=0;
\]
see [Deligne, Théorie de Hodge II, Theorem 4.1.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). In particular \(P\ne\varnothing\), and the Euler characteristic of this rank-four local system on a punctured projective line gives
\[
\dim H^1(U,V)=4s-8.
\]

The degree-two Leray filtration for the proper map \(X_U\to U\) has contributions from
\[
H^2(U,\mathbf Q)=0,
\qquad H^1(U,V),
\qquad H^0(U,R^2f_*\mathbf Q).
\]
By (15), sections in the last term are detected on a general fiber. The image of \(H^2(X,\mathbf Q)\) there has dimension at most four: every class on \(X\) is of type \((1,1)\), and an abelian surface has \(h^{1,1}=4\). Therefore
\[
\dim\operatorname{im}\bigl(H^2(X,\mathbf Q)\to H^2(X_U,\mathbf Q)\bigr)
\le(4s-8)+4.
\tag{16}
\]

Localization bounds the kernel by the classes of the irreducible components of the deleted fibers. The \(s\) total fibers have the same class, giving \(s-1\) independent relations among these generators. Thus
\[
\dim\ker\bigl(H^2(X,\mathbf Q)\to H^2(X_U,\mathbf Q)\bigr)
\le1+\sum_{p\in P}(r_p-1)\le1+c.
\tag{17}
\]
Combining (14), (16), and (17) proves
\[
\rho(X)=b_2(X)
\le4s-3+\sum_{p\in P}(r_p-1)
\le4(c+4)-3+c=5c+13.
\]
The argument bounds both the variation contribution and the classes of fiber components in terms of the original \(c_2H\).

## Hodge corollary

For very ample \(H\), [Kanazawa, version 2, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2) gives
\[
\int_Xc_3(X)+6c_2(X)\cdot H\ge0.
\]
Using \(\int_Xc_3(X)=2(\rho(X)-h^{2,1}(X))\), this gives
\[
h^{2,1}(X)\le\rho(X)+3c\le8c+13.
\]
This corollary uses the stated very ampleness hypothesis. The Picard bound (3) and the critical/component inequalities (1)–(2) need only an ample Cartier divisor.

## Remaining scope

The original comparison problem is resolved for this purpose by saturation and the mixed nef inequality; there is no need to identify a global semistable cover or compare its polarization with \(H\). An equality between \(c_2(X)\) and an effective critical cycle is not asserted in the non-semistable case. The exact identity retains \(c_2(\mathcal F)\), and Bogomolov's inequality supplies the required sign after combining it with \(R^2\).

The general quotient lemma can be used outside a fibration once its rank-one quotient and zero mixed degree are available. The general Hodge-boundedness problem still requires a mechanism producing such geometric structure, or bounding \(c_2H\), uniformly across all Calabi–Yau threefolds. Neither is supplied by this note.
