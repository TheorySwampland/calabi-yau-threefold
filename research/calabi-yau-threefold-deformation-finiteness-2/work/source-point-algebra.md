# The point algebra and the marked incidence module

Date: 2026-10-28. Status: new structural criterion and a precise limit of the point-algebra route, awaiting independent review. The preceding pencil notes remain unchanged. This note uses the full derived endomorphism algebra imposed by the actual equivalence, rather than replacing it by tangent dimensions or smoothness of a classical moduli space.

## Scope and conclusion

Retain the actual common-point ideal-kernel equivalence in the bounded parameter sector. Write

\[
\Theta:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad M_x=\Theta(\mathcal O_x),
\qquad P=I_{\mathcal Z}.
\tag{A1}
\]

The full point algebra is

\[
\mathscr A_x=R\operatorname{Hom}_Y(M_x,M_x).
\]

Actual Fourier–Mukai full faithfulness gives a quasi-isomorphism of its dg algebra with \(R\operatorname{Hom}_X(\mathcal O_x,\mathcal O_x)\). It therefore gives much more than the dimensions \((1,3,3,1)\).

The exact conclusions of this route are as follows.

* Every \(\mathscr A_x\) has a formal exterior model. All its intrinsic minimal higher operations \(m_n\), \(n\ge3\), can be zero. The nonzero triple Yoneda trace is an iterated binary product, not a nonzero ternary operation.
* This point algebra reconstructs the completed source deformation ring, including its commutativity relations. It does not reconstruct the kernel incidence by itself. The relative node discriminant belongs to a marked mixed module coupling \(M_x\) to geometric point objects \(\mathcal O_y\).
* In the retained ideal-kernel setting, the universal mixed-Hom complex reconstructs the completed incidence ideal explicitly: its degree-one cohomology has annihilator \(I_{\mathcal Z}\). The selected node's relative \(T^1\) module then recovers its discriminant equation.
* A uniform bound for the length of this reconstructed \(T^1\) module on a generic normal arc is exactly the bounded symbolic-order input of [source-pencil-discriminant.md](source-pencil-discriminant.md). A finite-type family of marked formal presentations supplies such a bound by a Noetherian argument. The unmarked exterior algebra alone does not supply that family.

The supporting [point-formality note](source-point-formality.md) proves the algebra statement, and [source-point-local-model.md](source-point-local-model.md) gives genuine Fourier–Mukai control examples showing why an extra marked nodal family can have arbitrary order while all transported point algebras remain unchanged. Those examples are not counterexamples inside the retained one-dimensional common-point incidence sector.

## Formality comes from the actual regular point

Choose formal parameters at \(x\), so

\[
R_x=\widehat{\mathcal O}_{X,x}
\simeq\mathbf C[[t_1,t_2,t_3]].
\]

Its Koszul resolution of the residue field is

\[
K=(R_x\otimes\bigwedge(e_1,e_2,e_3),
d=\textstyle\sum_i t_i\iota_i),
\qquad |e_i|=-1.
\tag{A2}
\]

Contraction by \(e_i\) is a closed degree-one endomorphism \(\iota_i\) of \(K\). The contractions anticommute. They therefore give a strict dg-algebra map

\[
(\bigwedge T_xX,0)\longrightarrow\operatorname{End}_{R_x}(K).
\tag{A3}
\]

Composing with the Koszul augmentation identifies their products with the usual basis of \(\operatorname{Ext}_{R_x}^{\bullet}(\mathbf C,\mathbf C)\). Hence (A3) is a quasi-isomorphism. Transport through the actual dg Fourier–Mukai functor gives

\[
\boxed{\mathscr A_x\simeq(\bigwedge T_xX,0).}
\tag{A4}
\]

This is also the point-object calculation of [Efimov–Lunts–Orlov, Part III, Definition 5.1 and Proposition 5.2, printed pp. 30–31][elo]. It is not deduced from the numerical Ext pattern.

