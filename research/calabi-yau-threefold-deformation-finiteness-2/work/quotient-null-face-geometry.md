# Intersection geometry of a nonbig Chern-null face

Date: 2026-10-28. Status: a common product-ray theorem, a rationality criterion for a large null face, and an actual minimal-face obstruction, awaiting independent review. General rationality of the full nonbig Chern-null face is not proved.

## Result

Let \(Y\) be a smooth projective strict Calabi–Yau threefold, and write

\[
V=N^1(Y)_{\mathbf R},\qquad r=\rho(Y),\qquad
F(D)=D^3,\qquad c(D)=c_2(Y)D,
\qquad
\mathcal C_0=\operatorname{Nef}(Y)\cap\ker c.
\tag{1}
\]

Assume \(c\ne0\). Put \(U=\ker c\), a rational hyperplane, and \(S=\operatorname{span}_{\mathbf R}\mathcal C_0\).

The [null-face reduction](quotient-null-face.md) already handles a big point of \(\mathcal C_0\), and every case where a nonzero rational point is available. The following statements concern the remaining nonbig geometry.

**Theorem A.** Suppose every member of \(\mathcal C_0\) has cube zero and \(\dim S\ge2\). For every ample class \(H\), there is a unique curve class \(\gamma\in N_1(Y)_{\mathbf R}\), normalized by \(H\gamma=1\), such that

\[
DE=(HDE)\gamma
\qquad\text{for all }D,E\in S.
\tag{2}
\]

Here \(\gamma\) is nonnegative on the nef cone, annihilates \(S\), and is a positive multiple of the square of every relative-interior point of \(\mathcal C_0\). The form \((D,E)\mapsto HDE\) on \(S\) is nondegenerate of signature \((1,\dim S-1)\).

**Theorem B.** Under the same hypotheses, \(S\) is rational, and therefore \(\mathcal C_0\) contains a nonzero rational nef class, in either of these situations:

* \(S=U\).
* \(\dim S=r-2\ge3\) and the rational cubic \(F|_U\) is not identically zero.

In the second situation the conclusion uses the nondegenerate quadratic form in Theorem A; it does not assume rationality of the face or of \(\gamma\).

