# Spinor linkage at an arbitrary finite rank-six vertex

Batch-forty-one completion: [geometric strict Serre branches](linked-curve-nonplane-valuation-bound.md) and a separate [intrinsic two-kernel proof](two-kernel-nonplane-valuation-bound.md) give v(I)≤2m v(𝔪) for every nonplane Rees divisor, without any hull-generator or initial-base condition. The total nonplane charge is at most 91,125. The [entire smooth connected curve vertex](smooth-curve-vertex-degree-bound.md) is also bounded, with H³≤123. General positive-dimensional schemes and production of a useful quadric remain open.

Batch-forty advance: [any hull with at most three generators](three-generator-spinor-valuation-bound.md) gives nonplane normalized order at most 2m, containing the free and split-product classes. The [unrestricted CI partition theorem](linked-curve-order-bound.md) gives ordinary vertex order at most twelve. The residual finite case needs both hulls to have at least four generators and a nonreduced or positive-dimensional initial base. A separate [smooth curve-base calculation](smooth-vertex-curve-spinor-defect.md) records the new defect terms and explicit extra global hypotheses.

Batch-thirty-nine advance: [split-product vertices](split-product-vertex-valuation-bound.md), including two nonfree hulls, and [finite reduced initial base schemes](reduced-initial-base-spinor-charge-bound.md) join the free-hull bounded subclass; mixtures retain C(48,91,125). The [conductor-idempotent theorem](linked-curve-order-bound.md) gives ordinary order at most twenty-one unconditionally. Deep nonplane charge remains open in the two-nonfree, nonsplit case with nonreduced or positive-dimensional initial base scheme.

Batch-thirty-eight advance: [one free hull](free-spinor-nonplane-valuation-bound.md) gives v(I)/v(m)≤2m and total nonplane charge at most 91,125. The complementary [ordinary-initial theorem](ordinary-initial-spinor-charge-bound.md) gives m≥2h−2 without a free hull and permits the same global bound for mixtures. The remaining finite local case has two nonfree hulls and residual base points on the ordinary exceptional plane.

## Status

This note removes the complete-intersection and positive-Jacobian assumptions from the spinor-defect calculation. The new local identity expresses Samuel multiplicity minus the two spinor defects as twice an intersection length of linked Cohen–Macaulay curves. The global curve argument works with a torsion-free dualizing sheaf and does not require a Gorenstein curve.

These results give moving volume at most \(48\), total local intersection length at most \(22\), and at most \(22\) non-complete-intersection vertices. The subsequent [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md) proves that the image is automatically three-dimensional under the setting below, including when every vertex needs six generators. No bound for the nonplanar exceptional charge of a completely arbitrary local ideal is claimed.

These are new research deductions pending independent mathematical review. The established four-section lemma on the smooth projection resolution is used as an input; unchanged proofs are not re-audited.

## Setting

Let \(X\) be a smooth strict Calabi–Yau threefold over \(\mathbb C\), with

\[
\operatorname{Pic}(X)=\mathbb Z[H],\qquad H\text{ primitive and very ample},
\qquad d=H^3,\qquad c=c_2(X)H.
\tag{1}
\]

Suppose the embedding lies on a rank-six quadric. Its six nonvertex coordinates span \(W\subset H^0(X,H)\), and their base ideal \(I\) has finite support \(Z\). No condition is imposed on the Jacobian or the number of minimal generators of \(I_p\). Write

\[
\mu_p=e(I_p,\mathcal O_{X,p}),\qquad \mu=\sum_{p\in Z}\mu_p.
\tag{2}
\]

On a smooth resolution of the normalized blow-up, write

\[
I\mathcal O_Y=\mathcal O_Y(-D),\qquad
L=\pi^*H-D,\qquad f:Y\longrightarrow Q^4=\operatorname{Gr}(2,4).
\tag{3}
\]

By the [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md), the global projection satisfies

\[
\dim T=3,\qquad T=f(Y)\in|\mathcal O_{Q^4}(A)|,
\qquad e=[\mathbb C(X):\mathbb C(T)].
\tag{4}
\]