With a Calabi–Yau volume form fixed, the Serre pairing is the exterior trace pairing

\[
\langle a,b\rangle=\operatorname{tr}(a\wedge b),
\qquad
\operatorname{tr}(v_1v_2v_3)\ne0
\tag{A5}
\]

for a tangent basis. Thus the exterior multiplication and the nonzero triple product really are retained. Their existence is compatible with setting \(m_n=0\) for all \(n\ge3\) in a minimal model. A nonzero ordinary Yoneda product of three tangent vectors must not be confused with \(m_3\).

## What smooth commutative moduli omit

Let \(B\) be an ordinary local Artin algebra, possibly noncommutative. In the exterior model, a degree-one Maurer–Cartan element has the form

\[
\alpha=\sum_i v_i\otimes a_i,
\qquad a_i\in\mathfrak m_B.
\]

Its equation is

\[
\alpha^2=
\sum_{i<j}v_i\wedge v_j\otimes[a_i,a_j]=0.
\tag{A6}
\]

The full point algebra therefore imposes commutator relations. They disappear on commutative test algebras, where the classical three-dimensional deformation base is smooth. The completed associative deformation hull is the commutative power-series ring

\[
\mathbf C\langle\!\langle t_1,t_2,t_3\rangle\!\rangle/
([t_i,t_j])
\simeq\mathbf C[[t_1,t_2,t_3]].
\tag{A7}
\]

The bar-dual formulation and its dg pro-representability are explained in [Efimov–Lunts–Orlov, Part II, Theorem 15.2 and Example 15.3][elo-ii]. Equation (A7) is not an assertion that this ring is free or formally smooth as an associative algebra. Nor does it erase \(\operatorname{Ext}^2\), \(\operatorname{Ext}^3\), or the derived automorphisms of the object.

Consequently, a smooth classical critical locus or an unobstructed commutative Kuranishi map would not by itself justify (A4). In the present problem (A4) is valid because the object is the actual image of a regular point. That stronger fact still leaves the mixed data below to be determined.

## The mixed module reconstructs the actual incidence

Fix \(x\in X\) and \(y\in Y\), and introduce the second point algebra

\[
\mathscr B_y=R\operatorname{Hom}_Y(\mathcal O_y,\mathcal O_y),
\qquad
\mathscr E_{x,y}=R\operatorname{Hom}_Y(M_x,\mathcal O_y).
\tag{A8}
\]

The mixed complex carries composition actions of \(\mathscr A_x\) and \(\mathscr B_y\), with their full compatible higher module operations. This is part of the two-object dg category, rather than of either diagonal algebra alone.

Deform both point objects over their completed point-moduli neighborhoods. The first family is the actual kernel family \(P\) over \(\widehat X_x\), and the second is the usual geometric point family over \(\widehat Y_y\). Their universal mixed-Hom complex is the completed dual kernel

\[
\widehat{\mathscr E}
\simeq R\operatorname{Hom}_{R}(\widehat P,R),
\qquad
R=\widehat{\mathcal O}_{X\times Y,(x,y)}.
\tag{A9}
\]

Indeed, Hom from a perfect family to the universal point family is the dual of its restriction to the moving point. This identifies (A9) directly in the actual geometry. Algebraically it is the universal twisting of the mixed module by the two point deformation parameters; bar/Koszul reconstruction recovers the same complex from the full marked module data.

At a point of the codimension-two lci incidence, write \(I_{\mathcal Z}=(f,g)\) in \(R\). Its ideal resolution and dual are

\[
0\longrightarrow R
\xrightarrow{(-g,f)}R^{\oplus2}
\longrightarrow\widehat P\longrightarrow0,
\qquad
\widehat{\mathscr E}\simeq
[R^{\oplus2}\xrightarrow{(-g,f)^t}R],
\tag{A10}
\]

where the dual complex is in degrees zero and one. It follows that

