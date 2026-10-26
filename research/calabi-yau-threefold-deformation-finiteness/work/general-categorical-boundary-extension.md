# Categorical boundary extension from a moduli space of point objects

Date: 2026-10-27. Status: a determinant argument removes the universal-object gerbe for an actual untwisted partner, and explicit special-fiber Ext conditions give a smooth projective filling. For curve-ideal kernels, compactification is automatic and failure of the criterion has a concrete Ext defect. These deductions await independent mathematical review. No general good-reduction theorem for nonbirational Fourier–Mukai partners, or fixed-category finiteness theorem, is proved.

## The boundary problem

Let \(R\) be a complex discrete valuation ring arising from a smooth algebraic curve, with fraction field \(K\) and closed point \(0\). The arguments can also be applied after an algebraizable finite base change. Suppose

\[
\mathcal X\longrightarrow\operatorname{Spec}R
\]

is a smooth projective family of strict Calabi–Yau threefolds, and an actual kernel gives

\[
\Phi_\eta=\Phi_{P_\eta}:D^b(Y_\eta)\xrightarrow{\sim}D^b(X_\eta),
\tag{1}
\]

where \(Y_\eta/K\) is a smooth projective geometrically connected strict Calabi–Yau threefold. Write

\[
E_y=\Phi_\eta(\mathcal O_y).
\]

The question is whether \(Y_\eta\), together with some extension of this equivalence, has a smooth projective model over \(R\). This is stronger than extending the period map into the [common algebraic period closure](general-fixed-category-period-obstruction.md).

The results below separate three issues.

* A universal-object Brauer obstruction does not arise on a connected simple-object closure of this particular family: the actual equivalence supplies an Euler pairing equal to one.
* A projective closure consisting of stable objects gives a smooth partner if two special-fiber Ext conditions hold.
* For a curve-ideal presentation, the relative Hilbert scheme already supplies the projective closure. The remaining obstruction is then a jump in a specific self-Ext or off-diagonal Ext group.

The phrase “actual kernel” matters. A twisted generic partner, or a collection of unrelated fiberwise equivalences without descent to \(K\), does not supply the same argument.

## The universal-object gerbe is neutral

**Lemma.** Let \(M/R\) be a connected algebraic space obtained as a closure of the family \(\{E_y\}_{y\in Y_\eta}\) in a moduli space of simple, relatively perfect, universally gluable objects on \(\mathcal X/R\). Suppose the generic family identifies \(M_\eta\) with \(Y_\eta\). Let

\[
\mathfrak M\longrightarrow M
\]

be its \(\mathbf G_m\)-gerbe of objects. Then this gerbe is neutral. Its universal object can be normalized to descend to an untwisted family on \(\mathcal X\times_R M\) whose generic restriction is \(P_\eta\).