Nondegeneracy gives \(A\ge2\). The capitalization distinguishes this degree from local Plücker coordinates below. Let \(E,F\) be the two reflexive spinor extensions on \(X\), with defect lengths labeled by

\[
\alpha_p=\ell\mathcal Ext^1(F,\mathcal O_X)_p,\qquad
\beta_p=\ell\mathcal Ext^1(E,\mathcal O_X)_p,
\qquad N_p=\alpha_p+\beta_p.
\tag{5}
\]

Put \(\alpha=\sum\alpha_p\), \(\beta=\sum\beta_p\), and \(N=\alpha+\beta\).

## Result

A general compatible pair of spinor sections gives integral Cohen–Macaulay curves \(C_\alpha,C_\beta\). Their intersection \(\Gamma\) is finite. Set

\[
m_p=\ell\mathcal O_{\Gamma,p},\qquad M=\sum_{p\in Z}m_p.
\tag{6}
\]

Then the pointwise identity is

\[
\boxed{\mu_p=N_p+2m_p.}
\tag{7}
\]

The local proof only needs a general compatible pair of Cohen–Macaulay Serre curves and their generic reducedness; those properties hold for the general sections used here. In particular, (7) does not use the Chern range, normality of \(T\), or a local complete-intersection hypothesis.

If \(c\ge2d\), the global conclusions are

\[
\boxed{
4\le L^3=d-\mu=2Ae\le48,\qquad
\mu-N=2M\le44,\qquad M\le22.
}
\tag{8}
\]

Moreover, \(m_p=0\) exactly when \(I_p\) is a complete intersection. Hence there are at most \(22\) non-complete-intersection vertices. The statements allow every vertex to have zero Jacobian.

The established [finite-center numerical envelope](finite-center-numerical-envelope-bound.md) can now be applied as soon as the nonplanar exceptional charge is bounded. The [determinantal zero-Jacobian note](determinantal-zero-jacobian-vertex-bound.md) supplies one such subclass. A uniform charge estimate for every local ideal remains a separate problem.

## Reflexive kernel and finite defect

