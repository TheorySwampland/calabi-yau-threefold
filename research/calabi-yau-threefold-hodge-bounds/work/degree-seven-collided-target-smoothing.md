# Smoothing the joint degree-seven attachment target

Date: 2026-10-25. Status: new scoped smoothing theorem, pending separate mathematical review. An actual joint contraction of a primitive degree-seven conic divisor and one transverse ordinary attachment at a smooth point of its reducible fibre has a full projective smoothing under small-transition saturation. The Hodge-sum loss is at most one, and the carried null-prime count decreases. The proof deforms the collided target directly; it does not require a deformation separating the middle curve from the divisor.

## Result

Assume the geometric scope of [the four-chamber theorem](degree-seven-smooth-point-attachment-chamber.md#geometric-scope). In particular there is an actual projective crepant factor

$$
X_0\xrightarrow{g_0}Z\longrightarrow Y
\tag{1}
$$

whose entire exceptional locus is a smooth primitive degree-seven rational conic divisor and one external ordinary curve meeting a smooth point of its unique reducible fibre transversely once. All primitive small contractions on all smooth projective flop models over the carried target \(Y\) are single ordinary double points.

Then \(Z\) admits an actual projective smoothing to a smooth strict Calabi–Yau threefold \(T\). If \(e\) is the original carried null-prime count, a sufficiently general smooth fibre satisfies

$$
\boxed{
e_T\le e-1,\qquad
S(T)-S(X_0)\ge-1,\qquad
S=h^{1,1}+h^{2,1}.
}
\tag{2}
$$

The established carried-polarization and actual-minimum transport applies under its nonfibred-source hypotheses. The theorem retains the actual joint contraction in (1); it does not construct that face from arbitrary local incidence.

Flop the attachment and call the resulting smooth source \(X\), its degree-six divisor \(E\), and its middle \(E\)-orthogonal curve \(R\). The chamber theorem supplies

$$
\rho(X/Z)=2,\qquad
E^3=6,\qquad
N_{R/X}\simeq\mathcal O(-1)^{\oplus2}.
\tag{3}
$$

The only special fibre on \(E\) is a reduced chain of three curves with self-intersections \((-1,-2,-1)\). Write \(h=h^{2,1}(X)\) and \(n=h^{1,1}(X)\).

## The actual reduced-centre blowup

Contract \(R\) to obtain

$$
X\xrightarrow{r}W\xrightarrow{b}Z.
\tag{4}
$$

The first map is a primitive single-ODP small contraction. Since \(ER=0\), the local class-group degree criterion at the node makes the image \(\bar E\) Cartier on \(W\). Its surface singularity is \(A_1\), obtained by contracting the middle \((-2)\)-curve. The other two components have \((-\,\bar E)\)-degree one, and a general ruling has degree two. Thus \(-\bar E\) is ample over \(Z\).

The reduced-centre blowup argument from [joint attachment geometry](joint-attachment-conic-blowup.md#a-reduced-centre-blowup-criterion) works on this nodal source as follows. The source \(W\) is klt, so relative Kawamata–Viehweg vanishing gives \(R^1b_*\mathcal O_W(-a\bar E)=0\) for every \(a\ge1\). The Cartier sequence makes \(\mathcal O_Z\to b_*\mathcal O_{\bar E}\) surjective. The latter Stein algebra is the structure sheaf of the normal ruling base \(\mathbf P^1\). Hence this base is the actual smooth reduced image curve \(C\subset Z\), and \(I_C=b_*\mathcal O_W(-\bar E)\).

The relative anticanonical map of the three-component fibre contracts precisely its middle curve. It embeds every fibre of \(\bar E\to C\) as a plane conic, including the line pair through its surface \(A_1\) point. The same vanishing with \(a=2\) and fibrewise generation give \(b^*I_C\twoheadrightarrow\mathcal O_W(-\bar E)\). The induced map to the Rees blowup is finite and birational, since \(-\bar E\) is relatively ample. That blowup is normal: its local charts are strict-transform hypersurfaces, hence \(S_2\), and are regular in codimension one, both away from \(C\) and at the generic exceptional conic. Thus

$$
\boxed{W=\operatorname{Bl}_C Z.}
\tag{5}
$$

This is the blowup used below. The smooth morphism \(X\to Z\) is not itself that blowup.

Near the special point, the parameterized splitting lemma writes \(Z\) as \(xy=z^2k(z,t)\), with \(C=(x,y,z)\). The blowup chart is \(UV=k(z,t)\), with \(\bar E=(z=0)\). Its surface \(A_1\) point gives \(\operatorname{ord}_t k(0,t)=2\), while the ordinary node of \(W\) makes the quadratic form in \(z,t\) nondegenerate. Apply the Morse lemma in \(t\), preserving \(z=0\), and rescale \(z\) by a holomorphic unit. This gives exact analytic equations

$$
Z:\ xy=z^2(z^2-t^2),
\qquad
W:\ UV=z^2-t^2.
\tag{6}
$$

Away from this point the target has transverse \(A_1\) singularities along \(C\).

## The extra cotangent contribution

Let \(g:X\to Z\), \(p:E\to C\), and let \(j:E\hookrightarrow X\), \(i:R\hookrightarrow X\). Put

$$
B=\Omega^1_{X/Z},\qquad
\mathcal A=\ker(\Omega_X^1\to B),\qquad
M=g^*\Omega_Z^1.
\tag{7}
$$

On one small-resolution chart use coordinates \((a,s,V)\), with

$$
U=as,\qquad z=(s+aV)/2,\qquad t=(aV-s)/2.
\tag{8}
$$

The full relative-cotangent presentation is

$$
B=
\frac{\mathcal O\,da\oplus\mathcal O\,dV}
     {(V\,da+a\,dV,\ z\,dV,\ zs\,da)}.
\tag{9}
$$

It must not be replaced at \(a=0\) by its cyclic presentation on \(a\ne0\). Restriction to \(E=(z=0)\) gives \(\Omega^1_{E/C}\). Its kernel is generated by \(z\,da\), with annihilator \((s,V)\). The second chart and \(ER=0\) identify its transition with that of \(\Omega_R^1\). Thus

$$
0\longrightarrow i_*\Omega_R^1
\longrightarrow B
\longrightarrow j_*\Omega_{E/C}^1
\longrightarrow0.
\tag{10}
$$

The morphism \(p\) has exactly two critical points \(Q\), the two nodes of its three-component fibre, and \(\Omega_{E/C}^1=I_Q\omega_{E/C}\). Change of rings and (10) give

$$
\mathcal Ext_X^1(B,\mathcal O_X)=j_*p^*\omega_C,
\qquad
P:=\mathcal Ext_X^2(B,\mathcal O_X),\qquad
\mathcal Ext_X^3(B,\mathcal O_X)=0,
\tag{11}
$$

$$
0\longrightarrow\mathcal O_Q
\longrightarrow P
\longrightarrow i_*\mathcal O_R
\longrightarrow0,
\qquad h^0(P)=3,\quad H^1(P)=0.
\tag{12}
$$

The last term is \(\mathcal Ext_X^2(i_*\Omega_R^1,\mathcal O_X)=T_R\otimes\det N_{R/X}=\mathcal O_R\), not \(\mathcal O_R(2)\).

The endpoint scheme structure is explicit. A presentation of \(\mathcal A\) on (8) has generators \((ds,d(aV),z\,dV,zs\,da)\) and syzygy \((0,zs,-as,-V)\). Hence

$$
P|_{U_a}=\mathcal O_{U_a}/(V,as,s^2).
\tag{13}
$$

On the other chart, with \(b=1/a\), \(U=as\), \(v=aV\), it is \(\mathcal O_{U_b}/(U,bv,v^2)\). The syzygy generators have transition scalar one. Each endpoint contributes one embedded length-one term, and their quotient is \(\mathcal O_R\), proving (12) including its gluing.

The pulled hypersurface relation in \(M\) has exactly one common factor \(z\). After dividing by it, its vector has relatively prime components. The kernel line before taking the hypersurface quotient is the pulled equation line twisted by \(E\). The conormal quadratic discriminant has divisor \(2p_0\) on \(C\). Adjunction identifies the free deformation line with \(L=K_C^2(2p_0)=\mathcal O_C(-2)\), and the equation line with \(L^{-1}\). Consequently

$$
0\longrightarrow G\longrightarrow M\longrightarrow\mathcal A\longrightarrow0,
\qquad
G=j_*(\omega_E\otimes p^*\mathcal O_C(2)).
\tag{14}
$$

This fixes the extension across \(R\): \(G\) is the actual primitive-kernel line, so there is no undetermined twist by \(R\). In particular \(\operatorname{Ext}_X^1(G,\mathcal O_X)=H^0(C,L)=0\), and \(T\operatorname{Def}(Z)=\operatorname{Ext}_X^1(\mathcal A,\mathcal O_X)\).

## Exact tangent dimension

Let \(T'=\mathcal Hom_X(\mathcal A,\mathcal O_X)\). Dualizing the cotangent sequence and using (11) yields

$$
0\longrightarrow T_X\longrightarrow T'
\longrightarrow j_*p^*\omega_C\longrightarrow0.
\tag{15}
$$

The boundary \(H^1(p^*\omega_C)\simeq\mathbf C\to H^2(T_X)\) is injective: its dual evaluates divisor classes on a general ruling fibre, and \(EF=-2\). Thus

$$
h^1(T')=h,\qquad h^2(T')=n-1.
\tag{16}
$$

Also \(H^0(B)=0\), by (10), rationality and the relative cotangent sequence on \(E\). The map \(H^1(\Omega_X^1)\to H^1(B)\) has rank exactly \(\rho(X/Z)=2\). Indeed a rational divisor class numerically trivial over \(Z\) descends after a multiple and its \(d\log\) class maps to zero. Conversely, the maps \(B\to\Omega_\Gamma^1\) for contracted curves \(\Gamma\) detect every nonzero degree. Since \(H^1(\Omega_X^1)\) is generated by divisor classes, this identifies its kernel precisely. Therefore

$$
h^1(\mathcal A)=n-2,
\qquad
\dim\operatorname{Ext}_X^2(\mathcal A,\mathcal O_X)=n-2
\tag{17}
$$

by Serre duality.

The local-to-global Ext sequence, with \(\mathcal Ext^1(\mathcal A,\mathcal O_X)=P\) and \(H^1(P)=0\), has a surjection \(H^2(T')\to\operatorname{Ext}^2(\mathcal A,\mathcal O_X)\). Its kernel has dimension one. Equations (12), (16) and (17) give

$$
\boxed{\dim T\operatorname{Def}(Z)=h+3-1=h+2.}
\tag{18}
$$

The blowdown differential from \(\operatorname{Def}(X)\) is the injective \(H^1(T_X)=H^1(T')\) term in this calculation.

## A reduced deformation leaving the curve-blowup locus

The local Jacobian algebra of (6) has finite torsion generated by \(z,zt,zt^2,z^2\); its torsion-free quotient is the line \(L=\mathcal O_C(-2)\). Hence

$$
H^1(\mathcal T_Z^1)=H^1(C,L)\simeq\mathbf C.
\tag{19}
$$

The complete-intersection formal neighbourhood has \(T^2_{\mathrm{loc}}=H^1(\mathcal T_Z^1)\). The argument in [Gross, Theorem 1.7, Step 1, pp. 13–14](https://arxiv.org/pdf/alg-geom/9512002#page=14) therefore applies: the deformation base is set-theoretically defined by at most one equation in its minimal tangent ambient germ. Its use here depends on (19), not on primitivity. Combining with (18),

$$
\dim\operatorname{Def}(Z)_{\mathrm{red}}\ge h+1.
\tag{20}
$$

No quadratic-obstruction formula or smoothness assertion for the deformation base is needed.

The single-ODP target \(W\) has a smooth deformation base of dimension \(h\). Its exceptional node class is nonzero, so the node relation sequence has no extra tangent direction; terminal Calabi–Yau unobstructedness gives the claim. The composite blowdown differential into (18) is injective, so the image of \(\operatorname{Def}(W)\to\operatorname{Def}(Z)\) is an \(h\)-dimensional embedded germ. Choose a reduced analytic arc outside it.

For this arc the general target has only isolated singularities. This step explicitly extends the first part of [Gross, Lemma 1.6](https://arxiv.org/pdf/alg-geom/9512002#page=12), rather than applying its smooth-source statement to \(X\to Z\). If a one-dimensional singular locus persisted, the reduced two-dimensional singular locus in the total family would, by the transverse-node hyperplane argument of that proof, be a smooth \(\mathbf P^1\)-bundle with central fibre \(C\). Blowing it up gives a flat family with central fibre \(\operatorname{Bl}_C Z=W\). The construction does not require \(W\) to be smooth: locally the ambient blowup has a relative Cartier strict transform, of multiplicity two along the smooth centre, and its central fibre is the hypersurface blowup (5). It would give a deformation of \(W\), contrary to the choice of arc.

Only persistence of a singular curve is excluded by this argument. New isolated singularities on nearby targets are allowed. There is no assertion that every nonsmooth nearby deformation belongs to the image of a fixed central partial resolution.

## From an isolated deformation to a full smoothing

The general fibres of the chosen arc are terminal cDV threefolds. After a finite parameter change, the projective small total-space modification used in the second part of Gross's proof makes them \(\mathbf Q\)-factorial. Denote its central crepant partial resolution by \(Z'\to Z\). The general \(\mathbf Q\)-factorial terminal Calabi–Yau fibres are smoothable by the Namikawa–Steenbrink theorem. Openness of versality consequently makes \(Z'\) smoothable.

The four-chamber calculation lists every projective crepant partial resolution of the central target \(Z\). A smooth crepant completion of any such partial resolution is connected to \(X\) by flops over \(Z\); each contraction is therefore one of the faces already listed. The proper singular partial targets are exactly:

* the three single-ODP targets at the small walls;
* the two primitive degree-seven targets at the divisorial boundaries.

The first group is nonsmoothable by the projective node-relation criterion. The second is nonsmoothable by the accepted [all-component degree-seven obstruction](degree-seven-type-iii-obstruction.md). Neither can be \(Z'\).

A smooth central partial resolution is also impossible here. Its rational Cartier exceptional divisor extends over its smooth deformation family, because \(H^1(K_E)=0\). The small total-space map cannot contract this horizontal divisor. Its image would be a horizontal three-dimensional divisor whose central support is contained in \(C\), of dimension one. A nonzero central parameter on such a divisor has a two-dimensional zero set, a contradiction. This is the Cartier-persistence argument used in [single-divisor specialization](single-divisor-smoothing-null-prime-decrease.md#the-extracted-prime-cannot-be-rationally-cartier).

Thus \(Z'=Z\). The total modification is an isomorphism near the central fibre after shrinking, and the original target has a deformation to a \(\mathbf Q\)-factorial terminal variety and then a smoothing. Openness of versality gives an actual smoothing of \(Z\) itself. An ample line bundle extends because \(H^2(Z,\mathcal O_Z)=0\), so the smoothing is projective.

## Cost and carried prime count

The cotangent class calculated above is

$$
[\Omega_X^1]-[g^*\Omega_Z^1]
=j_*([\Omega_{E/C}^1]-[\omega_E\otimes p^*\mathcal O_C(2)])
+i_*[\Omega_R^1].
\tag{21}
$$

The surface part has integrated third Chern character \(2E^3-14=-2\), by the [rational-surface GRR calculation](nonprimitive-conic-smoothing-hodge-cost.md#the-euler-calculation-does-not-require-primitivity). That calculation uses the relative cotangent sequence and \(K_E^2=6\), so it also applies to the present three-component fibre. The extra curve contributes

$$
\int_X\operatorname{ch}_3(i_*\Omega_R^1)
=\deg\Omega_R^1-\tfrac12\deg N_{R/X}
=-2+1=-1.
\tag{22}
$$

Both cotangent first Chern classes vanish. The virtual Euler defect is therefore six, and every actual smoothing satisfies

$$
e(X)-e(T)=6,\qquad
\Delta h^{2,1}=3-\delta,\qquad
\Delta S=3-2\delta\ge-1,
\qquad
\delta=h^{1,1}(X)-h^{1,1}(T)\le2.
\tag{23}
$$

The last inequality is Cartier Picard extension and \(\rho(X/Z)=2\); equality is not required.

The contraction \(g\) has exactly one exceptional prime and its actual image is the smooth rational curve \(C\). The [one-divisor smoothing specialization theorem](single-divisor-smoothing-null-prime-decrease.md) allows the additional small curves and gives \(e_T\le e-1\), even when other carried null primes survive on \(Z\). Together with (23) and the usual carried-data transport, this proves (2).

The result closes smoothability of the collided joint target in the stated category. It does not prove that an arbitrary smooth-point attachment admits the joint projective factor (1), and it does not use or establish the global incidence-separation function discussed in the chamber note.
