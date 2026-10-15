# Spinor bound for an arbitrary finite complete-intersection vertex

Batch-thirty-six extension: [general spinor linkage](arbitrary-finite-vertex-spinor-linkage-bound.md) proves the moving-volume bound for arbitrary finite vertices with three-dimensional image, identifies the excess as twice a local curve-intersection length, and detects complete intersections by zero excess. The complete-intersection degree conclusion below remains unchanged; [a determinantal zero-Jacobian subclass](determinantal-zero-jacobian-vertex-bound.md) now also has a bounded nonplane charge.

## Status

This note removes the positive-Jacobian hypothesis from the finite complete-intersection vertex calculation. The three local generators may all have order at least two. The resulting moving-volume bound combines with [the finite-center numerical envelope](finite-center-numerical-envelope-bound.md) to give qualitative degree boundedness for every finite complete-intersection rank-six vertex scheme in the stated primitive Picard-one and Chern range, without a normality assumption on the projection image.

A second result gives the explicit bound \(d\le3504\) for a concrete zero-Jacobian subclass with normal image and three generators of equal order whose initial forms have no common projective zero.

These are new research results pending independent mathematical review. The previously established global canonical-section and integral-curve arguments are used after checking their new local hypotheses; unchanged proofs are not re-audited.

## Global setting

Let \(X\) be a smooth strict Calabi–Yau threefold over \(\mathbb C\), with

\[
\operatorname{Pic}(X)=\mathbb Z[H],\qquad H\text{ primitive and very ample},
\qquad d=H^3,\qquad c=c_2(X)H.
\tag{1}
\]

Suppose the embedding lies on a rank-six quadric. Let \(W\subset H^0(X,H)\) be its six nonvertex coordinates, and let \(I\) be their base ideal. Assume the base scheme \(Z\) is finite and locally a complete intersection. Thus at every base point

\[
I_p=(u_1,u_2,u_3)\subset R=\widehat{\mathcal O}_{X,p},
\qquad u_1,u_2,u_3\text{ form a regular sequence}.
\tag{2}
\]

No generator is required to have a nonzero differential. Put

\[
\ell=\operatorname{length}(Z)=\sum_p\operatorname{length}(R/I_p).
\tag{3}
\]

Resolve the projection on a smooth projective model

\[
\pi:Y\longrightarrow X,
\qquad I\mathcal O_Y=\mathcal O_Y(-D),
\qquad L=\pi^*H-D,
\qquad f:Y\longrightarrow Q^4\cong\operatorname{Gr}(2,4).
\tag{4}
\]

## Theorem

The image \(T=f(Y)\) is a nondegenerate integral threefold. Write

\[
T\in|\mathcal O_{Q^4}(a)|,
\qquad e=[\mathbb C(X):\mathbb C(T)],
\qquad a\ge2.
\]

The two spinor defect lengths satisfy

\[
\alpha+\beta=\ell,
\qquad L^3=d-\ell=2ae.
\tag{5}
\]

If \(c\ge2d\), then

\[
\boxed{\qquad 0<L^3=d-\ell\le48,\qquad ae\le24.\qquad}
\tag{6}
\]

Moreover, \(L^3\) is divisible by four. Every exceptional surface image is a plane, so its nonplanar charge is zero. A general member of \(W\) is integral by primitivity and smooth away from the finite base scheme by Bertini, hence is a normal surface. The companion [finite-center numerical envelope theorem](finite-center-numerical-envelope-bound.md), applied with moving-volume bound \(48\) and nonplanar-charge bound \(0\), therefore gives an absolute bound on \(d\) for this whole subclass. The companion theorem supplies the global envelope step; the local spinor and moving-volume assertions are proved here.

## Isotropic normal form

The crucial local fact is that a three-generated complete-intersection Plücker ideal can be reduced to a maximal isotropic triple over the local ring, even when its Jacobian vanishes.

Write the six Plücker coordinates as a column \(s\in R^6\), satisfying the split quadratic equation \(q(s)=0\). Choose any regular-sequence generators \(u=(u_1,u_2,u_3)^{\mathsf T}\) of \(I\), and write

\[
s=B u,
\qquad B\in\operatorname{Mat}_{6\times3}(R).
\]

Because the six coordinates generate \(I\), the reduction of \(B\) modulo the maximal ideal has rank three. Regular-sequence exactness gives

\[
\operatorname{gr}_I R\cong(R/I)[U_1,U_2,U_3].
\tag{7}
\]

The degree-two initial form of \(q(Bu)=0\) in (7) says that the three columns of \(B\), reduced modulo \(I\), span an isotropic submodule. In particular, their reductions modulo the maximal ideal span a maximal isotropic three-dimensional subspace of \(\mathbb C^6\).