These conclusions produce a fibration by the accepted rational numerical-semiampleness input. They also place every finite free quotient of \(Y\), in arbitrary quotient rank, in the globally bounded rational-null sector of [the companion theorem](quotient-null-face.md#rationality-survives-every-free-quotient).

There is a further finite-orbit version below. Finally, an actual simply connected Calabi–Yau threefold has a four-dimensional nonbig nef face with no nonzero rational point and an irrational common product ray. Its full Chern-null face also contains big rational classes. That distinction is essential: it obstructs rationalizing an arbitrarily chosen minimal face, while leaving the residual full-face question unresolved.

The final specialization lemma also removes the rank-two restriction from the nef-specialization step on a central threefold without divisorial contractions. It uses the second-Chern defect of a persistent small flop, rather than the dimension of a supporting hyperplane.

## Mixed vanishing and numerical dimension

More generally let \(\mathcal K\) be any convex cone of nef real classes on a smooth projective threefold, and suppose \(D^3=0\) for every \(D\in\mathcal K\). For \(D,E,T\in\mathcal K\), all terms in \((D+E+T)^3\) are nonnegative. Hence

\[
DET=0.
\tag{3}
\]

By multilinearity this holds for all \(D,E,T\) in \(S_{\mathcal K}=\operatorname{span}_{\mathbf R}\mathcal K\).

If all nonzero members of \(\mathcal K\) have numerical dimension one, then \(\mathcal K\) is a ray. Indeed, for an ample \(H\), two independent nef classes \(D,E\) with \(D^2H=E^2H=0\) lie on different future null rays of the Lorentz form \(Huv\). Thus \(DEH>0\), and \((D+E)^2H>0\), a contradiction.

Consequently \(\dim S_{\mathcal K}\ge2\) supplies a class of numerical dimension two. Every relative-interior point \(D\) then has numerical dimension two: for a fixed such class \(E\), one can write \(D=\epsilon E+D'\), with \(\epsilon>0\) and \(D'\in\mathcal K\), so \(D^2H\ge\epsilon^2E^2H>0\).

This also explains the limitation of a finite-group average. For

\[
\beta=\sum_{g\in G}g^*\alpha,
\qquad 0\ne\alpha\in\mathcal C_0,
\tag{4}
\]

the class \(\beta\) is nonzero, nef, invariant and Chern-null. If \(\beta^3=0\), every mixed cube among the orbit classes vanishes. If \(\nu(\beta)=1\), the preceding Lorentz argument makes all the orbit classes proportional. The proportionality factors are one, since each group element has finite order and preserves the ray. Thus \(\alpha\) is already invariant; no rationality follows from this observation alone.

## One common product ray

We prove Theorem A in the preceding generality, assuming \(\dim S_{\mathcal K}\ge2\). Put \(S=S_{\mathcal K}\), and choose \(D\) in the relative interior of \(\mathcal K\). Then \(D^3=0\) and \(D^2H>0\).

Consider

\[
q_D(u,v)=Duv.
\tag{5}
\]

The forms \(q_{D+\epsilon H}\) have Hodge-index signature \((1,r-1)\). Taking a limit shows that \(q_D\) has at most one positive eigenvalue; since \(q_D(H,H)>0\), it has exactly one. Its quotient by its radical is therefore a nondegenerate Lorentz space. Moreover \(D\) is not in the radical, because \(q_D(D,H)=D^2H>0\).

Equation (3) gives, for every \(E\in S\),

\[
q_D(D,D)=q_D(D,E)=q_D(E,E)=0.
\tag{6}
\]

In a Lorentz space, a null vector orthogonal to a nonzero null vector is proportional to it. Applying this in the quotient by the radical gives

\[
E\in\mathbf RD+\operatorname{rad}(q_D),
\qquad
DE\in\mathbf RD^2.
\tag{7}
\]

Thus multiplication by each relative-interior \(D\) has rank one on \(S\). The image line is actually independent of \(D\); the following argument makes that point explicit.

Fix \(D_0\) in the relative interior, write \(v_0=D_0^2\ne0\), and define the linear functional \(\lambda:S\to\mathbf R\) by

\[
D_0E=\lambda(E)v_0,
\qquad \lambda(D_0)=1.
\tag{8}
\]

If \(E\in\ker\lambda\), then \(D_0+tE\) remains in the relative interior for all sufficiently small \(t\), and

\[
(D_0+tE)D_0=v_0.
\tag{9}
\]

Its rank-one multiplication image must therefore be \(\mathbf Rv_0\). Subtracting the multiplication map of \(D_0\) shows that \(ET\in\mathbf Rv_0\) for every \(T\in S\). Since \(S=\mathbf RD_0\oplus\ker\lambda\), this proves

\[
\operatorname{span}_{\mathbf R}\{ET:E,T\in S\}=\mathbf Rv_0.
\tag{10}
\]

Normalize \(\gamma=v_0/(Hv_0)\). Intersecting (10) with \(H\) yields (2). Equation (3) gives \(\gamma|_S=0\), and nefness of \(D_0\) makes \(\gamma\) nonnegative on nef divisors.

Finally \(q_H(u,v)=Huv\) is nondegenerate Lorentzian on \(V\), and \(q_H(D_0,D_0)>0\). Any subspace containing a positive vector has nondegenerate Lorentzian restriction: split off that vector and use negative definiteness on its orthogonal complement. This proves the signature assertion of Theorem A. The proof used the intersection theory of the actual nef cone, without assuming that \(q_D\) itself is nondegenerate.

## Rationality for a large face

If \(S=U\), rationality is immediate. Suppose instead that

\[
\dim S=r-2\ge3,\qquad f:=F|_U\not\equiv0.
\tag{11}
\]

Then \(S\) is a hyperplane in the rational vector space \(U\). Let \(\ell\) be a real linear form on \(U\) with \(S=\ker\ell\). Since \(F|_S=0\), polynomial division gives

\[
f=\ell Q,
\tag{12}
\]

where \(Q\) is a real quadratic form. There are two multiplicity cases.

If \(\ell\) has multiplicity at least two in \(f\), its hyperplane is rational. Indeed a nonzero rational cubic has at most one distinct linear factor of multiplicity at least two over \(\overline{\mathbf Q}\). That repeated factor is Galois-invariant. Linear factors of a rational polynomial have algebraic projective coefficients, so this applies to the factor in (12).

Suppose \(\ell\) is simple. Polarizing (12), for \(E,T\in S\) and \(v\in U\) one has

\[
ETv=\frac{\ell(v)}3Q(E,T),
\tag{13}
\]

where \(Q(E,T)\) is the symmetric bilinear form whose diagonal is \(Q(E)\). On the other hand Theorem A gives

\[
ETv=q_H(E,T)\gamma(v).
\tag{14}
\]

Because \(\ell\) is simple, \(Q|_S\not\equiv0\). Choose \(v\in U\) with \(\ell(v)\ne0\). Equations (13)–(14) then force \(\gamma(v)\ne0\) and

\[
Q|_S=
\frac{3\gamma(v)}{\ell(v)}\,q_H|_S.
\tag{15}
\]

Thus \(Q|_S\) is nondegenerate, of rank \(\dim S\ge3\).

If the hyperplane of \(\ell\) were not rational, \(f\in\mathbf Q[U]\) would have a distinct Galois-conjugate linear factor. Its degree is three, so it would split into three linear factors over \(\overline{\mathbf Q}\). The quadratic \(Q\) would consequently be a product of two linear forms. Its restriction to any subspace has rank at most two, contradicting (15). Hence \(S\) is rational in this case as well.

The nonempty relative interior of \(\mathcal C_0\) is open in \(S\). Rational points are dense in a rational subspace, so it contains a nonzero rational class. This completes Theorem B.

The same argument gives a useful rank-four variant. If \(r=4\), \(\dim S=2\), and \(F|_U\ne0\), irrationality of \(S\) requires \(F|_U\) to be a product of three distinct, linearly independent real linear forms. A repeated factor is rational as above. If the other two factors were complex conjugates, their product on the real plane \(S\) would be semidefinite, contrary to the Lorentz signature in (15). Linear dependence of the three factors would make that restriction have rank at most one. In particular, the rank-four case is also settled when \(F|_U\) is not completely split over \(\mathbf C\), or when all of its linear factors are rational.

No conclusion from this factor argument is asserted when \(F|_U\equiv0\), when \(S\) has larger codimension, or in the remaining rank-four split case.

## A finite-orbit criterion

The preceding proofs apply to any convex cone of nef cube-zero classes, so one can use the orbit cone of a finite action directly.

**Corollary.** Let a finite group \(G\le\operatorname{Aut}(Y)\) act freely, let \(0\ne\alpha\in\mathcal C_0\), and put

\[
\beta=\sum_{g\in G}g^*\alpha,
\qquad
S_G=\operatorname{span}_{\mathbf R}\{g^*\alpha:g\in G\}.
\tag{16}
\]

Assume \(\beta^3=0\). Then \(\mathbf R\beta\) is rational if either \(S_G=U\), or

\[
\dim S_G=r-2\ge3,
\qquad F|_U\ne0.
\tag{17}
\]

**Proof.** Vanishing of \(\beta^3\) and nefness make all mixed cubes of the orbit classes zero. Hence the orbit cone satisfies the hypotheses used above, and \(S_G\) is rational under either condition. The Reynolds projection

\[
P_G=\frac1{|G|}\sum_{g\in G}g^*
\tag{18}
\]

is rational on this rational subspace. Its image is exactly \(\mathbf R\beta\), since the average of every orbit generator is \(\beta/|G|\). Thus that line is rational. ∎

Finite étale descent identifies the invariant numerical space with \(N^1(Y/G)_{\mathbf R}\) and respects its rational structure. A nonzero rational multiple of \(\beta\) therefore descends to a rational nef cube-zero class, giving a fibration of the quotient under the accepted input.

This large-orbit criterion has an intrinsic rank restriction. The averaging image of \(S_G\) has dimension one; exactness of finite-group invariants in characteristic zero gives

\[
\dim V^G-1\le\operatorname{codim}_V S_G.
\tag{19}
\]

Thus (17) concerns quotient rank at most three. It supplies a possible rank-three sector without assuming in advance that the real orbit span is rational. Theorem B for the full source face has no corresponding quotient-rank restriction.

## An actual irrational minimal face of numerical dimension two

The common product ray, numerical dimension two, and passage to a minimal face do not individually force rationality. There is an explicit compact example within the strict Calabi–Yau class.

Let \(E=\mathbf C/\mathbf Z[\zeta]\), where \(\zeta=\exp(2\pi i/3)\), and put

\[
A=E^3,\qquad Z=A/\langle\zeta I\rangle,
\qquad \pi:Y=X_3\longrightarrow Z.
\tag{20}
\]

[Oguiso–Sakurai, Theorem 3.4(2-0), printed p. 26](https://arxiv.org/pdf/math/9909175v1), identifies \(Y\) as the smooth simply connected Calabi–Yau crepant resolution, with \(\rho(Y)=36\), and \(\pi\) as a birational \(c_2\)-contraction. In particular \(\pi^*N^1(Z)\) is annihilated by \(c_2(Y)\).

Under the product polarization, put \(K=\mathbf Q(\zeta)\). The Rosati description gives

\[
N^1(A)_{\mathbf Q}=\operatorname{Herm}_3(K),
\qquad
N^1(A)_{\mathbf R}=\operatorname{Herm}_3(\mathbf C),
\tag{21}
\]

with the nef cone equal to the positive-semidefinite Hermitian cone; see [Prendergast-Smith, *The cone conjecture for abelian varieties*, Theorem 4.3](https://arxiv.org/pdf/1008.4509). The scalar \(\zeta I\) acts trivially on this space. Finite quotient pullback therefore identifies \(N^1(Z)\) with the same rational and real spaces, preserving nefness.

Choose

\[
v=(1,\sqrt2,\sqrt3)^t,
\qquad
M_0=I-\frac{vv^*}{6},
\qquad
\Phi_v=\{M\ge0:Mv=0\}.
\tag{22}
\]

The cone \(\Phi_v\) is a face of the positive-semidefinite cone and has real dimension four, being the Hermitian positive-semidefinite cone on \(v^\perp\simeq\mathbf C^2\). The matrix \(M_0\) lies in its relative interior and has rank two. Every member has cube zero, while the relative-interior members have numerical dimension two.

There is no nonzero rational point of \(\Phi_v\). Indeed, if \(M\in\operatorname{Herm}_3(K)\) satisfies \(Mv=0\), each row gives a \(K\)-linear relation among \(1,\sqrt2,\sqrt3\). These three real numbers are \(K\)-linearly independent: separate the real and imaginary parts of a relation over \(\mathbf Q(\sqrt{-3})\) and use their \(\mathbf Q\)-linear independence. Hence \(M=0\).

Pull \(\Phi_v\) back to \(Y\). It is an actual face of \(\operatorname{Nef}(Y)\), and the minimal face containing \(\pi^*M_0\). To see this, the pullback nef cone of the contraction \(\pi\) is itself a face, cut out by vanishing on the exceptional curves. Within it, the positive-semidefinite kernel condition in (22) defines a face. The matrix \(M_0\) is relative interior, so this face is minimal. These identifications respect rational structures.

Its common product ray is irrational as well. The divisor cubic on \(A\) is proportional to the Hermitian determinant. The differential of the determinant at a rank-two matrix is represented by its adjugate. For every rank-two member of \(\Phi_v\), that adjugate is a positive multiple of \(vv^*\). No nonzero real multiple of \(vv^*\) is rational in the trace-dual Hermitian space: its diagonal entries force the scalar to be rational, while an off-diagonal entry then contains a nonzero rational multiple of \(\sqrt2\). If the corresponding product curve ray on \(Y\) were rational, its pairings with \(\pi^*N^1(Z)_{\mathbf Q}\) would make this adjugate functional rational, a contradiction.

There is also no covering family of curves annihilated by the rank-two class. On \(A\), the smooth semipositive form represented by \(M_0\) has kernel the constant complex line \(\mathbf Cv\). If a curve had degree zero, its normalized map to \(A\) would have derivative in that line everywhere. The image of its Jacobian would then be a positive-dimensional abelian subvariety with tangent space contained in \(\mathbf Cv\), hence an elliptic subtorus. Such a subtorus does not exist: the coordinate ratios \(\sqrt2,\sqrt3\) prevent \(\mathbf Cv\) from containing a rank-two period lattice. Thus the class has positive degree on every curve of \(A\), and likewise on every curve of \(Z\). On \(Y\), its zero-degree curves are confined to the exceptional locus. In particular numerical dimension two does not force a positive-dimensional family of null curves through a general point, or a nef-reduction base of dimension two.

The full Chern-null face of \(Y\) also contains the pullbacks of ample classes on \(Z\), which are nef and big. Hence \(Y\) belongs to the already classified big-null sector. The example does not provide an entirely nonbig full Chern-null face without rational points, and no nontrivial free action preserving the irrational face (22) is asserted.

## Nef specialization without a rank bound

**Theorem C.** Let \(\mathscr V\to B\) be a smooth projective family of strict Calabi–Yau threefolds over a connected complex germ. Suppose the distinguished fiber \(V_0\) has no projective divisorial contraction. A rational divisor class \(D\), transported in the family and nef on the generic or very general fiber, is nef on \(V_0\). No Picard-rank bound is imposed.

The same conclusion holds for a rational generic-nef line bundle extended over a smooth projective characteristic-zero trait arising from such an algebraic family, allowing the finite base extension needed to define the bundle.

**Proof.** Choose a relatively ample rational class \(H\), and suppose \(D\) is not centrally nef. The segment \((1-t)H+tD\) first reaches the central nef boundary at

\[
P=(1-t_0)H+t_0D,
\qquad 0<t_0<1.
\tag{23}
\]

The transported class \(P\) is ample on a generic or very general fiber, so \(P^3>0\). The same cube on \(V_0\) makes \(P\) nef and big. Local rational polyhedrality in the big cone makes \(t_0\) rational and supplies a rational nef-big facet through \(P\). Choose a class \(Q\) in that facet's relative interior, defining a primitive birational contraction with contracted-ray covector \(\ell\). Thus \(\ell(P)=0\). The no-divisorial hypothesis makes this contraction small.

We use precisely the deformation-of-small-flops input retained in [the rank-two specialization note](quotient-degree-deformation.md#persistence-of-a-small-wall): a central small flop extends to smooth Kuranishi families, with compatible strict-transform markings of divisor classes. The source is Kollár–Mori, 12.6.2, as used in [Lutz, Proposition 5.4](https://arxiv.org/html/2410.05949v3#S5.SS2). The proof of his Theorem 4.15 explicitly states that a central small contraction gives a type-A flop restricting to flops on the fibers. Pulling the target Kuranishi family back along the induced base isomorphism puts the two smooth families over the same base.

The supporting system of a sufficiently divisible \(Q\) extends after shrinking: line bundles extend because \(H^1(\mathcal O)=H^2(\mathcal O)=0\), and nef-big vanishing and cohomology-and-base-change extend the central basepoint-free system. These are the same local inputs as in the frozen rank-two proof. No divisorial central transformation or Wilson reflection is used here.

In the natural divisor marking, write \(\kappa=c_2(V_0)\) and \(\kappa^+=c_2(V_0^+)\). The actual small-flop formula is

\[
F^+-F=-T\ell^3,
\qquad
\kappa^+-\kappa=2S\ell,
\qquad T,S>0.
\tag{24}
\]

The exact source is [Wilson, arXiv:alg-geom/9707008v4, Proposition 2.1, equations (2.1.1)–(2.1.2) and their local-splitting proof](https://arxiv.org/pdf/alg-geom/9707008v4). On both smooth families the cubic and Chern tensors are locally constant. Consequently the nearby transformation is nontrivial, since its cubic defect in this marking is nonzero, while

\[
(\kappa_b^+-\kappa_b)(P_b)
=(\kappa^+-\kappa)(P)=0.
\tag{25}
\]

On a fiber where \(D_b\) is nef, \(P_b\) is ample. Apply the same local flop calculation on that fiber. If its contracted classes are no longer assumed to lie on a single global numerical ray, keep them separately. The formula is a sum of the local contributions:

\[
(\kappa_b^+-\kappa_b)(P_b)
=2\sum_{\beta}n_\beta(P_b\beta)>0.
\tag{26}
\]

Here \(n_\beta\) are the nonnegative numbers of ordinary \((-1,-1)\)-curves in the local splitting calculation, at least one is positive for a nontrivial small flop, and every contributing class has positive degree against the ample \(P_b\). The multi-class formula follows by summing the local calculation in Wilson's proof; it requires no identification with sheaf-counting invariants and no rank bound. Equation (26) contradicts (25).

For the trait formulation, extend the generic line bundle after finite base change by closing a Cartier divisor in the regular smooth total space. Cubes, mixed intersections and Chern degrees are constant. The central class \(Q\) and its relative flop are obtained after completion and the same deformation-of-small-flops base change used in the retained trait argument. Equations (24)–(26) then apply unchanged on geometric fibers. This proves the specialization assertion. ∎

The point replacing the rank-two argument is the vanishing of the transported Chern defect on \(P\), together with positivity on every actual generic flopping class. No assertion that \(P^\perp\) is one-dimensional, or that an individual contracted curve persists with a prescribed marked homology class, is required.

## Remaining geometric issue

Theorems A and B turn mixed vanishing into a rigid intersection pattern and, in the stated large-face range, an actual rational nef class. The finite-orbit corollary makes the averaged ray rational under an additional dimension hypothesis. These are geometric deductions on the source, and the retained norm argument then handles every finite free quotient. Theorem C allows a supplied rational generic-nef class to specialize on a quotient without divisorial contractions in arbitrary rank; it does not create the rational class or bound higher-rank divisorial sectors.

For smaller spans or the stated cubic exceptions, the common curve ray and the face span can still lack a proved rational structure. The compact example shows why a chosen minimal face and numerical dimension alone do not supply that structure or a lower-dimensional nef reduction.

The full residual question includes the rational-point problem formulated in [Oguiso, arXiv:2407.17297v1, Question 0.9 and Proposition 0.11](https://arxiv.org/pdf/2407.17297v1), under his simply connected strict-CY3 convention. The accepted rational semiampleness theorem supplies the fibration after a rational nef class has been found. Neither that theorem nor the intersection identities here are a general construction of such a class from an arbitrary nonzero real Chern-null face.