Work at a vertex over the regular local ring \(R=\mathcal O_{X,p}\), or its completion. Let \(P\) be the alternating \(4\times4\) Plücker matrix and \(P^\#\) its complementary matrix. Then

\[
PP^\#=P^\#P=0.
\]

Both matrices have rank two away from the closed point. Their kernels

\[
K=\ker P,\qquad K'=\ker P^\#
\]

are rank-two reflexive modules. Indeed, each is a second syzygy over the regular ring, and it is locally free off the closed point. Consequently each has projective dimension at most one. The two homology modules

\[
Q=K'/\operatorname{im}P,\qquad Q'=K/\operatorname{im}P^\#
\tag{9}
\]

have finite length.

For clarity, split the first sequence into

\[
0\longrightarrow K\longrightarrow R^4\longrightarrow B\longrightarrow0,
\qquad
0\longrightarrow B\longrightarrow K'\longrightarrow Q\longrightarrow0.
\]

Finite-length modules over \(R\) have no extension groups against \(R\) below degree three. Since \(\operatorname{pd}K'\le1\), dualizing gives

\[
\operatorname{Ext}^1_R(K,R)
\cong\operatorname{Ext}^2_R(B,R)
\cong\operatorname{Ext}^3_R(Q,R).
\tag{10}
\]

The last module is the Matlis dual of \(Q\), so its length is \(\ell Q\). Interchanging the matrices gives the other equality. Thus the finite homology defects and the first extension defects agree in length without any local normal form.

Globally, the canonical maps consequently give

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4\longrightarrow E
\longrightarrow Q_\alpha\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4\longrightarrow F
\longrightarrow Q_\beta\longrightarrow0,
\tag{11}
\]

where \(\ell Q_\alpha=\alpha\) and \(\ell Q_\beta=\beta\). In these labels,

\[
\det E=\det F=\mathcal O_X(H),\qquad
c_3(E)=\beta,\qquad c_3(F)=\alpha,
\]

\[
c_2(E)H=\frac{d+\beta-\alpha}{2},\qquad
c_2(F)H=\frac{d+\alpha-\beta}{2}.
\tag{12}
\]

For example, the identity \(c_3(F)=\ell\mathcal Ext^1(F,\mathcal O_X)\) follows by comparing the Chern character of the derived dual with \(F^*\cong F(-H)\). Using that correction in (11), rather than treating the reflexive sheaf as locally free, gives the remaining formulas. Riemann–Roch then gives

\[
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4.
\tag{13}
\]

## Global section calculation

Set

\[
r=h^0(H)=\frac{2d+c}{12},\qquad
k=\frac{d-N}{4},\qquad u=h^0(E)-4,\qquad v=h^0(F)-4.
\tag{14}
\]

The established four-section lemma applies to the two pulled-back spinor bundles \(\mathcal A,\mathcal B\) on \(Y\). Its relevant hypotheses are the three-dimensional nondegenerate image, primitivity of \(H\), and

\[
c_2(\mathcal A)L=c_2(\mathcal B)L=Ae>0.
\]

Thus \(h^0(\mathcal A)=h^0(\mathcal B)=4\). The argument and these precise inputs are recorded in the projection-dimension and canonical-section portion of [the positive-Jacobian spinor note](nonzero-jacobian-vertex-spinor-bound.md). That argument does not use its local product normal form.

Let \(E',F'\) be the images of the canonical maps in (11). Canonical sections lift to \(\mathcal A,\mathcal B\), giving \(h^0(E')=h^0(F')=4\). Cohomology of (11) and Serre duality give

\[
H^1(E^*)=H^1(F^*)=0,\qquad
h^2(E)=v,\qquad h^2(F)=u,
\]

\[
h^3(E)=h^3(F)=0,\qquad
b=h^1(E)=h^1(F)\ge0,
\qquad r-4=k+u+v-b.
\tag{15}
\]

In particular, \(k=r-\chi(E)\) is an integer. There is also a useful proof of its positivity that is independent of the multiplicity identity.

Neither hull has a subpencil. If two independent sections of \(E\) were generically dependent, their saturation would be \(\mathcal O_X(tH)\) with at least two sections, so \(t\ge1\). The canonical sections generically generate the quotient, forcing \(1-t\ge0\). Hence \(t=1\), and the quotient gives a nonzero map \(E\to\mathcal O_X\). This is impossible: a section of \(E^*\) is a fixed universal-kernel vector and would put \(T\) in a spinor plane. The same proof applies to \(F\).

For \(n=h^0(E)\), the kernel of

\[
\bigwedge^2H^0(E)\longrightarrow H^0(H)
\]

therefore contains no nonzero decomposable vector. Its projectivization is disjoint from \(\operatorname{Gr}(2,n)\), of dimension \(2n-4\). The projective dimension theorem gives image dimension at least \(2n-3\). Applying this to both hulls gives

\[
r\ge2u+5,\qquad r\ge2v+5,
\qquad u+v\le r-5,
\qquad \boxed{k\ge b+1\ge1.}
\tag{16}
\]

## Integral Cohen–Macaulay Serre curve

A general canonical section of \(F\) has no divisorial zero and gives

\[
0\longrightarrow\mathcal O_X\longrightarrow F
\longrightarrow I_{C_\alpha}(H)\longrightarrow0.
\tag{17}
\]

Here is the local depth argument that replaces the complete-intersection normal form. At a vertex, the quotient of a depth-at-least-two reflexive module by the indicated copy of \(R\) has depth at least two. Away from the vertices it is an ideal sheaf, by general-section Bertini. Any torsion would therefore be supported at finitely many points, which the depth bound excludes. Its double dual is the determinant line bundle, so it is \(I_C(H)\). The same depth bound makes \(C\) a Cohen–Macaulay curve. This is also the reflexive Hartshorne–Serre correspondence stated in [Vermeire, *Stable reflexive sheaves on smooth projective 3-folds*, Theorem 1](https://people.se.cmich.edu/verme1pj/reflexivesheaves.pdf#page=3).

The pulled-back section on \(Y\) has a smooth nonempty zero curve \(\widetilde C\), because \(\mathcal B\) is globally generated and \(c_2(\mathcal B)L=Ae>0\). The universal sequence and the four-section lemma give \(H^1(Y,\mathcal B^*)=0\). Also \(H^1(Y,\mathcal O_Y)=0\), and Kawamata–Viehweg vanishing for nef and big \(L\) gives \(H^2(Y,\mathcal O_Y(-L))=0\). The Koszul sequence therefore shows that \(\widetilde C\) is connected. It is smooth and thus irreducible.

A general spinor plane meets the finitely many exceptional divisor images in dimension at most zero. The zero curve has a point outside the exceptional locus, and its image consequently has irreducible support and is generically smooth. Since \(C\) is Cohen–Macaulay, it is integral. The same construction gives \(C_\beta\) from \(E\).

Dualizing (17) gives

\[
0\longrightarrow\mathcal O_{C_\alpha}
\xrightarrow{\sigma_\alpha}\omega_{C_\alpha}(-H)
\longrightarrow T_\alpha\longrightarrow0,
\qquad \ell(T_\alpha)_p=\alpha_p.
\tag{18}
\]

The dualizing sheaf is torsion-free of rank one. It need not be invertible, and \(\sigma_\alpha\) need not define a Cartier divisor. Formula (18), rather than an effective Cartier divisor, is the required replacement.

For the section count, apply global \(\operatorname{Hom}(-,\mathcal O_X)\) first to \(0\to F'\to F\to Q_\beta\to0\) and then to \(0\to E^*\to\mathcal O_X^4\to F'\to0\). The first and second extension groups of \(Q_\beta\) vanish, and \(H^1(\mathcal O_X)=0\), so \(\operatorname{Ext}^1_X(F,\mathcal O_X)\cong H^0(E)/\mathbb C^4\). Applying global duality to (17) then gives an exact sequence from \(\mathbb C\) to \(\operatorname{Ext}^1_X(I_C(H),\mathcal O_X)\) to this \(u\)-dimensional group. The middle group is \(H^0(\omega_C(-H))\): the only possible additional terms are \(H^1(\mathcal O_X(-H))\) and \(H^2(\mathcal O_X(-H))\), both zero by Kodaira vanishing and Serre duality. Thus

\[
h^0\bigl(\omega_{C_\alpha}(-H)\bigr)=u+1.
\tag{19}
\]

The numerical data are

\[
\deg H|_{C_\alpha}=2k+\alpha,\qquad
p_a(C_\alpha)=k+\alpha+1,\qquad
h^0(H|_{C_\alpha})=k+u+1.
\tag{20}
\]

Indeed, the first identity is (12). Taking Euler characteristics in (18), with Serre duality on the Cohen–Macaulay curve, gives the genus identity, and Riemann–Roch gives the section identity. The second curve exchanges \((\alpha,u)\) with \((\beta,v)\).

## Genus bound without Gorensteinness

Multiplication

\[
H^0(H|_{C_\alpha})\otimes H^0(\omega_{C_\alpha}(-H))
\longrightarrow H^0(\omega_{C_\alpha})
\]

has no zero products: the curve is integral and the dualizing sheaf is torsion-free of rank one. The Hopf dimension inequality, obtained by applying the projective dimension theorem to the Segre variety, gives \(\alpha\ge2u\).

If \(u>0\) and \(\alpha\le3u-1\), set

\[
s=k+u,\qquad \delta=\alpha-2u.
\]

By (16), \(s\ge2\) and \(0\le\delta\le u-1\le s-2\). The complete very ample system \(H|_{C_\alpha}\) embeds the integral curve in \(\mathbb P^s\) with degree \(2s+\delta\). Castelnuovo's arithmetic-genus bound gives

\[
p_a(C_\alpha)\le s+2\delta+1.
\]

The usual division of the degree minus one by \(s-1\) has quotient two, except at \(\delta=s-2\), where quotient three and remainder zero give the same value. But (20) gives \(p_a=s+u+\delta+1>s+2\delta+1\), a contradiction. The bound applies to integral singular curves; see the introduction of [Lee–Park, *Genus bound of curves on surfaces of almost minimal degree*](https://www.sciencedirect.com/science/article/abs/pii/S0022404925000301).

Therefore

\[
\alpha\ge3u,\qquad \beta\ge3v.
\tag{21}
\]

Combining (14), (15), and (21) gives

\[
d-3(r-4)
=k+3b+(\alpha-3u)+(\beta-3v)\ge k.
\]

If \(c\ge2d\), then \(r\ge d/3\), and consequently

\[
\boxed{1\le k\le12,\qquad d-N=4k\le48.}
\tag{22}
\]

This conclusion already precedes the multiplicity comparison. Also \(b\le11\), and the same equation gives \(0\le c-2d\le44\).

## Compatible plane and linked curve

Choose a general line \(\lambda\subset Q^4\). It lies in a unique plane of each chirality, denoted \(\Pi_\alpha,\Pi_\beta\), and these planes meet along \(\lambda\). Their incidence parameter space dominates each spinor-plane parameter space, so both associated sections can be chosen general in the preceding arguments.

After a constant Plücker change, write

\[
a=p_{12},\quad b=p_{13},\quad c_0=p_{14},\quad
d_0=p_{23},\quad e_0=p_{24},\quad f_0=p_{34},
\]

\[
af_0-be_0+c_0d_0=0,
\qquad
\Pi_\alpha=(a,b,c_0),\qquad
\Pi_\beta=(a,b,d_0),\qquad
\lambda=(a,b,c_0,d_0).
\tag{23}
\]

The curves \(C_\alpha,C_\beta\) are the Cohen–Macaulay closures of the inverse images of these planes. The complete-intersection curve

\[
\mathcal W=V_X(a,b)
\]

has their union as its support. There are no additional isolated components, since \(\mathcal W\) is Cohen–Macaulay. A general plane meets the finite-map étale locus of \(T\), so \(\mathcal W\) is reduced at the generic point of each curve. A generically reduced Cohen–Macaulay curve is reduced. Hence

\[
\mathcal W=C_\alpha\cup C_\beta
\quad\text{scheme-theoretically},\qquad
I_{\mathcal W}=I_{C_\alpha}\cap I_{C_\beta}.
\tag{24}
\]

The curves are distinct and have no common component: their common image lies on the general line \(\lambda\), which meets \(T\) in finitely many points. Thus \(\Gamma=C_\alpha\cap C_\beta\) is finite.

This reducedness step matters. Merely knowing that the two spinor planes have the expected supports would not justify the linkage or the length identity.

## Linkage and canonical section

Because \(\mathcal W\) is a complete intersection of two members of \(|H|\),

\[
\omega_{\mathcal W}=\mathcal O_{\mathcal W}(2H).
\]

Duality for \(C_\alpha\subset\mathcal W\), and (24), give

\[
\omega_{C_\alpha}(-2H)
\cong\mathcal Hom_{\mathcal W}(\mathcal O_{C_\alpha},\mathcal O_{\mathcal W})
\cong I_{\Gamma,C_\alpha}.
\tag{25}
\]

For the second identification, the homomorphism module is the annihilator of the ideal of \(C_\alpha\) in \(\mathcal W\), namely the ideal of the residual curve \(C_\beta\). Its restriction to \(C_\alpha\) is injective because the two ideals have zero intersection in the reduced union; its image is exactly the intersection ideal. Equivalently, the first identification follows by applying change of rings to the two-term Koszul resolution of \(\mathcal W\), so no Gorenstein assumption on \(C_\alpha\) is involved.

Under (25), the canonical section in (18) maps to \(d_0|_{C_\alpha}\), up to a nonzero constant sign:

\[
\mathcal O_{C_\alpha}
\xrightarrow{\sigma_\alpha}\omega_{C_\alpha}(-H)
\lhook\joinrel\longrightarrow\mathcal O_{C_\alpha}(H),
\qquad 1\longmapsto d_0.
\tag{26}
\]

Here is a direct check of the scalar, including the determinant factor. On the chart \(d_0\ne0\), let \(v_i\) be column \(i\) of \(P\). The two columns \(v_2,v_3\) form a frame for the relevant spinor hull, and

\[
v_1=\frac{b}{d_0}v_2-\frac{a}{d_0}v_3,
\qquad v_2\wedge v_3=d_0\cdot(\text{the }H\text{ frame}).
\]

The quotient map in the Serre sequence is therefore \((x,y)\mapsto ax+by\). Its kernel section is \((b/d_0,-a/d_0)\), so its extension class relative to the Koszul presentation of \((a,b)\) is \(\pm d_0\). This is exactly the image in (26). Equality on this dense chart extends across the curve because its dualizing sheaf is torsion-free. The other chirality gives \(c_0|_{C_\beta}\).

Combining (18), (25), and (26), and trivializing \(H\) at a vertex, gives

\[
\ell\bigl(\mathcal O_{C_\alpha,p}/d_0\bigr)=\alpha_p+m_p,
\qquad
\ell\bigl(\mathcal O_{C_\beta,p}/c_0\bigr)=\beta_p+m_p.
\tag{27}
\]

Indeed, \(\omega_{C_\alpha}(-H)/\sigma_\alpha\mathcal O_C\) is identified with \(I_{\Gamma,C}/d_0\mathcal O_C\), and the latter sits in the exact sequence with \(\mathcal O_C/d_0\) and \(\mathcal O_\Gamma\).

## Samuel multiplicity as a local intersection

The line \(\lambda\) may be chosen to avoid every exceptional surface image. Each such image has dimension at most two, whereas a general line on the four-dimensional homogeneous quadric avoids a fixed surface. There are only finitely many images.

The three elements

\[
J_p=(a,b,c_0+d_0)\subset I_p
\tag{28}
\]

then form a reduction of \(I_p\). To see this on the fiber algebra, their common zero in \(Q^4\) has support \(\lambda\): setting \(a=b=0\) gives \(c_0d_0=0\), and imposing \(c_0+d_0=0\) forces both to vanish. Thus these three degree-one elements have no common zero in \(\operatorname{Proj}\mathcal F(I_p)\). The quotient fiber algebra is finite-dimensional, so for sufficiently large \(n\),

\[
I_p^{n+1}=J_pI_p^n+\mathfrak m_pI_p^{n+1}.
\]

Nakayama gives \(I_p^{n+1}=J_pI_p^n\). Hence \(J_p\) is a reduction. It is generated by a regular sequence, and

\[
\mu_p=\ell R/(a,b,c_0+d_0).
\tag{29}
\]

Locally, (24) gives the exact sequence

\[
0\longrightarrow\mathcal O_{\mathcal W,p}
\longrightarrow\mathcal O_{C_\alpha,p}\oplus\mathcal O_{C_\beta,p}
\longrightarrow\mathcal O_{\Gamma,p}\longrightarrow0.
\]

Multiplication by \(c_0+d_0\) is injective on the first three one-dimensional rings. On the first curve it equals \(d_0\); on the second it equals \(c_0\). For the finite-length last module, the kernel and cokernel of multiplication have equal length. Taking the resulting Euler characteristic therefore gives

\[
\mu_p
=\ell\bigl(\mathcal O_{C_\alpha,p}/d_0\bigr)
+\ell\bigl(\mathcal O_{C_\beta,p}/c_0\bigr)
=\alpha_p+\beta_p+2m_p.
\tag{30}
\]

This proves (7), including the sign and the factor of two. It identifies the nonnegative correction as an actual finite intersection length, rather than a formally defined difference of invariants.

## Global intersection budget

A general line \(\lambda\) also avoids the singular and branch loci relevant to the generically finite projection. Those are contained in surfaces in \(Q^4\). It meets \(T\) in \(A\) reduced points, each with \(e\) distinct preimages. Thus

\[
\ell\Gamma=Ae+M.
\tag{31}
\]

There is a second computation. Adjunction gives \(p_a(\mathcal W)=d+1\). Taking Euler characteristics of the reduced-union sequence and using (20) gives

\[
\ell\Gamma
=p_a(\mathcal W)-p_a(C_\alpha)-p_a(C_\beta)+1
=2k.
\tag{32}
\]

Consequently,

\[
2k=Ae+M,\qquad
d=N+2M+2Ae,\qquad
L^3=d-\mu=2Ae.
\tag{33}
\]

The last equality also follows from the standard moving-intersection formula for a finite base ideal. Equations (22) and (33) prove (8): \(Ae\ge2\), so \(M\le22\), \(Ae\le24\), and \(e\le12\). The moving volume need not be divisible by four; it is \(4k-2M\).

The construction makes \(m_p=(\mu_p-N_p)/2\) independent of the general compatible pair, even though the individual curves vary.

## Detection of a complete-intersection vertex

If \(m_p=0\), the two curves do not both pass through \(p\). For the curve that is absent, its Serre sequence is locally

\[
0\longrightarrow R\longrightarrow G\longrightarrow R\longrightarrow0.
\]

It splits, so that spinor hull is free and the chosen canonical section is unimodular. The canonical map \(R^4\to G\cong R^2\) can therefore be put, by invertible row and column operations, in the form

\[
\begin{pmatrix}
1&0&0&0\\
0&u_1&u_2&u_3
\end{pmatrix}.
\]

Its maximal minors are the original Plücker ideal up to invertible changes, hence \(I_p=(u_1,u_2,u_3)\). Since it is primary in a regular three-dimensional local ring, these generators form a regular sequence.

Conversely, the accepted [arbitrary complete-intersection local normal form](arbitrary-complete-intersection-vertex-spinor-bound.md) makes one hull free with a unimodular canonical generator. Its general canonical section avoids the vertex, so \(m_p=0\). Therefore

\[
m_p=0\iff I_p\text{ is a complete intersection},
\qquad
\#\{p:I_p\text{ is not a complete intersection}\}\le M\le22.
\tag{34}
\]

## Projection dimension

An elementary sufficient condition is that even one vertex ideal needs at most five minimal generators. Its reduced exceptional fibre maps into a hyperplane of \(\mathbb P^5\) and has image dimension two. A two-dimensional \(T\) would then be degenerate. An empty base scheme also gives \(\dim T=3\), since the defining line bundle is ample.

The subsequent [finite-base theorem](finite-base-primitive-projection-dimension.md) handles the remaining six-generator case by a different argument. A hypothetical surface image has a rational resolution with a unimodular divisor lattice. Pushing divisors back to \(X\) produces an integral nef square-zero class whose null curves are precisely the exceptional curves, while an effective positive multiple has positive hyperplane intersection. This is impossible. Thus (4), and consequently (8) and (34), hold for every finite vertex scheme in the stated setting.

## Remaining charge problem

The new local quantity is the Artinian intersection

\[
m_p=\ell\bigl(R/(I_{C_\alpha,p}+I_{C_\beta,p})\bigr).
\tag{35}
\]

It has a total budget of \(22\) in the stated global range. This suggests a precise next question: can the nonplanar part of the Samuel charge be bounded by a function of these intersection lengths, using the linkage ideals or their conductor, while allowing the planar charge to grow?

The companion determinantal exploration provides local families with fixed \(m_p\) and unbounded total Samuel multiplicity, so a bound for the entire \(\mu_p\) is not the appropriate target. The desired estimate concerns only exceptional components whose images are not planes. No such general estimate is proved in this note. If it is obtained, the numerical envelope and the subsequent projection-dimension theorem would finish the degree bound for every finite vertex scheme in this rank-six setting.