A constant orthogonal change puts this subspace in a coordinate maximal isotropic subspace. After possibly interchanging the two chiralities, write the transformed vector as

\[
s=(u,v),\qquad q(s)=u_1v_1+u_2v_2+u_3v_3,
\]

where the first three coordinates now generate \(I\), by Nakayama's lemma. They are again a regular sequence. The relation

\[
u_1v_1+u_2v_2+u_3v_3=0
\]

is a first Koszul syzygy. Hence

\[
v=A u\quad\text{for a skew-symmetric }3\times3\text{ matrix }A\text{ over }R.
\tag{8}
\]

The invertible transformation

\[
(u,v)\longmapsto(u,v-Au)
\tag{9}
\]

preserves the split quadratic form because \(u^{\mathsf T}Au=0\). It reduces the vector to \((u,0)\). This unipotent orthogonal transformation lifts to a change of the four-dimensional spinor frame: under \(\mathbb C^4=\mathbb Ce_1\oplus U\), replacing \(e_1\) by \(e_1+t\), for \(t\in U\), adds \(t\wedge u\) to the complementary three Plücker coordinates, which is exactly an arbitrary skew transformation in (8). The constant chirality switch, if needed, only exchanges the labels of the two local calculations.

The regular-sequence facts used in (7)–(8) are recorded in [Stacks Project, Koszul regular sequences](https://stacks.math.columbia.edu/tag/062D) and [regular ideal sheaves](https://stacks.math.columbia.edu/tag/067M).

Thus, for computing the two local modules, one may assume

\[
s_{12}=u_1,\qquad s_{13}=u_2,\qquad s_{14}=u_3,
\qquad s_{23}=s_{24}=s_{34}=0.
\tag{10}
\]

This is an equivalence over the local ring, not a claim that three of the six global sections vanish identically.

## Exact local spinor defect

For (10), the alternating Plücker matrix and its complementary matrix are

\[
P=\begin{pmatrix}
0&u_1&u_2&u_3\\
-u_1&0&0&0\\
-u_2&0&0&0\\
-u_3&0&0&0
\end{pmatrix},
\qquad
P^\#=\begin{pmatrix}
0&0&0&0\\
0&0&u_3&-u_2\\
0&-u_3&0&u_1\\
0&u_2&-u_1&0
\end{pmatrix}.
\tag{11}
\]

Their products vanish. The Koszul complex gives

\[
\ker P=\{0\}\oplus\operatorname{Syz}_R(u_1,u_2,u_3)
=\operatorname{im}P^\#.
\tag{12}
\]

On the other hand,

\[
\ker P^\#=R e_1\oplus R(0,u_1,u_2,u_3),
\]

and

\[
\operatorname{im}P=I e_1\oplus R(0,u_1,u_2,u_3).
\]

Therefore

\[
\ker P/\operatorname{im}P^\#=0,
\qquad \ker P^\#/\operatorname{im}P\cong R/I.
\tag{13}
\]

The nonfree rank-two module has the Koszul presentation

\[
0\longrightarrow R\xrightarrow{(u_1,u_2,u_3)^{\mathsf T}}R^3
\longrightarrow M\longrightarrow0
\tag{14}
\]

up to signs and a change of basis. It is reflexive, and

\[
\operatorname{Ext}^1_R(M,R)\cong R/I.
\tag{15}
\]

The other chirality is free. Thus the sum of the two local defect lengths is exactly \(\operatorname{length}(R/I)\). This also equals the local Samuel multiplicity, because \(I\) is a parameter ideal in a regular local ring.

At different vertices the two chiralities can exchange roles. With a fixed global labeling, summing the local lengths gives \(\alpha+\beta=\ell\), as asserted in (5).

## Projection dimension and plane image

Equation (7) gives

\[
\operatorname{Proj}(\operatorname{gr}_I R)_{\mathrm{red}}\cong\mathbb P^2.
\]

The six generators span \(I/\mathfrak m I\), which has dimension three, so this reduced exceptional fiber maps linearly and isomorphically onto a plane in \(\mathbb P^5\). Normalization is finite, and higher resolutions can only add exceptional divisors whose images are contained in these planes. For the exceptional surfaces of the normalized blow-up, every image is a plane.

If \(Z\ne\varnothing\) and the projection image had dimension two, it would contain one of these planes and hence equal that plane. This contradicts the independence of the six global sections. If \(Z\) is empty, the map is defined by an ample line bundle and is finite onto its image. Thus \(\dim T=3\) in both cases. Nondegeneracy gives \(a\ge2\).

The moving-intersection formula and the equality between Samuel multiplicity and colength give

\[
L^3=d-\ell=2ae>0.
\tag{16}
\]

No smoothness, rationality, or normality assertion about \(T\) is needed here.

## Global spinor calculation

Let \(E,F\) be the reflexive extensions to \(X\) of the two spinor bundles on \(X\setminus Z\). The local calculation gives the same global exact sequences as in the [positive-Jacobian spinor note](nonzero-jacobian-vertex-spinor-bound.md):

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4\longrightarrow E
\longrightarrow Q_\alpha\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4\longrightarrow F
\longrightarrow Q_\beta\longrightarrow0,
\tag{17}
\]

