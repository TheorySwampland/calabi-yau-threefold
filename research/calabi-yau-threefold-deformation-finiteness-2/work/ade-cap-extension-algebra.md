# Finite extension ambiguity in cap restriction maps

Date: 2026-10-28. Status: complete algebraic lemma and Mayer–Vietoris translation, awaiting independent review. This note does not modify the frozen closed-tube or enhancement theorem.

## Result

Suppose a fixed target short exact sequence of finitely generated abelian groups is given, and a varying source short exact sequence maps to it with fixed end maps. If the map on the left end is surjective, there are only finitely many source-isomorphism orbits of the middle restriction map. Torsion is retained throughout, and neither short exact sequence is required to split.

The apparently unbounded ambiguity is a group \(\operatorname{Hom}(P,D)\). Actual source automorphisms absorb the subgroup \(c\operatorname{Hom}(P,C)\), and the remaining quotient injects into the finite group \(\operatorname{Ext}^1(P,\ker c)\). Across all source extension classes, the exact number of orbits for fixed end data is

\[
\left|\operatorname{Ext}^1(P,\ker c)\right|.
\tag{1}
\]

In the ADE enhancement decomposition, the left end map is surjective because a filling mapping torus and its boundary mapping torus have the same primitive first-cohomology circle class. Thus finitely many marked low-degree cap and tube diagrams give finitely many full integral boundary-restriction profiles, up to isomorphism of the source group. No choice of a splitting is part of the hypothesis.

## Precise algebraic setup

Fix an exact target sequence

\[
\mathcal E_B:\qquad
0\longrightarrow D\xrightarrow{j}B\xrightarrow{v}Q\longrightarrow0.
\tag{2}
\]

Fix finitely generated abelian groups \(C,P\) and homomorphisms

\[
c:C\longrightarrow D,
\qquad
p:P\longrightarrow Q,
\tag{3}
\]

with \(c\) surjective. Consider all exact source sequences and compatible maps

\[
\mathcal E_A:\qquad
0\longrightarrow C\xrightarrow{i}A\xrightarrow{q}P\longrightarrow0,
\qquad
r:A\longrightarrow B,
\tag{4}
\]

satisfying

\[
ri=jc,
\qquad
vr=pq.
\tag{5}
\]