\[
H^1(\widehat{\mathscr E})\simeq R/(f,g)
\quad\text{up to an invertible factor},
\qquad
\boxed{I_{\mathcal Z}=\operatorname{Ann}_R H^1(\widehat{\mathscr E}).}
\tag{A11}
\]

Thus the completed kernel incidence is explicitly recovered from the universal mixed module. A framing \(I_{\mathcal Z}\to\mathcal O_{X\times Y}\) may be retained, but is not necessary for the annihilator in (A11) once the actual codimension-two ideal property is known.

The underlying fiber of (A10) is very small: at an incidence point its differential is zero, so it has dimensions two and one. Uniformly small ranks therefore do not bound the orders of the entries of its universal differential. Those orders are mixed deformation data.

This reconstruction is coordinate-independent up to the expected formal changes of the two regular point bases and multiplication of local equations by units. These changes preserve the discriminant multiplicity used in the preceding geometric argument.

## The relative node module is the relevant order invariant

At a fixed original node, the selected branch of the relative singular locus has formal local equation

\[
uv=\Delta(z_1,z_2,z_3)
\tag{A12}
\]

after eliminating the source equation with nonzero linear derivative. The formal node normal form is [Stacks, Lemma 53.20.11][node]. The relative deformation module of this hypersurface is

\[
\mathcal T^1_{\mathcal Z/Y}
\simeq
\mathcal O_Y[[u,v]]/(uv-\Delta,u,v)
\simeq\mathcal O_Y/(\Delta)
\tag{A13}
\]

on the selected node branch. Its annihilator recovers the discriminant equation up to a unit. Equations (A11)–(A13) show exactly where this invariant sits in the full marked point problem.

For a reduced fixed parameter curve \(R_0\subset Y\), let \(F=\mathbf C(R_0)\). Its generic normal plane has completed local ring \(F[[s,t]]\). If the first nonzero symbolic discriminant order is \(k\), a generic normal line \((s,t)=(a\tau,b\tau)\), after extending the coefficient field to make \((a:b)\) generic, gives

\[
\boxed{k=
\operatorname{length}_{F(a/b)[[\tau]]}
\left(\mathcal T^1_{\mathcal Z/Y}
\otimes F(a/b)[[\tau]]\right).}
\tag{A14}
\]

The generic choice ensures that the leading homogeneous form of \(\Delta\) does not vanish on that line. This is the finite order whose uniform bound would make the [symbolic-jet support theorem](source-pencil-discriminant.md) applicable.

The criterion is therefore concrete: the missing algebraic bound is a uniform length bound for (A14), extracted from the marked mixed module. It is not a bound on the arity of intrinsic higher products of \(M_x\), which can all vanish in (A4).

## A finite-type marking would give a uniform order

There is a useful sufficient uniformity statement independent of the geometric source of the mixed module.

**Lemma.** Let \(T\) be a Noetherian affine scheme and let

\[
\Delta=\sum_{i,j\ge0}c_{ij}s^it^j
\in\Gamma(T,\mathcal O_T)[[s,t]].
\]

There is an integer \(k_0\) such that every nonzero geometric fiber \(\Delta_t\) has \((s,t)\)-adic order at most \(k_0\).

**Proof.** The ideals generated by the coefficients with \(i+j\le m\) form an increasing chain in the Noetherian coefficient ring. It stabilizes. At a point where some coefficient is nonzero, one of the coefficients before stabilization must be nonzero. Its degree gives the required bound. \(\square\)

The assertion permits identically zero fibers; it only bounds the nonzero ones. Finite affine covers and local trivializations give the corresponding statement for a finite-type family of formal discriminant lines and fixed normal coordinates.

Accordingly, a finite-type family of the marked formal reconstructions (A9), with the node normal forms varying over that same Noetherian base, would supply the uniform order in (A14). The diagonal exterior algebras are already constant and finite-dimensional; their constancy does not establish this boundedness of the marked formal modules. No finite-type family of all such modules has been constructed here.

