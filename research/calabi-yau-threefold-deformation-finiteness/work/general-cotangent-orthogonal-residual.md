# Orthogonal residual cotangent geometry

Date: 2026-10-27. Status: new restrictions on the actual orthogonal cotangent branch, with complete arguments subject to independent mathematical review. The branch is not eliminated in general. In particular, a residual formal space form is not identified with the actual punctured metric.

This continues [the residual-group reduction](general-cotangent-differential-core.md). Work with a locally algebraic complex Gorenstein canonical threefold germ \((X,p)\), and suppose that its reflexive cotangent Schur tensors are MCM. The established reduction leaves \(H^0=\mathrm{SL}_3\) or \(H^0=\mathrm{SO}_3\) in a hypothetical nonquotient case. This note concerns the second possibility.

## Result

The orthogonal branch has the following additional restrictions.

* Every generic codimension-two du Val transverse singularity is of type \(A\). A nontrivial conformal character from the possible \(\mu_3\) component occurs transversely only at type \(A_2\).
* After the component cover gives an actual perfect metric, an isotropic line subbundle on the canonical smooth stack of the quotient puncture forces quotient uniformization.
* In particular, an actual metric with parallel Ricci tensor, equivalently parallel curvature in dimension three, forces quotient uniformization. Actual constant sectional curvature is a special case.
* If the Levi-Civita connection extends logarithmically across an exceptional divisor, its residue has at least one integral eigenvalue. A residue spectrum contained strictly in \((-1,0)\) is therefore impossible for this metric connection.

These statements use the actual cotangent bundle. They do not follow solely from an abstract \(\mathrm{SO}_3\) fusion rule.

## Actual metric