Two pairs \((\mathcal E_A,r)\) and \((\mathcal E_{A'},r')\) are equivalent if an isomorphism \(a:A\to A'\) induces the identity on the labelled end groups \(C,P\) and satisfies \(r'a=r\). This is a finer equivalence relation than allowing arbitrary source isomorphisms. Finiteness for this relation therefore implies finiteness when the source marking is relaxed.

## Finite source extension class

Write

\[
P\simeq\mathbf Z^b\oplus\bigoplus_{\ell=1}^{t}\mathbf Z/n_\ell,
\qquad n_\ell\ge2.
\tag{6}
\]

The elementary extension calculation gives

\[
\operatorname{Ext}^1(P,C)
\simeq\bigoplus_{\ell=1}^{t}C/n_\ell C.
\tag{7}
\]

Each quotient is finite because \(C\) is finitely generated, so there are only finitely many source extension classes with the end groups labelled. One direct description of (7) is to choose lifts of generators of \(P\). The free generators cause no extension relation. For a generator of order \(n\), its chosen lift has \(n\)-fold multiple in \(C\); changing that lift changes this element by \(nC\). The resulting class in \(C/nC\) classifies that cyclic summand's extension.

For a source extension class \(\xi\in\operatorname{Ext}^1(P,C)\), a compatible \(r\) exists exactly when

\[
c_*\xi=p^*[\mathcal E_B]
\quad\text{in }\operatorname{Ext}^1(P,D).
\tag{8}
\]

Indeed, push out the source extension along \(c\) and pull back the target extension along \(p\). A compatible middle map identifies these extensions of \(P\) by \(D\); conversely such an identification supplies \(r\). This criterion does not ask for a splitting of either original extension.

## Difference of two middle maps

Fix one source extension and one compatible map \(r_0\). For every other compatible \(r\), the difference \(r-r_0\) vanishes on \(i(C)\), so it factors through \(q:A\to P\). Equation (5) also places its image in \(j(D)=\ker v\). Thus there is a unique

\[
h\in\operatorname{Hom}(P,D)
\quad\text{such that}\quad
r=r_0+jhq.
\tag{9}
\]

Conversely every \(h\) in (9) gives a compatible homomorphism. The set of compatible maps for this source extension is therefore a torsor under \(\operatorname{Hom}(P,D)\).

For every \(f\in\operatorname{Hom}(P,C)\), define

\[
a_f=1_A+ifq.
\tag{10}
\]

Since \(qi=0\), the endomorphism \(ifq\) has square zero. Consequently

\[
a_f^{-1}=1_A-ifq.
\tag{11}
\]

Thus (10) is an actual automorphism of the possibly nonsplit extension, inducing the identity on \(C\) and \(P\). Every automorphism with those two identities is of this form: its difference from \(1_A\) vanishes on \(i(C)\) and has image in \(i(C)\), hence uniquely factors as \(ifq\).

The action on (9) is exact:

\[
ra_f=r+rifq=r+jcfq
=r_0+j(h+cf)q.
\tag{12}
\]

There is no omitted correction term from the extension class. In particular, the orbit set for this fixed compatible source extension is a torsor under

\[
U(P,c)=
\operatorname{Hom}(P,D)\big/
c\operatorname{Hom}(P,C).
\tag{13}
\]

## Finite residual ambiguity

Let \(K_c=\ker c\). Applying \(\operatorname{Hom}(P,-)\) to

\[
0\longrightarrow K_c\longrightarrow C\xrightarrow{c}D\longrightarrow0
\]

gives an injection

\[
\boxed{U(P,c)\hookrightarrow\operatorname{Ext}^1(P,K_c).}
\tag{14}
\]

Explicitly, \(h:P\to D\) determines the pullback extension

\[
0\longrightarrow K_c\longrightarrow
\{(x,z)\in P\oplus C:h(x)=c(z)\}
\longrightarrow P\longrightarrow0.
\tag{15}
\]

It splits precisely when \(h\) lifts to a homomorphism \(P\to C\). The pullback construction is additive under Baer sum, so its kernel is exactly the subgroup in (13), proving (14).

The right side is finite by (7) with \(C\) replaced by \(K_c\). Equations (7), (13), and (14) already prove the finite-orbit assertion, with the coarse bound

\[
\#\{\text{orbits}\}
\le
\left|\operatorname{Ext}^1(P,C)\right|
\left|\operatorname{Ext}^1(P,K_c)\right|.
\tag{16}
\]

All groups and maps in this argument are integral. In particular, rational surjectivity has not been substituted for the actual lifting condition in (15).

## Exact count

There is a sharper count. The relevant exact sequence is

\[
\begin{aligned}
\operatorname{Hom}(P,C)&\longrightarrow\operatorname{Hom}(P,D)
\longrightarrow\operatorname{Ext}^1(P,K_c)\\
&\longrightarrow\operatorname{Ext}^1(P,C)
\xrightarrow{c_*}\operatorname{Ext}^1(P,D)
\longrightarrow0.
\end{aligned}
\tag{17}
\]

The final surjectivity is also immediate from (7), since every map \(C/nC\to D/nD\) induced by the surjection \(c\) is surjective. Thus the fiber in (8) is nonempty and has cardinality \(|\ker c_*|\). Every compatible source extension class contributes \(|U(P,c)|\) orbits by (13). Exactness in (17) yields

\[
\begin{aligned}
\#\{\text{orbits for fixed }C,P,c,p,\mathcal E_B\}
&=|\ker c_*|\,|U(P,c)|\\
&=\left|\operatorname{Ext}^1(P,K_c)\right|\\
&=\prod_{\ell=1}^{t}|K_c/n_\ell K_c|.
\end{aligned}
\tag{18}
\]

The zero group has cardinality one in this formula. In particular, if \(P\) is free, there is exactly one orbit for the fixed end data.

For \(K_c\simeq\mathbf Z^k\oplus T\), one may use the numerical bound

\[
\prod_{\ell=1}^{t}|K_c/n_\ell K_c|
\le
\left(\prod_{\ell=1}^{t}n_\ell\right)^k|T|^t.
\tag{19}
\]

If \(C,P,c,p\) vary over finite lists, summing the finite numbers (18) proves the corresponding uniform finite-orbit statement. Their kernels \(K_c\) also belong to a finite list.

## A nonsplit torsion example

The torsion quotient in (14) can be nontrivial even for cyclic middle groups. Take

\[
0\longrightarrow\mathbf Z/4
\xrightarrow{\times2}\mathbf Z/8
\longrightarrow\mathbf Z/2\longrightarrow0
\]

as the source and

\[
0\longrightarrow\mathbf Z/2
\xrightarrow{\times2}\mathbf Z/4
\longrightarrow\mathbf Z/2\longrightarrow0
\]

as the target. Let \(c:\mathbf Z/4\to\mathbf Z/2\) be reduction and let \(p\) be the identity. Both extensions are nonsplit. There are two compatible maps, given on a generator of \(\mathbf Z/8\) by

\[
r_1(1)=1,
\qquad r_3(1)=3
\quad\text{in }\mathbf Z/4.
\]

The source automorphisms fixing its two end groups multiply by \(1\) or \(5\) modulo eight. Both act trivially on either displayed map. Hence there are exactly two orbits, in agreement with

\[
\left|\operatorname{Ext}^1(\mathbf Z/2,\ker c)\right|
=\left|\operatorname{Ext}^1(\mathbf Z/2,\mathbf Z/2)\right|=2.
\]

This example is not needed for the proof, but makes explicit why the integral residual term cannot simply be set to zero.

## Boundary of the surjectivity hypothesis

Integral surjectivity of \(c\) is sufficient, but not necessary for finiteness. If \(c(C)\) has finite index in \(D\), put \(E=D/c(C)\). Factoring \(c\) through its image gives

\[
|U(P,c)|
\le
|\operatorname{Ext}^1(P,K_c)|\,
|\operatorname{Hom}(P,E)|<\infty.
\tag{20}
\]

Indeed, the subgroup \(\operatorname{Hom}(P,c(C))/c\operatorname{Hom}(P,C)\) injects into \(\operatorname{Ext}^1(P,K_c)\), and the quotient of \(\operatorname{Hom}(P,D)\) by \(\operatorname{Hom}(P,c(C))\) injects into \(\operatorname{Hom}(P,E)\). Combined with the finite extension classes (7), this proves finiteness under rational surjectivity as well.

For example, \(c:\mathbf Z\to\mathbf Z\), \(c(x)=2x\), with \(P=\mathbf Z\), gives \(U(P,c)=\mathbf Z/2\); the failure of integral surjectivity creates two orbits, not infinitely many.

By contrast, a missing rational direction can produce unbounded profiles. Let

\[
C=0,
\qquad P=A=\mathbf Z,
\qquad D=B=\mathbf Z,
\qquad Q=0,
\qquad c=0,
\qquad p=0.
\]

Both short exact sequences are fixed, and every

\[
r_n:\mathbf Z\longrightarrow\mathbf Z,
\qquad r_n(x)=nx,
\quad n\ge1,
\tag{21}
\]

is compatible. There are no nontrivial source automorphisms fixing \(P\). Even if arbitrary source automorphisms are allowed, only the sign of \(n\) can change, so the positive \(n\) give infinitely many orbits.

More generally, the free rank of (13) is

\[
\operatorname{rank}U(P,c)
=\operatorname{rank}(P)\,
\operatorname{rank}(D/c(C)).
\tag{22}
\]

Thus for fixed source extension with at least one compatible map, the strict orbit set is finite exactly when \(P\) is finite or \(c\) is rationally surjective. This qualifies the counterexample: nonsurjectivity alone does not imply failure.

## Mayer–Vietoris application

Use an actual enhancement decomposition with collars as in [the enhancement cohomology note](ade-enhancement-cohomology.md):

\[
W=T\cup_A Q_{\mathrm{cap}},
\qquad
M=\partial W=N\cup_E J,
\qquad
A=\bigsqcup_j A_j,
\qquad E=\bigsqcup_j E_j.
\tag{23}
\]

Here \(A_j\) is a mapping torus of an ADE filling \(F\) and \(E_j\) its boundary mapping torus. The caps in this section need not satisfy \(H^1=H^2=0\). Define the actual integral groups

\[
\begin{aligned}
C_W&=\operatorname{coker}\left[
H^1(T;\mathbf Z)\oplus H^1(Q_{\mathrm{cap}};\mathbf Z)
\longrightarrow H^1(A;\mathbf Z)\right],\\
P_W&=\ker\left[
H^2(T;\mathbf Z)\oplus H^2(Q_{\mathrm{cap}};\mathbf Z)
\longrightarrow H^2(A;\mathbf Z)\right],\\
D_M&=\operatorname{coker}\left[
H^1(N;\mathbf Z)\oplus H^1(J;\mathbf Z)
\longrightarrow H^1(E;\mathbf Z)\right],\\
Q_M&=\ker\left[
H^2(N;\mathbf Z)\oplus H^2(J;\mathbf Z)
\longrightarrow H^2(E;\mathbf Z)\right].
\end{aligned}
\tag{24}
\]

Mayer–Vietoris supplies exact extensions

\[
0\longrightarrow C_W\longrightarrow H^2(W;\mathbf Z)
\longrightarrow P_W\longrightarrow0,
\tag{25}
\]

\[
0\longrightarrow D_M\longrightarrow H^2(M;\mathbf Z)
\longrightarrow Q_M\longrightarrow0.
\tag{26}
\]

Restriction gives a morphism from (25) to (26). Its end maps will be denoted \(c:C_W\to D_M\) and \(p:P_W\to Q_M\).

The essential fact is

\[
\boxed{c:C_W\longrightarrow D_M\text{ is surjective}.}
\tag{27}
\]

For each seam, \(H^1(F;\mathbf Z)=H^1(L;\mathbf Z)=0\), where \(L=\partial F\). Pullback from the base circle therefore gives an integral isomorphism

\[
H^1(A_j;\mathbf Z)\xrightarrow{\simeq}H^1(E_j;\mathbf Z).
\tag{28}
\]

The restriction diagram for the first maps in (24) commutes. After identifying the middle groups by the sum of (28), the image of the interior-piece map is contained in the image of the outer-piece map. The induced map on their cokernels is a quotient map, proving (27). This conclusion is integral and independent of how large either cokernel or its torsion is.

Suppose now that:

* The outer boundary \(M=N\cup_EJ\), including its marked faces and their inclusions, is fixed. Thus the entire target extension (26), not merely its abstract end groups, is fixed.
* The marked integral \(H^1\)- and \(H^2\)-diagrams for the interior pieces and interfaces, together with their restrictions to the fixed outer pieces, belong to a finite list.

Taking kernels and cokernels in those finite diagrams gives finite lists of \(C_W,P_W,c,p\). Applying the algebraic theorem to (25)–(27) proves

\[
\boxed{
H^2(W;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\text{ has finitely many source-isomorphism profiles}.
}
\tag{29}
\]

The source middle groups themselves belong to a finite list, by (7). The additional map freedom cannot escape through an unbounded extension shear, because (27) supplies exactly the lifts needed in (12)–(14). If \(P_W\) is free, there is only one profile for each fixed end diagram and target extension.

The marked-diagram hypothesis includes the homomorphisms, not only Betti numbers or abstract cohomology groups. It is not proved here for arbitrary metric caps. It is a sufficient finite-data statement that survives the previously unresolved middle-extension ambiguity.

## Consequence for primitive gluing

Once (29) holds for every complementary component of a fixed smooth core, choose representatives for those finitely many source groups and restriction maps. Integral Mayer–Vietoris for the compact threefold then has one of finitely many gluing kernels. In the Picard-one setting with a nonzero boundary Kähler class, the map from \(H^2(X;\mathbf Z)\) onto that kernel has torsion kernel, so it identifies the free primitive generator with a primitive generator of one of those finitely many kernels. This is the same free-quotient step proved in the [enhancement degree theorem](ade-enhancement-cohomology.md#primitive-degree-bound).

A uniform lower bound on the normalized boundary Kähler class therefore bounds the primitive degree. The extension lemma allows this conclusion to include caps with nonzero second cohomology when their marked low-degree diagrams are controlled. It does not produce that control from curvature bounds or generic ADE tangent cones.

## Source

* The Stacks Project, [Section 12.6, “Extensions”](https://stacks.math.columbia.edu/tag/010I), for the standard extension-class formalism, pushout and pullback, and the six-term exact sequence. The finite-group calculation, exact automorphism action, count, and cap application are proved explicitly above.
