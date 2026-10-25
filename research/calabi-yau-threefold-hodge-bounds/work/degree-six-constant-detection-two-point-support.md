# Degree-six constant detection from two residual points

Date: 2026-10-25. Status: a new full-section-ring detection theorem and cubic integration consequence, pending separate mathematical review. Supporting the primitive cubic lifts on two residual points forces a rank-two socle pairing. This removes the exceptional scalar left by the one-point argument. The conclusion concerns the entire kernel of the degree-six constant map, and hence also the actual cubic primary obstruction.

## Result

Use the Calabi–Yau, birational finite-base, exact cubic quotient, and residual general-position setting of [the one-dimensional residue theorem](degree-six-obstruction-one-dimensional-residue.md). Put

$$
a=h^0(Y,A)-3,\qquad
\beta=\operatorname{length}B>0,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta,\qquad
s=\dim E_6=\frac{\beta(\beta+1)}2.
$$

Assume

$$
\boxed{
a\ge\max\{M+4,s+1\},\qquad
d=\operatorname{length}\Gamma\ge2a+1.
}
\tag{1}
$$

For the full section ring, constant values on degree-six first syzygies detect the entire weight-minus-six obstruction:

$$
\boxed{
\sigma_6:T_R^2(-6)\hookrightarrow
\operatorname{Hom}_{\mathbf C}
\bigl(\operatorname{Tor}_2^P(R,\mathbf C)_6,\mathbf C\bigr).
}
\tag{2}
$$

Thus \(\ker\sigma_6=0\). This is not a claim that \(T_R^2(-6)=0\). The [primary constant calculation](cubic-primary-obstruction-constant-vanishing.md) consequently gives

$$
\boxed{\kappa_2|_{\ker c_3}=0.}
\tag{3}
$$

Every nonzero cubic-weight class in \(\ker c_3\) therefore integrates under the established extension hypotheses. It gives a canonical Gorenstein Fano fourfold extension with normal bundle \(3A\) and

$$
27H^3\le V_4.
\tag{4}
$$

In the numerical canonical Calabi–Yau branch, sufficient conditions are

$$
1\le\beta\le5,\qquad H^3\ge372,\qquad
0\le c_2(X)H\le2H^3+24,
\qquad\text{all base points smooth or cDV},
\tag{5}
$$

with the finite-base, birationality, and residual hypotheses retained. Under the same Chern ceiling, the [cubic cyclotomic theorem](cartier-cone-cyclotomic-constant-obstruction.md#the-cubic-primary-zero-locus) supplies the reverse inclusion, so

$$
\boxed{\kappa_2^{-1}(0)=\ker c_3.}
\tag{6}
$$

In particular, outside the bounded Fano branch \(27H^3\le V_4\), one has \(\ker c_3=0\). No nonzero tangent is produced by this theorem.

## Two independent residual evaluations

Fix three general linear parameters, their finite intersection \(Z=Z_{\mathrm{base}}\sqcup\Gamma\), and the restriction spaces \(F_i\). Write \(V_1=F_1\), of dimension \(a\), and

\[
L=\ker\!\left[
V_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))
\right].
\]

The target has dimension \(M\), so \(\dim L\ge4\). The residual evaluations span \(V_1^*\), and hence their restrictions span \(L^*\). Choose distinct \(p,q\in\Gamma\) with independent restricted evaluations. Choose \(\ell_p,\ell_q\in L\) such that

$$
\ell_p(p)\ne0,\quad\ell_p(q)=0,\qquad
\ell_q(p)=0,\quad\ell_q(q)\ne0.
\tag{7}
$$

Both vanish identically on \(Z_{\mathrm{base}}\). Hence

$$
K'=L\cap\ker(\operatorname{ev}_p)\cap\ker(\operatorname{ev}_q),
\qquad \dim K'\ge a-M-2\ge2.
\tag{8}
$$