with \(\operatorname{length}Q_\alpha=\alpha\), \(\operatorname{length}Q_\beta=\beta\), and

\[
\det E=\det F=\mathcal O_X(H),\qquad
c_3(E)=\beta,\qquad c_3(F)=\alpha,
\]

\[
c_2(E)H=\frac{d+\beta-\alpha}{2},\qquad
c_2(F)H=\frac{d+\alpha-\beta}{2}.
\tag{18}
\]

In particular,

\[
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac\ell4.
\tag{19}
\]

Put

\[
r=h^0(X,H)=\frac{2d+c}{12},\qquad
k=\frac{d-\ell}{4},\qquad
u=h^0(E)-4,\qquad v=h^0(F)-4.
\tag{20}
\]

The letter \(u\) in the local normal form denotes a triple of generators; \(u\) in (20) is the scalar section excess. The meanings are separated by context.

The canonical-section argument on the smooth resolution applies without change. Its inputs are the three-dimensional nondegenerate image, primitivity of \(H\), and the spinor intersection numbers

\[
c_2(f^*U^*)L=c_2(f^*T_{\mathrm{univ}})L=ea>0.
\]

It gives exactly four sections for each pulled-back spinor bundle. The resulting cohomology calculation from (17) yields

\[
b=h^1(E)=h^1(F)\ge0,
\qquad r-4=k+u+v-b.
\tag{21}
\]

Moreover, \(k=r-\chi(E)\) is an integer, and (16) gives \(k>0\).

## Serre curve without a Jacobian hypothesis

The only new local issue in reusing the curve estimate is the behavior of a general canonical section at a zero-Jacobian vertex. Formula (14) settles it directly.

At a point where \(F\) is nonfree, its canonical four sections generate the three minimal generators of \(M\), by (12). A general canonical section therefore has a unit coefficient in this presentation. Quotienting (14) by that section leaves a two-generator presentation whose two entries are general independent combinations of the regular sequence \((u_1,u_2,u_3)\). They form a regular sequence. The resulting Serre curve is a local complete intersection, and the remaining third combination cuts a Cartier divisor of length \(\operatorname{length}(R/I)\) on it.

At a point where \(F\) is free, its canonical image contains a free unimodular generator, as the second description in (13) shows. A general canonical section is nonzero there, and the Serre curve avoids the point. Since there are only finitely many vertices, these conditions hold simultaneously for a general section.

Thus the general section gives

\[
0\longrightarrow\mathcal O_X\longrightarrow F
\longrightarrow I_C(H)\longrightarrow0,
\tag{22}
\]

where \(C\) is a local complete-intersection curve. The established connectedness argument on the smooth resolution applies: the pulled-back section has a smooth connected zero curve, using the four-section result, the universal sequence, and Kawamata–Viehweg vanishing for the nef and big line bundle \(L\). A general spinor plane meets the exceptional image planes only in dimension zero, so this zero curve has points outside the exceptional locus. Consequently, its image has irreducible support and is generically smooth. The local complete-intersection property makes \(C\) Cohen–Macaulay, hence integral.

Dualizing (22) gives an effective Cartier divisor \(\Delta\) on \(C\) with

\[
\omega_C\cong\mathcal O_C(H)(\Delta),
\qquad \deg\Delta=\alpha,
\qquad h^0(C,\mathcal O_C(\Delta))=u+1.
\tag{23}
\]

The last equality is the same global extension calculation from (17) and (22); the zero-dimensional quotient sheaves have vanishing first and second extension groups against \(\mathcal O_X\). The other chirality exchanges \((\alpha,u)\) with \((\beta,v)\).

The numerical curve data are therefore

\[
\deg(H|_C)=2k+\alpha,\qquad
p_a(C)=k+\alpha+1,\qquad
h^0(C,H|_C)=k+u+1.
\tag{24}
\]

These are precisely the hypotheses of the previously established Hopf–Castelnuovo estimate for an integral Gorenstein Serre curve, with \(k>0\). It gives

\[
\alpha\ge3u,\qquad \beta\ge3v.
\tag{25}
\]