## Genuine equivalences delimit the unmarked inference

The supporting [local-model note](source-point-local-model.md) gives two controls with actual equivalences.

On a fixed strict projective Calabi–Yau threefold \(V\), the structure sheaf is three-spherical. The ideal of the diagonal defines the autoequivalence

\[
\Phi_{I_\Delta}=T_{\mathcal O_V}[-1],
\qquad \Phi_{I_\Delta}(\mathcal O_p)=I_p.
\tag{A15}
\]

Thus the entire ideal-point family has the true orthogonality, exterior dg endomorphisms, and nonzero cyclic triple pairing transported from points. In one fixed formal coordinate neighborhood, extra marked nodal families \(rs=t^n\) have arbitrary \(n\). Their order is not a function of the unchanged unmarked point algebras. These curves are additional markings, not the incidence fibers of (A15); those fibers have dimension zero.

The note also records the standard pagoda hypersurface

\[
xy=z^2-t^{2n}
\tag{A16}
\]

and its smooth small resolutions. The actual flop equivalence transports a full orthogonal point family, while the marked divisor \(z=0\) has local nodal equation \(x\lambda=-t^n\) on a smooth resolution chart. Thus arbitrary marked order also occurs alongside genuine nontrivial Fourier–Mukai geometry. These targets are nonproper and the flop correspondence kernel is a structure sheaf; the example does not satisfy the retained global ideal-curve common-point package.

The same integer has a separate intrinsic deformation meaning for the exceptional curve in that example. Its two smooth charts have transition \(y=\lambda^2x+2\lambda t^n\). The trivial normal deformation \(t=\tau\) extends through order \(n-1\), but an order-\(n\) lift would require

\[
y_n(\lambda^{-1})-\lambda^2x_n(\lambda)=2\lambda,
\]

which is impossible by comparing Laurent powers. Thus an actual marked curve deformation can have an arbitrarily late obstruction next to fully formal transported points. The two deformation problems concern different objects and should not be identified.

Replacing the flop correspondence kernel by its ideal is also not legitimate. At an ordinary source point that ideal sends the skyscraper to a positive-rank ideal on the nonproper target; all functions pulled back from the affine contraction base act on it. Its endomorphism space is infinite-dimensional, so this replacement already fails full faithfulness on ordinary points. The local-model note records this failure explicitly.

These controls prove the limited statement needed here: exterior multiplication, formality, orthogonality of the transported point family, and the diagonal Calabi–Yau trace do not determine an independently marked nodal discriminant. They do not prove that the actual kernel-derived marking in (A11) is unconstrained. Any successful use of the full equivalence must constrain that coupled marking, rather than manufacture a nonzero pure \(m_3\).

## Remaining research criterion

The full point structure gives a stronger test for a proposed special object than its Ext dimensions or smooth commutative deformation space: its endomorphism dg algebra must have the exterior model (A4), including the binary volume product and the associative commutator relations. That necessary test can reject an arbitrary impure-sheaf model.

For the surviving actual ideal-kernel objects, the same test is already satisfied uniformly. The new actionable target is the marked category generated by \(M_x\), geometric point objects near \(y\), and their mixed composition data. Its universal mixed-Hom complex reconstructs the incidence and the relative node module. A bound for (A14), or a finite-type presentation as in the preceding lemma, would provide the missing bounded symbolic order in the pencil argument.

No such bound has been proved from the equivalence alone. No local model is claimed to violate it while satisfying the full retained proper nodal one-dimensional ideal-kernel incidence. The unrestricted source boundedness and deformation-finiteness problems remain open.

[elo]: https://homepage.mi-ras.ru/~orlov/papers/0702840v3.pdf
[elo-ii]: https://arxiv.org/abs/math/0702839
[node]: https://stacks.math.columbia.edu/tag/0C58