Let \(E_{p,q}\subset F_3\) consist of trace-zero cubic sections supported on \(Z_{\mathrm{base}}\cup\{p,q\}\). It surjects onto the primitive cubic space \(C\simeq H^0(B,3A)\): after extending any prescribed base class to \(Z_{\mathrm{base}}\), the two residual values satisfy just one linear trace equation, with both coefficients nonzero.

Choose a nonzero primitive class and a base lift. Its possible residual values form an affine line. Avoiding the at most two points where one value vanishes gives a primitive lift \(z_0\) with

$$
z_0(p)\ne0,\qquad z_0(q)\ne0.
\tag{9}
$$

Extend its class to a primitive basis and lift the other elements into \(E_{p,q}\). Every \(x\in K'\) kills every lift already on \(Z\). No reducedness or square-zero condition on the parameter base is needed.

## A rank-two socle pairing

Choose a general quadratic parameter \(\eta\) invertible on \(Z\), and form \(Q=R/(S,\eta)\). Its socle trace is the complete-intersection trace after division by \(\eta\). Put

\[
H=\ell_p^2z_0,\qquad \tau(H)=1,\qquad
B_0(v,w)=\tau(vwz_0).
\]

The trace of \(H\) has only its nonzero contribution at \(p\). Equations (7)–(9) give

$$
\boxed{
B_0(\ell_p,\ell_p)=1,\qquad
B_0(\ell_p,\ell_q)=0,\qquad
B_0(\ell_q,\ell_q)\ne0.
}
\tag{10}
$$

The base contribution is zero, each diagonal isolates one residual point, and the mixed product vanishes on the whole support. Thus \(B_0\) has rank at least two for every admissible \(\eta\).

Let \(\mathcal A=(\operatorname{ann}_Q C)_1\) for the chosen cubic lift space. It contains \(K'\). Pairing \(xz_0=0\) with \(\ell_p\) and with \(\ell_q\) isolates the two residual contributions and shows

$$
\boxed{
K'\subseteq\mathcal A
\subseteq\ker(\operatorname{ev}_p)\cap\ker(\operatorname{ev}_q).
}
\tag{11}
$$

This preserves both conditions needed for primitive-row scalarity: at least two common annihilators and a residual common zero of the full annihilator.

## Remove the Artin scalar residue

Let \(h:N_Q\to Q\) have degree minus six and zero values through degree six. The [primitive-row proof](cubic-primary-symmetric-row-residue.md#scalarity-on-the-full-common-annihilator) applies to (11). Its equation-Koszul identities and polarization make every primitive row an endomorphism of \(\mathcal A\). Evaluation at \(p\) removes the quadratic-parameter term in its commutator; the residual eigenvalue argument makes it scalar. One symmetric sextic relation cochain removes all primitive rows, preserving the zero degree-six constants.

For the decomposable products, use [the previous exact reduction](degree-six-obstruction-one-dimensional-residue.md#reduce-every-decomposable-cubic-to-one-map), now with \(\ell=\ell_p\) and \(q_0=\ell_p^2\). Its degree-six syzygies give

$$
f_{vb,i}(x)=c_i(b)F_x(v),\qquad
F_x(v)=L_0(v)f(x),\qquad
L_0(v)=B_0(v,\ell_p),
\tag{12}
$$

where \(x\in\mathcal A\), \(v\) is linear, and \(b\) is quadratic. Symmetry of the three linear factors of a decomposable cubic gives

$$
B_0(w,t)L_0(v)f(x)
=B_0(v,t)L_0(w)f(x).
\tag{13}
$$

Set \(v=\ell_p\) and \(w=t=\ell_q\). By (10), the left coefficient is nonzero and the right coefficient is zero. Hence \(f(x)=0\) for every \(x\in\mathcal A\). Equation (12) kills every decomposable cubic-product value.

All cubic-product \(V\)-values now vanish after the sextic correction. The [degree-seven spanning identities](finite-base-degree-seven-obstruction-vanishing.md) express the \(\mathcal A\)-multiples of the alternating-quadratic and quartic-equation representatives using these values and degree-six syzygies. Their linear values are therefore annihilated by \(\mathcal A\). Residual general position permits at most one independent annihilator for a nonzero linear element, whereas \(\dim\mathcal A\ge2\). The values vanish, and the two families span the degree-seven strand.

Thus every compatible degree-seven residue with zero degree-six constants is a sextic coboundary in this reduction. The former scalar \(\lambda\) cannot survive the two-point choice. This is a statement about the degree-seven residue, not unrestricted vanishing of the whole Artin obstruction group.

## Return to the actual section ring

Suppose a nonzero class lies in \(\ker\sigma_6\), represented by \(h_R:N_R\to R\). It has zero values through degree six. Let \(G_7\) be the fixed minimal degree-seven syzygy space and let

\[
\mathcal D\subseteq\operatorname{Hom}_{\mathbf C}(G_7,R_1)
\]

be the restrictions of sextic coboundaries, with \(\dim\mathcal D\le s\). The full-ring detector through degree seven says \(h_R|_{G_7}\notin\mathcal D\). The space

\[
\mathcal L=\mathcal D+\mathbf C(h_R|_{G_7})
\]

has dimension at most \(s+1\le a\). By the [generic-projection lemma](degree-six-obstruction-one-dimensional-residue.md#transfer-the-bound-to-the-full-ring), a general three-plane \(S\subset R_1\) projects \(\mathcal L\) injectively into \(\operatorname{Hom}(G_7,R_1/S)\). Choose the linear parameters this generally, as well as geometrically generally, and then perform the two-point construction.

The parameter-preserving minimal resolution identifies the sextic equation and degree-seven syzygy spaces of \(R\) and \(Q\). The regular-parameter identity \(N_Q\simeq N_R\otimes_R Q\) reduces the actual map. Its constants stay zero and its degree-seven values are the projected original linear values. Every sextic cochain of \(Q\) comes from one on \(R\); hence the reduced coboundary space is exactly the projection of \(\mathcal D\).

The Artin calculation places the reduced \(h_R|_{G_7}\) in that projected coboundary space. Injectivity on \(\mathcal L\) contradicts \(h_R|_{G_7}\notin\mathcal D\). This proves (2). The argument constrains reductions of actual full-ring classes and uses the full-ring tail detector; it does not lift arbitrary Artin classes.

## Cubic integration and the numerical range

The primary obstruction of every class in \(\ker c_3\) has zero degree-six constants, so (2) proves (3). Later obstructions of a cubic-weight direction lie in weights \(-9,-12,\ldots\), where the established \(T_R^2(-m)=0\) for \(m\ge7\) applies. Thus every such class integrates. For a nonzero class, the intrinsic extension theorem gives the canonical Gorenstein Fano fourfold and (4).

Under (5), Lech gives \(M\le55\) and \(\operatorname{length}Z_{\mathrm{base}}\le60\), while Riemann–Roch gives

\[
a\ge H^3/6-3\ge59,\qquad s\le15.
\]

Hence \(a\ge M+4\) and \(a\ge s+1\). The estimate \(a\le H^3/3-1\) gives \(d\ge H^3-60\ge2a+1\). This verifies (1), including the standing \(H^3\ge730\) actual-minimum branch.

The cubic cyclotomic theorem under the Chern ceiling forces every nonzero primary zero to have zero cubic constants, proving (6). If \(27H^3>V_4\), a nonzero element of \(\ker c_3\) would contradict (4), so that kernel is zero.

The remaining issue is tangent existence. This theorem removes the scalar primary obstruction even for a one-dimensional cubic kernel, but does not show that the kernel is nonzero. Lower-weight directions and the unrestricted Hodge bound remain outside its conclusion.