Here no properness or smoothness of \(M\) is assumed. The gerbe structure on the simple-object stack is [Bayer–Lahoz–Macrì–Nuer–Perry–Stellari, Lemma 9.8](https://www.numdam.org/item/10.1007/s10240-021-00124-6.pdf#page=56), following Lieblich.

**Proof.** Put

\[
G_\eta=\Phi_\eta(\mathcal O_{Y_\eta}).
\]

For every geometric point \(y\) of \(Y_\eta\), full faithfulness gives

\[
R\operatorname{Hom}_{X_\eta}(G_\eta,E_y)
\simeq R\operatorname{Hom}_{Y_\eta}(\mathcal O_{Y_\eta},\mathcal O_y)
\simeq K(y),
\qquad
\chi(G_\eta,E_y)=1.
\tag{2}
\]

Extend \(G_\eta\) to \(G\in\operatorname{Perf}(\mathcal X)\). Such an extension exists: bounded coherent complexes extend from the generic fiber, and the smooth total space \(\mathcal X\) is regular, so the extension is perfect. One may also use [Morimura, *Categorical generic fiber*, Corollary 1.2](https://arxiv.org/pdf/2111.00239#page=2), which describes the generic derived category as a quotient by complexes with torsion over the base.

Let \(\mathcal E\) denote the universal object on \(\mathcal X\times_R\mathfrak M\), and let \(p\) be projection to \(\mathfrak M\). The determinant line

\[
\lambda_G
=\det Rp_*R\mathcal Hom(G,\mathcal E)
\tag{3}
\]

is defined because the relative Hom pushforward is perfect. The Euler characteristic \(\chi(G,E_m)\) is locally constant on \(M\), hence equals one throughout this connected closure.

A scalar \(a\in\mathbf G_m\) acting on \(\mathcal E\) acts on the determinant in (3) by

\[
a^{\chi(G,E_m)}=a.
\tag{4}
\]

Thus \(\lambda_G\) has weight one. Tensoring \(\mathcal E\) by \(p^*\lambda_G^{-1}\) gives a weight-zero object, which descends across the gerbe to \(\mathcal X\times_R M\). Equivalently, a weight-one line bundle neutralizes a \(\mathbf G_m\)-gerbe.

This normalization can preserve the given generic kernel. Pulling (3) back along the original generic family gives

\[
R\pi_{Y_\eta*}R\mathcal Hom(G_\eta,P_\eta)\simeq\mathcal O_{Y_\eta}.
\tag{5}
\]

Indeed, the evaluation map from \(G_\eta=\Phi_\eta(\mathcal O_{Y_\eta})\) to the universal point images induces the nonzero generator of the one-dimensional Hom space in (2) at every point, and all its higher Ext groups vanish. It trivializes the resulting line bundle. Consequently the normalization by \(\lambda_G^{-1}\) restricts to the original \(P_\eta\), not an essential modification of it. \(\square\)

In particular, the generic numerical point class \(v=[E_y]\) has divisibility one: \(\chi(G_\eta,v)=1\). Primitivity alone does not exclude strictly semistable limits. The lemma removes the gerbe; it does not prove that the simple locus is proper.

## A sufficient condition using only special Ext groups

Assume that the generic point images \(E_y\) are stable objects of a common phase in a relative stability theory. Gieseker-stable sheaves with a common reduced Hilbert polynomial are an alternative. Let \(N/R\) be the corresponding coarse moduli space, and take the reduced schematic closure

\[
M=\overline{Y_\eta}\subset N.
\tag{6}
\]

The generic inclusion used here is an open and closed immersion: an equivalence identifies formal deformations of \(E_y\) with those of a skyscraper sheaf, and \(Y_\eta\) is proper. Suppose the following hold:

* \(M\) is projective over \(R\).
* Every point of \(M\), including its special fiber, lies in the stable locus.
* For every geometric point \(m\in M_0\),

    \[
    \dim\operatorname{Ext}^1_{X_0}(E_m,E_m)\le3.
    \tag{7}
    \]

* For every pair of distinct geometric points \(m,n\in M_0\),

    \[
    \operatorname{Ext}^1_{X_0}(E_m,E_n)=0.
    \tag{8}
    \]

**Proposition.** Under these assumptions, \(M/R\) is a smooth projective family of strict Calabi–Yau threefolds. The normalized universal kernel extends (1) to an \(R\)-linear equivalence

\[
\operatorname{Perf}(M)\simeq\operatorname{Perf}(\mathcal X).
\tag{9}
\]

No separate formality hypothesis on the self-endomorphism dg algebras is needed.

**Proof.** The schematic closure of \(Y_\eta\) has no \(R\)-torsion in its structure sheaf, so \(M/R\) is flat. Its special fiber has local dimension three at every closed point: \(M\) is the closure of an integral threefold over a DVR, and the special fiber is a principal divisor.

At a stable object, the tangent space of the coarse moduli space is \(\operatorname{Ext}^1(E_m,E_m)\). The closed immersion (6) therefore gives

\[
3=\dim_m M_0
\le \dim T_mM_0
\le \dim\operatorname{Ext}^1(E_m,E_m)
\le3.
\tag{10}
\]

Thus \(M_0\) is smooth. Flatness and smoothness of both fibers imply that \(M/R\) is smooth. In particular, the kernel supplied by the lemma is perfect on the smooth product.

All objects in \(M_0\) lie in a common heart. Their negative Ext groups vanish, and stability of the same phase gives

\[
\operatorname{Hom}(E_m,E_n)=
\begin{cases}
\mathbf C,&m=n,\\
0,&m\ne n.
\end{cases}
\tag{11}
\]

Serre duality on \(X_0\) has shift three. It gives vanishing above degree three, and, for distinct \(m,n\), identifies the degree-two group with the dual of the degree-one group in the reverse order. Equations (8) and (11) therefore give

\[
R\operatorname{Hom}(E_m,E_n)=0
\qquad(m\ne n).
\tag{12}
\]

The universal Fourier–Mukai transform

\[
F_0:D^b(M_0)\longrightarrow D^b(X_0)
\]

is fully faithful by [Bondal–Orlov, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9506012#page=5): its point images are simple, mutually orthogonal, and have no self-Ext outside degrees \(0,\ldots,3\).

This fully faithful image is admissible. Since \(D^b(X_0)\) has Serre functor \([3]\), any semiorthogonal complement would be orthogonal in both directions. A connected smooth variety has no nontrivial orthogonal decomposition of its derived category. Therefore \(F_0\) is an equivalence.

The Serre functor then gives \(K_{M_0}\simeq\mathcal O_{M_0}\). Moreover

\[
HH^1(M_0)\simeq HH^1(X_0)=0.
\tag{13}
\]

The Hochschild–Kostant–Rosenberg decomposition contains \(H^1(M_0,\mathcal O_{M_0})\) as a summand, so this group vanishes. Serre duality gives \(H^2(M_0,\mathcal O_{M_0})=0\). The equivalence also forces connectedness. Hence \(M_0\) is in the exact strict Calabi–Yau class.

Finally, the generic transform is (1) and the special transform is \(F_0\). The cones of the relative unit and counit maps vanish after restriction to both fibers. Derived Nakayama therefore makes the unit and counit isomorphisms over \(R\), proving (9). \(\square\)

Projectivity in this proposition is an explicit assumption. General proper moduli spaces of stable complexes are algebraic spaces; a nef moduli divisor alone does not establish the projectivity required by the input.

## A concrete consequence for curve-ideal kernels

Suppose

\[
P_\eta=I_{\mathcal Z_\eta},
\qquad
\mathcal Z_\eta\subset X_\eta\times Y_\eta,
\]

is a flat family of one-dimensional subschemes whose ideal kernel gives (1). Fix a relative ample line bundle on \(\mathcal X\), and let \(p\) be the Hilbert polynomial of these subschemes.

The relative Hilbert scheme

\[
\operatorname{Hilb}^{p}(\mathcal X/R)
\tag{14}
\]

is projective and carries its universal ideal sheaf. The image of \(Y_\eta\) is a connected component in the generic fiber, by the point-object deformation argument above. Take its schematic closure \(M\) in (14).

Every boundary object is still an ideal sheaf of a subscheme of dimension at most one, possibly with embedded or isolated points. It is rank-one torsion-free, hence Gieseker stable. The Hilbert polynomial of its ideal sheaf is fixed. Thus properness, projectivity, stability, and an untwisted universal family are already available for this closure.

The only additional conditions in the proposition are (7) and (8). Consequently failure of a smooth projective Fourier–Mukai filling through this criterion requires an actual boundary defect:

\[
\boxed{
\begin{aligned}
&\dim\operatorname{Ext}^1(I_Z,I_Z)\ge4
\quad\text{for some }[Z]\in M_0,\\
&\hspace{1.3cm}\text{or}\\
&\operatorname{Ext}^1(I_Z,I_W)\ne0
\quad\text{for some distinct }[Z],[W]\in M_0.
\end{aligned}}
\tag{15}
\]

In particular, if the generic partner has no smooth projective filling at all, at least one defect in (15) must occur in this canonical Hilbert closure. This is a necessary obstruction, not a construction of a bad-reduction partner.

The result concerns a single generic Hilbert polynomial. It does not bound the Hilbert polynomials of all point-object presentations of a fixed category.

## What existing properness theorems provide

[Bayer–Lahoz–Macrì–Nuer–Perry–Stellari, Theorem 21.24](https://www.numdam.org/item/10.1007/s10240-021-00124-6.pdf#page=124) supplies a proper good moduli space of semistable objects in characteristic zero for a stability condition over the base in their full sense. If semistability equals stability, the object stack is a \(\mathbf G_m\)-gerbe over a proper coarse space. The definition includes the relevant boundedness, relative support, openness and semistable-reduction conditions. None may be inferred merely from the existence of fiberwise central charges.

This theorem can provide the closure (6). It does not provide (7) or (8), nor does it force a closure to remain inside the stable locus. Existence of suitable Bridgeland stability conditions on every strict Calabi–Yau threefold is also not an input available here.

There is a structural difference from the usual K3 argument. On a strict Calabi–Yau threefold,

\[
\operatorname{Ext}^2(E,E)\simeq
\operatorname{Ext}^1(E,E)^\vee,
\qquad
\operatorname{tr}:\operatorname{Ext}^2(E,E)
\longrightarrow H^2(X,\mathcal O_X)=0.
\tag{16}
\]

Thus simplicity does not kill the obstruction space. For generic point images, both groups in (16) already have dimension three. At a boundary, stability does not prevent an increase of the tangent space, a nonzero obstruction map, or new Ext groups between distinct stable objects. The equality \(\chi(E_m,E_n)=0\) does not exclude the latter: degree-one and degree-two contributions can cancel.

The abstract reconstruction theorem has the same missing content. [Toën–Vaquié, Definition 5.2 and Theorem 7.2](https://arxiv.org/pdf/1504.07748#page=17) starts with an orthogonal, detecting system of point objects, bounded and strongly cogenerating an open perfect t-structure. It constructs a smooth separated finite-type moduli space and identifies its properness as the condition for reconstruction by the resulting functor. It does not show that a generic point system survives with those properties at a boundary. The explicit conditions above isolate a portion of that survival problem without assuming full self-dg-algebra formality.

## Extending a complex is weaker than extending an equivalence

The specialization result in [Morimura, *Categorical generic fiber*, Theorem 1.4](https://arxiv.org/pdf/2111.00239#page=2) gives equivalences over a nonempty open subset of the base. It does not assert equivalence at a prescribed missing point. The quotient by complexes supported on the special fiber explains the distinction.

There is an elementary example entirely inside a constant strict Calabi–Yau family. Let \(X_R=X\times\operatorname{Spec}R\), and use the spherical object \(\mathcal O_X\). Its twist has kernel

\[
T=\operatorname{Cone}\bigl(
\mathcal O_{X\times X}\xrightarrow{\mathrm{ev}}\mathcal O_\Delta
\bigr).
\]

For a uniformizer \(t\), the perfect complex

\[
\widetilde T=
\operatorname{Cone}\bigl(
\mathcal O_{X_R\times_R X_R}
\xrightarrow{t\,\mathrm{ev}}\mathcal O_{\Delta_R}
\bigr)
\tag{17}
\]

restricts generically to the same equivalence. Its special fiber is

\[
\widetilde T_0\simeq
\mathcal O_\Delta\oplus\mathcal O_{X\times X}[1].
\tag{18}
\]

It sends a point sheaf to \(\mathcal O_x\oplus\mathcal O_X[1]\), which is not simple. This chosen extension is not an equivalence. Nevertheless the constant kernel \(T_R\) is an everywhere-equivalent extension of the very same generic kernel. Thus (17) is not a counterexample to categorical good reduction.

Likewise, composing equivalences with increasing powers of a line-bundle twist or spherical twist while keeping the target fixed is not a bad-reduction partner sequence. For a fixed strict \(X\),

\[
HH^1(X)=H^1(X,\mathcal O_X)\oplus H^0(X,T_X)=0.
\]

An equivalence kernel has this group as its first self-Ext, so its class is rigid in the moduli of kernels. A connected algebraic family of equivalences between two fixed strict threefolds cannot continuously run through increasing discrete twist powers. This does not prove properness when the geometric target itself varies.

## Two positive cases and the remaining gap

If the smooth source family is isotrivial, then the generic equivalence identifies the target's integral third-cohomology variation with a constant one. Local Torelli makes the target family locally isotrivial. A relative polarization has finite automorphism group because \(H^0(Y,T_Y)=0\); its monodromy is therefore killed by a finite base change. The resulting constant polarized target family has a smooth projective filling. This gives an unconditional geometric filling in the isotrivial case. It supplies no bound on the number of different constant partners.

Birational partners have additional geometric input: an ample class on the target has a strict transform on the source, permitting a relative divisor MMP. The existing [birational transport argument](rank-two-closure.md) uses the smooth intermediate families in [Lutz, Proposition 4.11 and the proof of Theorem 4.15](https://arxiv.org/html/2410.05949v3#S4.SS3). Extending that argument to every prescribed trait requires checking the Picard specialization and the restrictions of every relative flop. No unrestricted prescribed-trait extension theorem is claimed from that source here.

For a nonbirational partner there is no target ample divisor available on the source to run that argument. The categorical route now has a precise sufficient condition: obtain a projective stable-object closure and prevent the special Ext defects (7)–(8). The universal gerbe can be removed using the actual generic equivalence. Neither saturation of \(\operatorname{Perf}(\mathcal X/R)\), equality of full period variations, nor properness of semistable moduli proves the remaining Ext conditions.

Even a theorem filling every such trait would require a separate global argument to bound how many geometric point systems occur over the common period base. This note does not supply that finiteness or a uniform optimized generator bound.

Continuation on 2026-10-27, thirty-seventh batch: The [fixed-source rigidity and descent theorem](general-point-system-boundary-defect.md) shows that every actual partner of one constant strict source has a constant valuative extension, and its prescribed curve-ideal Hilbert closure is constant. Thus the special Ext defects discussed here do not occur in that fixed-source closure. They remain relevant when the source category varies; distinct discrete fixed-source partner indices still need a separate bound.
