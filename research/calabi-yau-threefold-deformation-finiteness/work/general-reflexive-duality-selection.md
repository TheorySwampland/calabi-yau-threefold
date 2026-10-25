# Reflexive duality and local defect selection

Date: 2026-10-25. Status: a proposed general higher-cohomology theorem and an exact duality criterion for rational selection on a canonical target. The deductions await independent review. Unrestricted deformation finiteness remains unresolved.

Continuation: [the all-Schur extension](general-schur-defect-connection.md) proves uniform growing-weight vanishing and the paired defect identity for every Schur tensor, and replaces the arithmetic-progression growth condition by a positive normalized limsup along arbitrary weights. Its cubic-zero residual has all Schur modules MCM and admits local torsion-free volume-preserving connections; no flatness conclusion is obtained.

Continuation: [the cotangent-fiber estimate](general-cotangent-fiber-defect.md) bounds each local defect below by the number of generators of the reflexive symmetric power minus multiplicity times rank. Four algebraically independent positive-degree elements in the special fiber yield the linear normalized growth required here. Forcing that fiber condition at an arbitrary nonquotient canonical germ remains open.

Stronger consequence: the [equidimensional cover theorem](general-equidimensional-chern-cover.md#local-defect-becomes-a-global-exclusion) shows that the spanning conclusion below forces positive augmented irregularity and quotient singularities in this ample-section setup. Every symmetric local Ext defect then vanishes. Thus either positive-defect hypothesis in conclusion 3 is actually excluded on the reduced target; universal growth at nonquotient germs is still unproved.

## Result

Let \(Y\) be a normal projective Gorenstein canonical threefold with \(\omega_Y\simeq\mathcal O_Y\), and let
\[
f:X\longrightarrow Y
\]
be a projective smooth strict crepant resolution. Put \(c_Y(L)=c_2(X)f^*L\). Suppose that \(\beta\) is nef, \(\nu(\beta)=2\), \(c_Y(\beta)=0\), and its restriction to a general sufficiently ample Cartier surface is ample. Let \(W\) be its minimal rational linear envelope.

Write
\[
\mathcal E_m=(\operatorname{Sym}^m\Omega_Y^{[1]})^{**},
\qquad
\mathcal E_m^*=(\operatorname{Sym}^mT_Y)^{**},
\qquad
r_m=\binom{m+2}{2},
\tag{RD1}
\]
and define the nonnegative integer
\[
d_m=\operatorname{length}_Y
\mathcal Ext_Y^1(\mathcal E_m,\mathcal O_Y).
\tag{RD2}
\]
The sheaf in (RD2) has finite support even when \(Y\) has singular curves.

There are three conclusions.

1. For Cartier classes \(L_j=t_j\beta+\delta_j\), where \(t_j\to\infty\) and the errors \(\delta_j\) are bounded, and nonnegative integers \(m_j=o(t_j)\), one has
    \[
    H^q(Y,\mathcal E_{m_j}\otimes L_j)
    =H^q(Y,\mathcal E_{m_j}^*\otimes L_j)=0
    \qquad(q\ge2,\ j\gg0).
    \tag{RD3}
    \]
    A fixed symmetric degree is allowed. No complete-intersection or embedding-dimension condition is needed.
2. For every Cartier class \(L\in W\),
    \[
    \boxed{
    \chi(Y,\mathcal E_m\otimes L)
    +\chi(Y,\mathcal E_m^*\otimes L)
    =\frac{r_mL^3}{3}+d_m.
    }
    \tag{RD4}
    \]
    Both sheaves are twisted by the same \(L\). There is no virtual-Euler term.
3. Rational nef Chern-zero classes span \(W\) under either of the following local conditions:
    * \(W^3\equiv0\), and \(d_m>0\) for at least one fixed \(m\).
    * There are \(a,b\in\mathbb Z_{>0}\) and \(c>0\) such that
        \[
        \frac{d_{ak+b}}{r_{ak+b}}\ge c(ak+b)
        \qquad(k\gg0).
        \tag{RD5}
        \]

All selected classes retain the original null-curve equations and the preceding null-flop history. If \(\beta^2W=0\), a nonzero selected class supplies a fibration by the accepted numerical-semiampleness input. The [full-null contraction theorem](general-full-null-contraction.md) and [incidence theorem](general-null-incidence-selection.md) already supply this target and its ample surface once the original numerical-dimension-two nef class is attained.

The local hypotheses in conclusion 3 are substantive. Quotient singularities can have \(d_m=0\) for every \(m\). A positive first defect alone does not establish the growth in (RD5), and an arbitrary tangent envelope need not have identically zero cubic. The [finite singular-hypersurface cover theorem](general-canonical-defect-cost.md#a-finite-hypersurface-cover) supplies linear normalized growth, while the [surface-cone Chern criterion](general-local-symmetric-defect-selection.md#surface-riemannroch) supplies cubic normalized growth. A single such isolated point suffices, with no restriction on the other canonical singularities in the stated setup.

## An adjoint module on the main projective component

The higher-cohomology argument works more generally for a reflexive sheaf \(\mathcal F\) of rank \(r\), locally free on \(U=Y_{\mathrm{reg}}\), with trivial determinant there. We will apply it to \(\Omega_Y^{[1]}\) and \(T_Y\), both of rank three.

Let \(V\) be the reduced closure of \(\mathbf P_U(\mathcal F|_U)\) in \(\mathbf P_Y(\mathcal F)\), with the quotient convention
\[
\pi_*\mathcal O_{\mathbf P_U(\mathcal F)}(m)
=\operatorname{Sym}^m\mathcal F|_U.
\]
Thus \(V\) is integral of dimension \(r+2\), and its tautological line bundle \(\mathcal O_V(\theta)\) is relatively ample. Other components of the projectivization are not included. No assertion that \(V\) is normal, Cohen–Macaulay, or Gorenstein is made.

Choose a projective resolution \(h:R\to V\) that is an isomorphism over \(U\), and set \(p=\pi h\). Define the fixed coherent rank-one torsion-free module
\[
\mathcal M=h_*\omega_R\otimes\mathcal O_V(r\theta).
\tag{RD6}
\]
Over \(U\), the projective-bundle canonical formula and \(\omega_U\simeq\det\mathcal F|_U\simeq\mathcal O_U\) give
\[
\omega_{V|_U}=\mathcal O_{V|_U}(-r\theta),
\qquad
\mathcal M|_{V|_U}=\mathcal O_{V|_U}.
\tag{RD7}
\]
In contrast to the earlier [adjoint-ideal construction](general-adjoint-singular-selection.md#an-adjoint-ideal-with-controlled-support), \(\mathcal M\) need not be an ideal in \(\mathcal O_V\). Only (RD6)–(RD7) are required.

Grauert–Riemenschneider vanishing gives \(R^{>0}h_*\omega_R=0\). This also holds for nonnormal \(V\), by factoring through its finite normalization; see the zero-boundary case of [Fujino, Proposition 1.11](https://www.math.kyoto-u.ac.jp/~fujino/Higher.pdf#page=6). Projection formula therefore gives
\[
Rh_*\omega_R((m+r)h^*\theta)=\mathcal M(m\theta).
\tag{RD8}
\]

For every \(m\ge0\),
\[
R^q\pi_*\mathcal M(m\theta)=0\qquad(q>0).
\tag{RD9}
\]
Indeed, if \(A\) is ample on \(Y\), then \((m+r)\theta+k\pi^*A\) is ample on \(V\) for \(k\gg0\). Its pullback to \(R\) is nef and big. Smooth Kawamata–Viehweg vanishing kills the positive cohomology of \(\omega_R((m+r)h^*\theta+kp^*A)\). Apply (RD8), and then Leray and Serre vanishing on \(Y\), to identify these groups with the global sections of the corresponding higher direct images for sufficiently large \(k\). A coherent sheaf whose sufficiently positive twists have no sections is zero. This proves (RD9) without a lower threshold on \(m\).

Put
\[
\mathcal G_m=\pi_*\mathcal M(m\theta).
\]
It is torsion-free: multiplication by a nonzero base function is injective on the rank-one torsion-free module on the dominating integral space \(V\). By (RD7), restriction gives an injection
\[
0\longrightarrow\mathcal G_m
\longrightarrow(\operatorname{Sym}^m\mathcal F)^{**}
\longrightarrow\mathcal Q_m\longrightarrow0,
\tag{RD10}
\]
where \(\operatorname{Supp}\mathcal Q_m\subseteq\operatorname{Sing}Y\), hence has dimension at most one. This comparison on the base is the reason vertical components of the original projectivization no longer require a dimension estimate.

## Growing-degree vanishing

Choose a very ample Cartier \(A\) such that \(\beta|_S\) is ample for a general \(S\in|A|\). Choose \(S\) also general for the fixed smooth \(R\), so that \(B=p^{-1}S\) is smooth. Bertini applies to the basepoint-free pullback system. The general inverse image is integral, and the restriction \(B\to V\times_Y S\) is birational; any exceptional divisor whose image has dimension at most one cannot dominate the general surface \(S\).

Fix \(a>0\) such that \(\theta+a\pi^*A\) is ample on \(V\). Boundedness of the errors permits a fixed \(b>0\) such that every \(\delta_j+bA\) is ample. Put
\[
D_j=(m_j+r)h^*\theta+p^*L_j,
\qquad N_j=a(m_j+r)+b.
\tag{RD11}
\]
The divisor
\[
D_j+N_jB
=(m_j+r)h^*(\theta+a\pi^*A)
+p^*(t_j\beta+\delta_j+bA)
\]
is nef and big. Thus \(H^{>0}(R,\omega_R(D_j+N_jB))=0\).

On \(B\), the divisor \((D_j+kB)|_B\) is nef and big for every \(k\ge0\), once \(j\) is large. After extracting the ample block \((m_j+r)(\theta+a\pi^*A)\), its worst base term is
\[
\bigl(t_j\beta+\delta_j-a(m_j+r)A\bigr)|_S.
\tag{RD12}
\]
This is ample because \(\beta|_S\) is ample and \(m_j=o(t_j)\). Pullback of the resulting ample divisor on the main component over \(S\) is nef and big on \(B\). Kawamata–Viehweg vanishing consequently kills all positive cohomology of the restriction layers in
\[
0\longrightarrow\omega_R(D_j+(k-1)B)
\longrightarrow\omega_R(D_j+kB)
\longrightarrow\omega_B((D_j+(k-1)B)|_B)
\longrightarrow0.
\tag{RD13}
\]
Descending from \(k=N_j\) to \(k=1\) proves
\[
H^q(R,\omega_R(D_j))=0\qquad(q\ge2).
\]
Equations (RD8)–(RD9) identify this with \(H^q(Y,\mathcal G_{m_j}\otimes L_j)\). In (RD10), the quotient has no cohomology in degrees at least two. The long exact sequence therefore gives the asserted vanishing for the reflexive hull. It is a surjection in degree two; an isomorphism is not needed. Applying the argument to the cotangent and tangent sheaves proves (RD3).

## The finite duality defect

Let \(\mathcal E\) be any reflexive sheaf on a normal Gorenstein threefold. At a codimension-two point its stalk has depth two and is maximal Cohen–Macaulay over the two-dimensional Gorenstein local ring. At a closed point its depth is at least two. Local duality consequently gives
\[
\mathcal Ext_Y^q(\mathcal E,\mathcal O_Y)=0\quad(q\ge2),
\qquad
\dim\operatorname{Supp}\mathcal Ext_Y^1(\mathcal E,\mathcal O_Y)\le0.
\tag{RD14}
\]
The duality input is [Stacks Project, Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0AAK), applied after completion. Completion preserves these finite lengths.

Since \(\omega_Y\simeq\mathcal O_Y\) and \(\dim Y=3\), global Serre duality gives
\[
\chi(R\mathcal Hom_Y(\mathcal E,\mathcal O_Y))=-\chi(Y,\mathcal E).
\]
Using (RD14) in this equality yields
\[
\boxed{
\chi(Y,\mathcal E)+\chi(Y,\mathcal E^*)
=\operatorname{length}\mathcal Ext_Y^1(\mathcal E,\mathcal O_Y).
}
\tag{RD15}
\]
For (RD1), the dual is the reflexive symmetric tangent power because the two sheaves agree on the smooth locus and are reflexive.

## Twisting without a local complete intersection hypothesis

Let \(\tau_Y:G_0(Y)\to A_*(Y)_{\mathbb Q}\) be the singular Riemann–Roch transformation. We use compatibility with tensoring by a line bundle, proper pushforward, and restriction to the smooth open set; these are the transformation properties in [Baum–Fulton–MacPherson, *Riemann–Roch for singular varieties*, §0 and Chapter I, §6](https://www.numdam.org/article/PMIHES_1975__45__101_0.pdf#page=3). They imply
\[
\chi(Y,\mathcal E\otimes L)=\deg(e^{c_1(L)}\cap\tau_Y(\mathcal E)).
\tag{RD16}
\]

Rationality of the singularities gives \(Rf_*\mathcal O_X=\mathcal O_Y\). Thus
\[
\tau_Y(\mathcal O_Y)=f_*\operatorname{td}(X),
\qquad
12\tau_Y(\mathcal O_Y)_1=f_*c_2(X),
\qquad
\tau_Y(\mathcal O_Y)_2=0.
\tag{RD17}
\]
Here the subscript is cycle dimension. On \(U\), the rank-three symmetric character has
\[
\operatorname{ch}_1(\mathcal E_m|_U)=0,
\qquad
\operatorname{ch}_2(\mathcal E_m|_U)
=-\frac{r_m m(m+3)}{12}\,c_2(T_U).
\tag{RD18}
\]
The tangent dual has the same first and second characters. The smooth Riemann–Roch formula, followed by the Chow localization sequence for \(Y\setminus U\), now gives
\[
\tau_Y(\mathcal E_m)_3=r_m[Y],
\qquad
\tau_Y(\mathcal E_m)_2=0,
\]
and
\[
\tau_Y(\mathcal E_m)_1
=\frac{r_m(1-m(m+3))}{12}\,f_*c_2(X)+\Gamma_m,
\tag{RD19}
\]
where \(\Gamma_m\) is a rational one-cycle supported on the singular curves. There is no such term if the singularities are isolated. The corresponding tangent expression may have a different cycle on those same curves.

The established [canonical singular-curve correction](general-canonical-null-selection.md#the-singular-curve-correction) implies \(\beta C=0\) for every singular curve, because \(c_Y(\beta)=0\). Each equation is rational, so it holds on all of \(W\). Also \(c_Y|_W=0\). Consequently (RD16)–(RD19) give, for \(L\in W\),
\[
\chi(Y,\mathcal E_m\otimes L)=\frac{r_mL^3}{6}+\chi(Y,\mathcal E_m),
\]
and the same formula for \(\mathcal E_m^*\). Adding these and using (RD15) proves (RD4). The argument uses the intrinsic crepant Chern functional; no virtual tangent complex on \(Y\) is required.

## From local defect to rational selection

A nonzero section of either sheaf in (RD1), twisted by a Cartier \(L\), forces \(L\) to be pseudoeffective. Indeed, restrict to \(U\), pull the tensor to \(X\), and clear exceptional poles. The established [tensor-section descent](general-adjoint-singular-selection.md#section-obstruction-without-smallness) applies to tangent tensors as cotangent tensors via \(T_X\simeq\Omega_X^2\). It descends pseudoeffectivity of the Cartier class after clearing the exceptional divisor. Smallness or \(\mathbb Q\)-factoriality of \(Y\) is unnecessary.

Let \(W_0\) be the rational span of rational pseudoeffective classes in \(W\), and suppose \(W_0\ne W\). Minimality gives \(\beta\notin W_0\). Integral approximants \(L_j=t_j\beta+O(1)\) lie outside \(W_0\) for large \(j\), hence are not pseudoeffective. The section obstruction and (RD3) give
\[
\chi(Y,\mathcal E_{m_j}\otimes L_j)
\le0,
\qquad
\chi(Y,\mathcal E_{m_j}^*\otimes L_j)\le0.
\tag{RD20}
\]

If \(W^3\equiv0\), choose a fixed \(m\) with \(d_m>0\). Then (RD4) makes the sum in (RD20) equal to \(d_m>0\), a contradiction. This proves the first criterion.

For (RD5), the transverse case \(\beta^2W\ne0\) already has rational selection by the [big-direction theorem](general-exceptional-chern-correction.md#the-transverse-numerical-dimension-two-branch), applied on \(X\) and descended in the envelope. Thus suppose
\[
\beta^2W=0.
\tag{RD21}
\]
Choose integral approximants with absolute error tending to zero,
\[
L_j=t_j\beta+\delta_j\in W,
\qquad \delta_j\to0,
\qquad t_j\to\infty.
\tag{RD22}
\]
Such a sequence follows from recurrence of the line in the compact torus \(W/(W\cap N^1(Y)_{\mathbb Z})\). A Cartier sublattice may be used throughout. Since \(W_0\) is a proper linear subspace not containing \(\beta\), these approximants still lie outside it eventually. Equation (RD21) gives
\[
L_j^3=3t_j\beta\delta_j^2+\delta_j^3
=O(t_j\|\delta_j\|^2+\|\delta_j\|^3).
\tag{RD23}
\]
Choose \(m_j\) in the progression from (RD5), at bounded distance from
\[
\max\{\sqrt{t_j},\ t_j\sqrt{\|\delta_j\|}\}.
\tag{RD24}
\]
Then \(m_j\to\infty\), \(m_j=o(t_j)\), and \(L_j^3=o(m_j)\). Dividing (RD4) by \(r_{m_j}\) gives
\[
\frac{\chi(\mathcal E_{m_j}\otimes L_j)
+\chi(\mathcal E_{m_j}^*\otimes L_j)}{r_{m_j}}
=\frac{L_j^3}{3}+\frac{d_{m_j}}{r_{m_j}}>0
\]
for large \(j\), contradicting (RD20). This proves that rational pseudoeffective classes span \(W\).

Pull the span to \(X\). Its Chern functional is zero, and the established [small-fixed-part selection theorem](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) supplies a rational nef span in that same envelope. The classes descend nef to \(Y\). Exact envelope transport through [full-null contraction](general-full-null-contraction.md#exact-transport-of-the-rational-envelope) returns them to the original smooth model, if such a reduction preceded the argument. Rationality of every retained curve functional preserves all null constraints.

## Scope of the new criterion

The main projective component and its adjoint module remove the earlier auxiliary-space embedding-dimension restriction from higher-cohomology vanishing. The remaining local question is quantitative: does a reflexive symmetric tensor fail to be maximal Cohen–Macaulay often enough, and with sufficiently large defect relative to its rank?

The positive terms in (RD4) are actual finite lengths. They cannot cancel between different singular points. They also do not contain a third-Chern or virtual-Euler sign. This permits a local positive result at one point to be used while other singularities, including singular curves, remain unrestricted within the stated canonical setup.

For an isolated singularity, the [first-defect identity](general-canonical-defect-cost.md#the-first-defect-is-the-deformation-dimension) identifies it with the dimension of its infinitesimal deformation space. Hence a nonrigid isolated point suffices when \(W^3\equiv0\). Rigidity is not equivalent to being a quotient singularity, and this observation alone does not handle every point. The [square-zero canonical reduction](general-square-zero-null-contraction.md) supplies a separate fixed-index continuation in numerical dimension one, using an auxiliary surface-ample class rather than the original square-zero class. General growth in (RD5), smooth Euler-zero selection, actual nef attainment, primitive movable-volume boundedness and ordinary smooth-model finiteness remain separate questions.