The component group has order at most three. The tensor section for \(H/H^0\) gives the finite quasi-étale component cover, and the all-Schur-MCM property ascends along this particular cover by the pushforward identity already proved in [the component-cover argument](general-cotangent-differential-core.md#component-cover).

After this cover, rename the germ \(X\). The invariant symmetric form and its inverse lift through the tensor section, giving an actual perfect symmetric morphism

\[
g:T_X\xrightarrow{\sim}\Omega_X^{[1]}.
\tag{OR1}
\]

Here perfectness refers to the reflexive tensor category, or equivalently to nondegeneracy on the smooth locus together with the displayed reflexive isomorphism. It does not assert that the ordinary evaluation pairing stays perfect after pullback to a resolution.

On \(X_{\mathrm{reg}}\), the metric has its unique torsion-free metric connection \(\nabla\). This is the holomorphic Levi-Civita connection, obtained from the usual Koszul formula; see [Druel, Lemma 7.3](https://arxiv.org/pdf/1606.09006#page=25). All curvature statements below concern this connection. An independently constructed cotangent connection is not presumed to preserve \(g\).

Choose a sufficiently small Stein representative \(V\), and put \(U=V\setminus\{p\}\). It can be chosen with only quotient singularities on \(U\), by [Greb–Kebekus–Kovács–Peternell, Proposition 9.4](https://arxiv.org/pdf/1003.2913#page=21). Let

\[
\rho:\mathcal U\longrightarrow U
\tag{OR2}
\]

be its canonical smooth stack. The existence and quotient-chart description of this stack are recalled in [Geraschenko–Satriano, §1](https://arxiv.org/pdf/1503.05478). The reflexive metric lifts to a holomorphic nondegenerate metric on its tangent bundle \(\mathcal T\). In a smooth quotient chart this follows directly by Hartogs extension of the metric coefficients and their determinant inverse. Its Levi-Civita connection likewise extends on the chart.

The germ is analytically Q-factorial by [cotangent depth and divisor class](general-cotangent-picard.md#nonisolated-threefold). Hence every rank-one reflexive module \(L\) is torsion under reflexive tensor product. Every reflexive power \(L^{[a]}\) is MCM: choose a cyclic quasi-étale cover trivializing a torsion power; its normal cover is klt and Cohen–Macaulay, and the rank-one eigensheaves are direct summands of its finite pushforward. Thus

\[
H^1(U,L^{[a]}|_U)=0
\qquad(a\in\mathbf Z).
\tag{OR3}
\]

For a line bundle \(\mathcal L\) on \(\mathcal U\), coarse pushforward gives a rank-one reflexive sheaf on \(U\), and tensor powers push forward to its reflexive powers. Coherent pushforward is exact on finite quotient charts in characteristic zero, by averaging. Whenever the coarse sheaf extends reflexively to \(V\), (OR3) therefore also computes its first cohomology on \(\mathcal U\). The line subbundles used below have such an extension, as explained in the proof.

## Isotropic line

**Lemma.** If \(\mathcal T\) has an isotropic line subbundle \(\mathcal L\), then \((X,p)\) is a quotient germ.

The subbundle condition includes local freeness of the quotient. A meromorphic null direction, or a saturated line subsheaf whose inclusion drops rank, does not suffice.

**Proof.** First the coarse line extends coherently. Embed the reflexive tangent sheaf into a finite free sheaf near \(p\). The line has finitely many meromorphic projective-coordinate ratios on \(U\). Each ratio extends meromorphically across \(p\): apply Remmert–Stein to its graph in \(V\times\mathbf P^1\), whose dimension is three, while the possible added fiber has dimension one. Clearing denominators then defines a coherent saturated rank-one subsheaf \(L\subseteq T_V\). It is reflexive, by the depth lemma applied to its torsion-free quotient. Saturation makes its restriction agree with \(\rho_*\mathcal L\). In the parallel-Ricci application below one can instead obtain this extension directly as the reflexive hull of the image of a global tensor endomorphism.

Orthogonality gives a filtration

\[
0\subset\mathcal L\subset\mathcal L^\perp\subset\mathcal T.
\tag{OR4}
\]

The metric identifies \(\mathcal T/\mathcal L^\perp\) with \(\mathcal L^{-1}\). Since \(\det\mathcal T\simeq\mathcal O_{\mathcal U}\), the middle rank-one quotient is trivial:

\[
\mathcal L^\perp/\mathcal L\simeq\mathcal O_{\mathcal U}.
\tag{OR5}
\]

The extension

\[
0\longrightarrow\mathcal L\longrightarrow\mathcal L^\perp
\longrightarrow\mathcal O_{\mathcal U}\longrightarrow0
\tag{OR6}
\]

has class in \(H^1(\mathcal U,\mathcal L)=0\), by (OR3). Hence \(\mathcal L^\perp\simeq\mathcal L\oplus\mathcal O_{\mathcal U}\). The remaining extension

\[
0\longrightarrow\mathcal L^\perp\longrightarrow\mathcal T
\longrightarrow\mathcal L^{-1}\longrightarrow0
\tag{OR7}
\]

has class in

\[
H^1(\mathcal U,\mathcal L^\perp\otimes\mathcal L)
\simeq H^1(\mathcal U,\mathcal L^2\oplus\mathcal L)=0.
\tag{OR8}
\]

Thus \(\mathcal T\simeq\mathcal L\oplus\mathcal O_{\mathcal U}\oplus\mathcal L^{-1}\). Push forward to \(U\) and extend reflexively across \(p\). The tangent, and hence cotangent, module has a free rank-one summand. The [free-cotangent-summand lemma](general-cotangent-differential-core.md#free-cotangent-summand) makes the threefold a quotient germ. \(\square\)

A nonisotropic line subbundle gives an orthogonal direct summand immediately. Reflexive extension then gives a rank-one cotangent summand, and the [rank-one summand criterion](general-cotangent-differential-core.md#rank-one-cotangent-summand) again gives quotient uniformization.

## Parallel curvature

**Theorem.** In the setting of (OR1), suppose the actual Levi-Civita Ricci tensor is parallel on \(V_{\mathrm{reg}}\). Then \((X,p)\) is a quotient germ. In complex dimension three this hypothesis is equivalent to \(\nabla R=0\).

**Proof.** Let \(A=g^{-1}\operatorname{Ric}\) be the self-adjoint Ricci endomorphism. Parallelness makes its characteristic polynomial and Jordan type constant on the connected smooth locus. Its extension to each smooth quotient chart is parallel as well, so the relevant images and generalized eigenspaces extend as subbundles on \(\mathcal U\).

If \(A\) has at least two distinct eigenvalues, its polynomial spectral projectors give an orthogonal decomposition, with a rank-one summand because the total rank is three. This is the nonisotropic-line case above.

Otherwise write \(A=\lambda\operatorname{id}+N\), with constant \(\lambda\) and nilpotent self-adjoint \(N\). If \(N\ne0\), its Jordan type is either \((2,1)\) or \((3)\). In the first case \(\operatorname{im}N\) is a line; in the second, \(\operatorname{im}N^2\) is a line. Each is a subbundle of constant rank on \(\mathcal U\). It is isotropic, since for the relevant power \(N^j\),

\[
g(N^jv,N^jw)=g(v,N^{2j}w)=0.
\tag{OR9}
\]

The isotropic-line lemma applies.

It remains that \(A=\lambda\operatorname{id}\). In dimension three the algebraic curvature tensor is determined by Ricci, so

\[
R_{ijkl}=\kappa(g_{ik}g_{jl}-g_{il}g_{jk}),
\qquad \kappa=\lambda/2\in\mathbf C.
\tag{OR10}
\]

The actual metric has constant sectional curvature. The next argument treats this case. \(\square\)

## Constant curvature

The developing target for (OR10) is an affine smooth space:

\[
Q_0=\mathbf C^3,
\qquad
Q_\kappa=\left\{z\in\mathbf C^4:\sum_{i=0}^3z_i^2=\kappa^{-1}\right\}
\quad(\kappa\ne0),
\tag{OR11}
\]

with its flat or induced holomorphic metric. The orthonormal coframe and Levi-Civita connection satisfy the Maurer–Cartan equations of the corresponding complex Euclidean or orthogonal homogeneous model. They therefore define a flat Cartan geometry. This is flatness of the model Cartan connection; when \(\kappa\ne0\), the Levi-Civita curvature itself is nonzero. The developing-map construction for a flat Cartan geometry is [McKay, Lemma 2.18](https://arxiv.org/pdf/0812.2353#page=5).

By [Braun, Theorem 1](https://arxiv.org/pdf/2004.00522), the regional fundamental group is finite. Kill the developing monodromy by a finite étale cover of \(V_{\mathrm{reg}}\), and extend it to a normal finite quasi-étale germ \(f:Y\to V\). The developing map is then single-valued on the preimage of \(V_{\mathrm{reg}}\). Since its target is affine, its coordinate functions extend across the codimension-two complement by normal Hartogs extension. The equations of \(Q_\kappa\) remain valid, yielding

\[
\operatorname{dev}:Y\longrightarrow Q_\kappa.
\tag{OR12}
\]

No finiteness of this map is assumed. Instead, use its volume form. The pullback metric on \(Y\) is again a perfect reflexive metric, and \(Y\) is Gorenstein and klt because the cover is quasi-étale. After shrinking, its metric volume is a nowhere-vanishing generator \(\omega_Y\) of the canonical sheaf. The local-isometry identity on the dense smooth open set gives

\[
\operatorname{dev}^*\omega_{Q_\kappa}=u\,\omega_Y,
\qquad u\in\mathcal O_Y^\times.
\tag{OR13}
\]

One can see invertibility without choosing a sign globally: the squared ratio is the unit determinant ratio of the two metrics, and normal Hartogs extension preserves this identity.

Choose three local coordinates on \(Q_\kappa\) near the image of the marked point. Their pullbacks \(f_1,f_2,f_3\) satisfy

\[
df_1\wedge df_2\wedge df_3
\in\mathcal O_Y^\times\omega_Y.
\tag{OR14}
\]

The resulting map \(\mathcal O_Y^3\to\Omega_Y^{[1]}\) is an isomorphism in codimension one, since its determinant is a unit. Both modules are reflexive; its inverse therefore extends, giving an isomorphism everywhere. Klt Lipman–Zariski makes \(Y\) smooth. Thus \(X\) has a finite smooth quasi-étale cover and is a quotient germ.

Consequently a hypothetical nonquotient orthogonal branch has actual nonparallel curvature. In particular, its metric cannot be Einstein: the contracted Bianchi identity makes a pointwise scalar Ricci tensor constant in dimension three, reducing to (OR10).

## Transverse singularity

Return to the original germ before the component cover. The lifted tensor is an ordinary metric when \(H=\mathrm{SO}_3\), and a conformal metric with a torsion value line of order dividing three when \(H=\mu_3\mathrm{SO}_3\).

At a generic point of a singular curve, the Gorenstein canonical transverse surface is a du Val quotient. On its smooth local cover, the tangent representation is

\[
\mathbf C\oplus W,
\qquad \Gamma\subseteq\mathrm{SL}(W),\quad\dim W=2.
\tag{OR15}
\]

The first summand is the tangent direction of the curve. The pulled-back conformal metric is nondegenerate at the fixed point by Hartogs extension on the smooth chart. Its value is a nondegenerate symmetric form on (OR15) with values in a character \(\chi\) of \(\Gamma\), where \(\chi^3=1\).

If \(\Gamma\) is noncyclic, its two-dimensional representation \(W\) is irreducible. No cross term between \(\mathbf C\) and \(W\) can take values in the one-dimensional character \(\chi\). Nondegeneracy thus makes the form on the fixed line nonzero, forcing \(\chi=1\). It then supplies a nondegenerate invariant symmetric form on \(W\). This is impossible: the invariant symplectic form and Schur's lemma show that every invariant bilinear form on this irreducible representation is a scalar multiple of that skew form. Therefore \(\Gamma\) is cyclic, and the transverse type is \(A_{r-1}\).

There is a further restriction on the component cover. Write the cyclic tangent weights as \((0,1,-1)\) modulo \(r\), and the conformal character as \(c\), with \(3c=0\). If \(c\ne0\), the fixed-line coordinate must pair with one of the transverse coordinates. Hence \(c=1\) or \(c=-1\). Nondegeneracy pairs the remaining coordinate with itself, giving \(3=0\pmod r\). Thus

\[
\chi\ne1\quad\Longrightarrow\quad r=3.
\tag{OR16}
\]

The degree-three component cover is therefore étale near a generic transverse \(A_{r-1}\) point whenever \(r\ne3\). At type \(A_2\), a nontrivial component character is faithful on the transverse \(\mu_3\) and removes that transverse quotient on the cover.

## Divisorial lattice

Perfectness in (OR1) does not by itself give a contradiction on a crepant resolution. The precise available valuation information is as follows.

Let \(\pi:\widetilde X\to X\) be a smooth crepant resolution and let \(D\) be an exceptional prime mapping to \(p\). At its generic point, let \(A\) be the discrete valuation ring, with uniformizer \(t\). Let \(M\) and \(N\) be the torsion-free pullback lattices of \(E\) and \(T_X\), viewed respectively inside regular one-forms and regular vector fields. For \(N\), this regular embedding also follows by identifying \(T_X\) with \(\Omega_X^{[2]}\) through the canonical volume, extending two-forms, and using crepancy to identify their pullbacks with vector fields.

Functorial pullback makes one-forms restrict to zero on \(D\), and makes the tangential two-form component vanish as well. Thus

\[
M\subseteq\Omega^1_{\widetilde X}(\log D)(-D),
\qquad
N\subseteq T_{\widetilde X}(-\log D)
\tag{OR17}
\]

at the generic point of \(D\). If \(a\) and \(b\) are their determinant orders in the regular cotangent and tangent lattices, these inclusions give

\[
a\ge2,\qquad b\ge1.
\tag{OR18}
\]

The metric identifies \(M\) with \(N\). Its determinant in the ambient regular lattices is a unit, because the resolution is crepant and the determinant of the reflexive metric is a unit. Hence

\[
a=b.
\tag{OR19}
\]

These inequalities are compatible. The missing step in a stronger elementary-divisor argument is the identification of the pullback of \(E^*\) with the dual of the pullback of \(E\). That identification is not valid in general. The pairing on \(M\) need not be unimodular, and its elementary divisors have not been shown to occur in opposite pairs. No symmetric-weight conclusion is drawn from (OR19).

## Logarithmic residue

There is an additional obstruction if the actual Levi-Civita connection has a logarithmic extension in a specified lattice along \(D\). Restrict it to a small transverse punctured disk. Parallel transport preserves the metric and its orientation, so the local monodromy belongs to \(\mathrm{SO}_3(\mathbf C)\). Every such matrix has eigenvalue one. For a logarithmic connection, the classical Frobenius regular-singular construction identifies the monodromy eigenvalues with the exponentials of the residue eigenvalues, up to the harmless sign convention; see also the residue/exponent formulation in [Corel, *Relations de Fuchs pour les systèmes différentiels réguliers*](https://www.numdam.org/item/BSMF_2001__129_2_189_0/). Therefore

\[
\operatorname{Spec}(\operatorname{Res}_D\nabla)\cap\mathbf Z\ne\varnothing.
\tag{OR20}
\]

This argument does not require the ambient connection to be flat: its restriction to a one-dimensional disk is automatically flat. It does require the specified logarithmic extension; an arbitrary meromorphic connection does not justify the residue-exponent conclusion.

In particular, the strict interval \((-1,0)\) for all residue eigenvalues is incompatible with the metric branch. The [single smooth rational exceptional-divisor argument](general-crepant-logarithmic-connection.md) produces precisely such an interval once its logarithmic-extension and positivity hypotheses hold. This gives a direct orthogonal obstruction in that sector, but does not establish those hypotheses for a general reducible exceptional fiber.

## Remaining obstruction

The null directions form a conic bundle inside \(\mathbf P(\mathcal T)\). A section produces the isotropic line used in (OR4), so such a section is excluded in any remaining nonquotient case. The vanishing of a Clifford Brauer obstruction would only identify this conic with \(\mathbf P(\mathcal F)\) for a rank-two bundle; it does not produce a section or split \(\mathcal F\). Neither finite local fundamental group nor Q-factoriality alone supplies that missing section.

Likewise, the residual formal space-form calculation in the continuing differential-core analysis controls the images of curvature jets in the semisimple trace quotient. It does not establish actual parallel curvature. The result above identifies what an actual upgrade would accomplish, while leaving that upgrade open.

The two concrete unresolved possibilities are therefore a metric with nonparallel actual curvature invisible to the residual scalar jets, and divisorial degeneration for which logarithmic extension or the necessary residue interval is unavailable. No example realizing either possibility in the actual all-Schur-MCM cotangent branch is constructed here.