Thus no linear term among the three local generators is needed in the arithmetic genus argument.

## Moving-volume bound

Combining \(d=4k+\alpha+\beta\) with (21) gives

\[
d-3(r-4)
=k+3b+(\alpha-3u)+(\beta-3v)\ge k.
\tag{26}
\]

If \(c\ge2d\), then \(r=(2d+c)/12\ge d/3\), so the left side of (26) is at most \(12\). Consequently,

\[
1\le k\le12,
\qquad L^3=d-\ell=4k\le48.
\tag{27}
\]

This proves (6). It also shows that \(ae=2k\) is even. The calculation applies when every base point has zero Jacobian, when none does, and when the two kinds occur together.

## Equal-order zero-Jacobian subclass

There is a smaller subclass with a direct numerical degree estimate. In addition to (1)–(2), assume that \(T\) is normal and that at every base point the three generators have a common order \(m_p\ge2\), with initial forms

\[
\operatorname{in}(u_1),\operatorname{in}(u_2),\operatorname{in}(u_3)
\in\mathbb C[x,y,z]_{m_p}
\]

having no common zero in \(\mathbb P^2\). These hypotheses force zero Jacobian and allow arbitrary higher-order terms.

Blow up the ordinary point. The transformed generators, after removing the common exceptional factor of order \(m_p\), have no common zero on its exceptional \(\mathbb P^2\). Thus this blow-up principalizes \(I_p\), with divisor \(m_pE_p\). Its map to the ordinary blow-up of \(I_p\) is finite: it is an isomorphism away from the exceptional locus, and on \(E_p\) it is the map to the exceptional plane given by the three degree-\(m_p\) initial forms. That map is finite because it pulls back \(\mathcal O_{\mathbb P^2}(1)\) to the ample bundle \(\mathcal O_{\mathbb P^2}(m_p)\).

The ordinary point blow-up is normal, so it is the normalized blow-up of \(I_p\). Its local data are

\[
q_p=m_p,\qquad
\gamma_p=\deg(E_p\to\Pi_p)=m_p^2,
\qquad \operatorname{length}(R/I_p)=m_p^3.
\tag{28}
\]

The colength also follows from the regular-sequence initial forms and their complete-intersection Hilbert series.

No divisor of \(X\) can project into a plane, by \(h^0(H-B)\le1\) for a nonzero effective divisor \(B\). Thus every branch above a target plane is one of these exceptional components. Normality of \(T\) and the valuation degree formula give, for each plane,

\[
\sum_{p:\Pi_p=\Pi}\rho_p m_p^2=e,
\qquad \rho_p\ge1.
\tag{29}
\]

The formula is [Stacks Project, Remark 09E8](https://stacks.math.columbia.edu/tag/09E8). In particular,

\[
m_p^2\le e\le12,
\qquad m_p\in\{2,3\}.
\tag{30}
\]

As before, the planes in \(T\) are finite in number, and the degree-\(a\) coefficient equations on each of their two \(\mathbb P^3\) parameter spaces give at most \(2a^3\) planes. Hence

\[
\ell=\sum_p m_p^3
\le2a^3e\lfloor\sqrt e\rfloor,
\qquad
d\le2ae+2a^3e\lfloor\sqrt e\rfloor.
\tag{31}
\]

If the base scheme is empty, \(d\le48\). Otherwise \(4\le e\le12\) by (30). For \(4\le e\le8\), one has \(\lfloor\sqrt e\rfloor=2\), \(a\le6\), and \(ae\le24\), so

\[
d\le48(1+2\cdot6^2)=3504.
\]

For \(9\le e\le12\), one has \(a\le2\), and

\[
d\le48(1+3\cdot2^2)=624.
\]

Therefore the full equal-order subclass satisfies

\[
\boxed{\qquad d\le3504.\qquad}
\tag{32}
\]

This includes the local ideals \((x^m,y^m,z^m)\), but the bound concerns their occurrence in the stated global primitive polarized setting. Those local ideals exist for every \(m\); (30) obstructs their occurrence here when \(m\ge4\).

## Remaining local bridge

The complete-intersection hypothesis does the essential local work: it makes the quadratic relation isotropic in \(I^2/I^3\), gives the skew Koszul elimination, identifies the entire spinor defect with Samuel multiplicity, and keeps every exceptional surface image planar.

A finite zero-Jacobian ideal requiring four or more minimal generators need not satisfy any of these conclusions. In particular, the present proof does not bound its spinor homology lengths, the difference between Samuel multiplicity and spinor defect, or its nonplanar exceptional charge. The global envelope is available once those local quantities are controlled; obtaining that control for non-complete-intersection zero-Jacobian vertices remains the local bridge.
