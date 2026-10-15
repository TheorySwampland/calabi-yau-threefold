# The punctual correction in reflexive foliation incidence

## Result

Let \(X\) be a smooth connected projective complex threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\) be a canonical codimension-one foliation, and set

\[
E=T_{\mathcal F},\qquad F=E^*,\qquad N=\det E^*.
\]

Assume

\[
N\text{ is nef},\qquad \nu(N)=1,
\qquad c_2(X)c_1(N)=0.
\tag{1}
\]

Use the singular-scheme decomposition

\[
0\longrightarrow E\longrightarrow T_X
\longrightarrow I_Z\otimes N\longrightarrow0,
\qquad
0\longrightarrow U\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_C\longrightarrow0,
\]

where \(C\) is the pure Cohen–Macaulay curve and \(U\) has finite length \(\lambda\). The exact Chern identity is

\[
\boxed{e(X)+\lambda=-2\chi(\mathcal O_C)=\xi[S].}
\tag{2}
\]

Here the projectivized reflexive sheaf \(P=\mathbf P_X(F)\) is an integral local complete intersection of dimension four, \(\xi=c_1(\mathcal O_P(1))\), and the zero scheme of its tautological anchor section is the pure curve

\[
S=\mathbf P_X(M),
\qquad
M=\omega_C\otimes N^{-1}|_C.
\tag{3}
\]

For every component \(B\) of \(C_{\mathrm{red}}\), let \(H_B\) be its horizontal kernel lift, \(\mu_B\) its generic scheme multiplicity, and \(K_B\) the normalized kernel line from [Incidence kernel isotropy](incidence-kernel-isotropy.md). Put \(E_B=(\nu^*E)/\mathrm{torsion}\) on the normalization \(\nu:\widetilde B\to B\), and define the effective determinant defect \(\Delta_B\) by

\[
\det E_B=N_B^{-1}(-\Delta_B),
\qquad N_B=\nu^*N.
\]

This divisor is supported over the nonfree locus of \(E\). Let

\[
\Xi=\{x\in C:\mu(M_x)=2\},
\]

where \(\mu\) denotes the minimal number of local generators. This is a finite set. For positive integers \(\epsilon_x\),

\[
\boxed{
e(X)+\lambda
=\sum_B\mu_B\bigl(\deg K_B^*-\deg\Delta_B\bigr)
 +\sum_{x\in\Xi}\epsilon_x.
}
\tag{4}
\]

The Chern correction is \(+\lambda\). The horizontal degree has the additional subtraction \(-\deg\Delta_B\). Consequently (4) does not prove either \(e(X)+\lambda\ge0\) or \(\chi(\mathcal O_C)\le0\). Those provisional sign claims are withdrawn: the reflexive isotropy construction proves \(\deg K_B^*\ge0\), whereas the actual tautological line is \(K_B^*(-\Delta_B)\). The canonical pinch-point example below shows that the isotropy determinant need not descend to the square of that line.

The proof also gives the local bounds

\[
\boxed{\mu(F_x)\le4,\qquad \mu(M_x)\le2.}
\tag{5}
\]

These follow from canonicity and hold independently of the numerical assumptions (1). The previously established kernel isotropy positivity is an input. Its distinction from tautological positivity is essential in the reflexive case.

## The dual anchor and its cokernel

On a smooth threefold, a reflexive sheaf is locally free away from finitely many points and has local projective dimension at most one. The latter follows from depth at least two and Auslander–Buchsbaum; see [Stacks Project, Proposition 10.111.1](https://stacks.math.columbia.edu/tag/090U). Thus \(F\) has a global two-term vector-bundle resolution: choose a sufficiently negative locally free surjection onto \(F\), whose kernel is locally free.

Dualizing the foliation sequence gives

\[
0\longrightarrow N^{-1}\longrightarrow\Omega_X^1
\xrightarrow{\beta}F\longrightarrow M\longrightarrow0,
\tag{6}
\]

where

\[
M=\mathcal E xt^1(I_Z\otimes N,\mathcal O_X)
\simeq\mathcal E xt^2(\mathcal O_C\otimes N,\mathcal O_X)
\simeq\omega_C\otimes N^{-1}|_C.
\tag{7}
\]

A finite-length sheaf on a smooth threefold has no sheaf Ext below degree three, which removes \(U\) from (7). The same duality and the identification \(\operatorname{length}\mathcal E xt^1(E,\mathcal O_X)=\lambda\) are established in [Foliation Chern defect](foliation-chern-defect.md).

When \(C\) is empty, interpret \(M\) and its projectivization as empty. No isolated singular component is silently inserted into the pure curve.

## A determinant bound at a point

Fix a point \(x\in X\), put \(R=\mathcal O_{X,x}\), and choose a minimal presentation

\[
0\longrightarrow R^r\xrightarrow{A}R^{r+2}
\longrightarrow F_x\longrightarrow0.
\tag{8}
\]

Here \(r=0\) at a free point. If \(r>0\), every entry of \(A\) belongs to the maximal ideal \(\mathfrak m\). Lift the dual anchor \(\beta:R^3\to F_x\) to a matrix

\[
B=(b_1,b_2,b_3):R^3\longrightarrow R^{r+2},
\qquad \rho=\operatorname{rank}(B\bmod\mathfrak m).
\tag{9}
\]

The rank \(\rho\) is intrinsic: changing a lift adds \(A\) times another matrix, and \(A\bmod\mathfrak m=0\).

The coefficients of a local defining one-form \(\omega\) for the foliation are, up to alternating signs and an overall unit,

\[
\det[A,b_2,b_3],\qquad
-\det[A,b_1,b_3],\qquad
\det[A,b_1,b_2].
\tag{10}
\]

Here \([A,b_i,b_j]\) is the square \((r+2)\)-by-\((r+2)\) matrix formed from all \(r\) columns of \(A\) and the two indicated columns of \(B\).

To justify the absence of an extra factor in (10), use the determinant identification

\[
\det F\simeq
\det(R^{r+2})\otimes\det(R^r)^{-1}.
\]

On the locally free locus of \(F\), wedging \(\beta\) twice in this determinant line gives exactly the determinants in (10). Under a local volume form, \(\bigwedge^2\beta\) is the defining one-form of the saturated distribution: it is dual to \(\bigwedge^2(E\to T_X)\). Both determinant lines extend over the isolated nonfree locus, and their identification remains an isomorphism. Thus the two expressions agree up to a holomorphic unit, not a function vanishing at \(x\). Equivalently, a nonunit common factor would create a divisorial zero of the saturated defining form.

In every determinant in (10), the \(r\) columns from \(A\) contribute at least order \(r\). The two columns from \(B\), modulo \(\mathfrak m\), have rank at most \(\min(2,\rho)\). Elementary row and column changes, or the multilinearity of the determinant, therefore give

\[
\operatorname{ord}_x(\omega)
\ge r+\max(0,2-\rho).
\tag{11}
\]

The order in (11) is the minimum order of the three coefficients in a holomorphic coordinate frame.

## What canonicity forces

Blow up the smooth threefold at \(x\), with exceptional divisor \(D\). If \(m\) is the divisorial common factor of the pulled-back defining one-form, then

\[
m\ge\operatorname{ord}_x(\omega),
\qquad
K_{\mathcal F'}=\pi^*K_{\mathcal F}+(2-m)D.
\tag{12}
\]

Pullback of a holomorphic differential adds no pole, proving the first inequality. The second identity follows from \(K_{X'}=\pi^*K_X+2D\) and saturation of the pulled-back conormal form. Canonicity requires \(2-m\ge0\). Hence

\[
\operatorname{ord}_x(\omega)\le2.
\tag{13}
\]

Combining (11) and (13) yields

\[
r\le2,
\qquad
\rho\ge r.
\tag{14}
\]

For \(r=1\), rank zero in (9) would force order at least three; for \(r=2\), rank at most one would do the same. Since \(\mu(F_x)=r+2\) and (6) gives

\[
\mu(M_x)=r+2-\rho,
\tag{15}
\]

equations (14)–(15) prove (5). No classification of nonsimple point singularities or numerical hypothesis on \(N\) has been used.

The generic rank-zero curve is already excluded by canonicity, as in the locally free incidence argument. Alternatively, at the general point of a singular-curve component the canonical transverse product classification supplies rank one directly. Thus \(\mu(M_x)=1\) at a general closed point of each component, and the set \(\Xi\) is finite.

## The projectivization is the main component

Use the quotient convention

\[
p:P=\operatorname{Proj}_X\operatorname{Sym}F\longrightarrow X,
\qquad \xi=c_1(\mathcal O_P(1)).
\]

Locally, (8) realizes \(P\) inside \(\operatorname{Spec}R\times\mathbf P^{r+1}\) by \(r\) equations linear in the projective coordinates. Away from the finite nonfree set it is a \(\mathbf P^1\)-bundle and has dimension four. Over a nonfree point, (14) bounds its fiber by \(\mathbf P^3\), of dimension strictly less than four.

Every component of an \(r\)-equation locus in the smooth ambient space of dimension \(r+4\) has dimension at least four. A component cannot be contained in one of the exceptional fibers. Therefore the projectivization has only the unique component dominating \(X\), and has pure dimension four. The equations form a regular sequence, by [Stacks Project, Lemma 10.104.2](https://stacks.math.columbia.edu/tag/02JN). It is consequently Cohen–Macaulay. Its generic point belongs to the smooth \(\mathbf P^1\)-bundle locus, so it is generically reduced; the Cohen–Macaulay property excludes embedded associated components. Hence \(P\) is integral.

In particular no extra four-dimensional vertical component has to be removed from \(\operatorname{Proj}\operatorname{Sym}F\). The whole projectivization is the main component needed for the Chern calculation, though it need not be smooth or normal.

## The tautological zero curve

The map used on a reflexive projectivization is

\[
p^*\Omega_X^1\xrightarrow{p^*\beta}p^*F
\twoheadrightarrow\mathcal O_P(1).
\]

Dualizing this composite, whose source is a vector bundle, defines a section

\[
s\in H^0(P,p^*T_X\otimes\mathcal O_P(1)).
\tag{16}
\]

It is unnecessary, and generally incorrect, to insert an identification \((p^*F)^*=p^*E\) at nonfree points.

A quotient of \(F\) annihilates \(\operatorname{im}\beta\) exactly when it factors through its cokernel \(M\). Consequently the zero scheme of (16) is scheme-theoretically

\[
Z(s)=\mathbf P_X(M)=S.
\tag{17}
\]

By (5) its fibers over \(C\) are points or \(\mathbf P^1\); a general fiber over every curve component is a point. Thus \(\dim S\le1\). Since \(P\) is a Cohen–Macaulay fourfold and (16) has three local equations, a nonempty zero locus has dimension at least one. Again the dimension criterion makes the three equations a regular sequence. Hence \(S\) is a pure Cohen–Macaulay curve and

\[
[S]=c_3(p^*T_X\otimes\mathcal O_P(1))\cap[P].
\tag{18}
\]

The same formula holds with both sides zero if \(S\) is empty. The regular-section cycle formula is [Stacks Project, Lemma 42.44.1](https://stacks.math.columbia.edu/tag/0FA8); its hypotheses allow the present Cohen–Macaulay ambient scheme.

At the general point of \(B\), \(E\) is locally free and the incidence calculation identifies the generic multiplicity of \(H_B\) in \(S\) with \(\mu_B\). The only vertical curves are the fibers \(S_x\simeq\mathbf P^1\) for \(x\in\Xi\), each occurring with a positive integral cycle multiplicity \(\epsilon_x\). Thus

\[
[S]=\sum_B\mu_B[H_B]
 +\sum_{x\in\Xi}\epsilon_x[S_x].
\tag{19}
\]

The tautological degree on a vertical fiber is one. The horizontal degree requires the determinant defect calculated next. The resulting exact identity is

\[
\xi[S]
=\sum_B\mu_B\bigl(\deg K_B^*-\deg\Delta_B\bigr)
 +\sum_{x\in\Xi}\epsilon_x.
\tag{20}
\]

## The horizontal determinant defect

The natural determinant map \(\bigwedge^2E\to\det E=N^{-1}\), pulled back to \(\widetilde B\), gives a nonzero map of line bundles

\[
\det E_B\longrightarrow N_B^{-1}.
\]

Its zero divisor is the effective divisor \(\Delta_B\) defined above. It is an isomorphism wherever \(E\) is locally free. The rank-two reflexive identity \(F\simeq E\otimes N\) therefore gives

\[
F_B:=(\nu^*F)/\mathrm{torsion}
\simeq E_B\otimes N_B
\simeq E_B^*(-\Delta_B).
\tag{20a}
\]

In particular \(F_B\) is generally different from \(E_B^*\).

The kernel \(K_B=\ker(E_B\to\nu^*T_X)\) is a line subbundle. On the general locally free rank-one locus, the alternating determinant identification takes the image of the dual anchor to \(K_B\otimes N_B\). Its saturation in \(F_B\) is therefore this line subbundle everywhere. The quotient defining the normalized horizontal lift is consequently

\[
\begin{aligned}
L_B
&=F_B/(K_B\otimes N_B)\\
&\simeq(E_B/K_B)\otimes N_B\\
&\simeq K_B^*\otimes\det E_B\otimes N_B\\
&\simeq K_B^*(-\Delta_B).
\end{aligned}
\tag{20b}
\]

The quotient \(\nu^*F\twoheadrightarrow L_B\) extends the unique generic incidence direction, so its image is \(H_B\), with normalization \(\widetilde B\). Thus \(\mathcal O_P(1)|_{\widetilde H_B}=L_B\), proving (20).

The isotropy action remains holomorphic on \(K_B\) and supplies a nonzero trace or determinant section of \(K_B^*\) or \((K_B^*)^2\). A section of the latter line bundles gives a section of \(L_B\) or \(L_B^2\) only when its zero divisor contains \(\Delta_B\) or \(2\Delta_B\), respectively. That extra divisibility does not follow from the extension of the isotropy action.

Generically Kupka components nevertheless have \(\deg L_B\ge0\). The global Koszul construction in [Persistent Kupka curve](persistent-kupka-curve.md) supplies \(\sigma=[d\omega]\in H^0(C,M)\); its construction does not require the extra hypotheses used there to prove global nonvanishing. At each Kupka generic point, \(\sigma\) generates \(M\). Composing its pullback with the universal quotient \(p^*M\twoheadrightarrow\mathcal O_S(1)\) therefore gives a section nonzero on every generically Kupka horizontal component. Its pullback to \(\widetilde H_B\) proves \(\deg L_B\ge0\). The unresolved negative contribution is confined to the generically trace-zero component union, denoted \(R\).

## The third-Chern correction

Choose a global vector-bundle resolution

\[
0\longrightarrow A\longrightarrow B\longrightarrow F\longrightarrow0,
\qquad \operatorname{rank}B=\operatorname{rank}A+2.
\]

Inside \(\mathbf P_X(B)\), the projectivization \(P\) is the zero locus of the regular section of \(p^*A^*\otimes\mathcal O(1)\). Its regularity follows from the established pure dimension four; a nonminimal presentation only adds locally eliminable equations. The projective-bundle formula and this regular-section class give

\[
p_*\bigl(\xi^{j+1}\cap[P]\bigr)
=\left[\frac{c(A^*)}{c(B^*)}\right]_j
\quad(0\le j\le3).
\tag{21}
\]

Equivalently, if \(c_i(F)\) denotes the Chern class defined by its vector-bundle resolution, (21) is the signed inverse-Chern series. In particular,

\[
\begin{aligned}
p_*\xi&=1,\\
p_*\xi^2&=c_1(F),\\
p_*\xi^4&=c_1(F)^3-2c_1(F)c_2(F)+c_3(F).
\end{aligned}
\tag{22}
\]

These identities follow from [the projective-bundle formula](https://stacks.math.columbia.edu/tag/02TV) and [the defining Chern relation](https://stacks.math.columbia.edu/tag/02TZ), applied to the vector bundles \(A,B\). [Reflexive projectivization and its third Segre correction](reflexive-projectivization-segre.md) gives the full integral Chow derivation and the exact \(+2[\mathcal E xt^1(F,\mathcal O_X)]\) correction relative to \(c(E)^{-1}\). The local presentation \(0\to R\xrightarrow{(a,b,c)}R^3\to F\to0\) is its hypersurface case: \(P\) is \((aU+bV+cW=0)\), and the whole exceptional \(\mathbf P^2\) lies in the integral main component. It is not an additional top-dimensional component to subtract.

For a rank-two reflexive sheaf,

\[
F=E^*\simeq E\otimes N,
\qquad
c_1(F)=n,
\qquad c_2(F)=c_2(E),
\qquad c_3(F)=c_3(E),
\tag{23}
\]

where \(n=c_1(N)\). The third-Chern equality is the rank-two twisting formula, valid for the resolution-defined Chern classes. It is also obtained from coherent duality with its Ext term. The numerical equality from [Foliation Chern defect](foliation-chern-defect.md) is

\[
\int_Xc_3(E)=\lambda.
\tag{24}
\]

The coherent dual in (23) must not be confused with the derived dual of a vector-bundle resolution: the latter has the opposite third Chern character and includes a finite-length Ext correction. Dropping that correction would give the wrong sign in (22).

Since \(c_1(T_X)=0\), (18) becomes

\[
[S]=\bigl(\xi^3+\xi p^*c_2(X)+p^*c_3(X)\bigr)\cap[P].
\]

Using (22)–(24) gives the exact numerical identity

\[
\boxed{
\xi[S]
=e(X)+n\,c_2(X)+n^3-2n\,c_2(E)+\lambda.
}
\tag{25}
\]

This is the extension of the locally free incidence formula. Its sole additional Chern term is \(+\lambda\).

## The Chern-null consequence

Under (1), the established Chern-defect argument gives

\[
n^3=0,\qquad n\,c_2(X)=0,
\qquad n\,c_2(E)=0,
\qquad e(X)=-2\chi(\mathcal O_C)-\lambda.
\tag{26}
\]

Substitution of (26) into (20) and (25) proves (2) and (4). Kernel isotropy positivity gives only the corrected inequality

\[
-2\chi(\mathcal O_C)+\sum_B\mu_B\deg\Delta_B
=\sum_B\mu_B\deg K_B^*
 +\sum_{x\in\Xi}\epsilon_x
\ge\#\Xi.
\tag{27}
\]

Using the preceding Kupka positivity removes those components from the defect penalty and gives the sharper corollary

\[
\boxed{
e(X)+\lambda+\sum_{B\subset R}\mu_B\deg\Delta_B
\ge\#\Xi.
}
\tag{27a}
\]

In particular, if every component is generically Kupka, then \(e(X)+\lambda\ge\#\Xi\) and \(\chi(\mathcal O_C)\le0\). Without this additional condition, (27a) retains the trace-zero determinant penalty.

The numerical hypotheses have been used only in (26), after constructing the incidence curve and determining its tautological degree. Effectivity of \([S]\) alone gives no sign for \(\xi[S]\), because \(\xi\) has not been proved nef on its horizontal components.

If \(\lambda=0\), the tangent sheaf is locally free, both corrections vanish, and the accepted Euler sign is recovered. In the reflexive case, the desired \(e(X)\ge0\) is equivalent to the remaining global comparison

\[
\lambda+\sum_B\mu_B\deg\Delta_B\le
\sum_B\mu_B\deg K_B^*
 +\sum_{x\in\Xi}\epsilon_x.
\tag{28}
\]

Canonicity supplies the dimension and generator bounds needed for the effective incidence cycle. Neither those bounds nor (1) have yet proved (28). An exceptional fiber of \(\mathbf P(F)\) need not be a component of \(S\): only the projectivized cokernel \(M\) contributes to the anchor zero scheme. The exact formula isolates both the punctual Chern correction and the horizontal determinant defect; it leaves the pure-curve and Euler signs open.

## A canonical local obstruction to determinant descent

On a smooth threefold germ with coordinates \((x,y,t)\), consider

\[
f=x^2+t y^2,
\qquad
\omega=df=2x\,dx+2ty\,dy+y^2\,dt.
\tag{29}
\]

Its coefficients have no common divisorial factor, and the form is integrable. The singular ideal and its pure curve are

\[
I_Z=(x,ty,y^2),
\qquad I_C=(x,y).
\]

The quotient \(I_C/I_Z\) is generated by the class of \(y\), annihilated by \((x,y,t)\). Thus \(C\) is a smooth reduced curve and the embedded point has length \(\lambda_0=1\).

Canonicity follows by a direct blowup. Blow up \(C\). In the chart \(y=u,\ x=uv\), put \(w=v^2+t\). Then

\[
f=u^2w,
\qquad
\pi^*\omega=u(2w\,du+u\,dw).
\tag{30}
\]

The saturated form is regular away from \(u=w=0\) and has the logarithmic simple form \(uw(2\,du/u+dw/w)\) there. Its positive residues \(2,1\) meet the nonresonance condition in [Spicer–Svaldi, Definition 1.8](https://ems.press/content/serial-article-files/32763#page=8); simple singularities are canonical, as recalled in the same paper, p. 2. In the other chart \(x=u,\ y=uv\), the same expression holds with \(w=1+tv^2\). Wherever \(w=0\), one has \(v\ne0\), so \(dw\ne0\) and the same simple normal form applies; wherever \(w\ne0\), the foliation is regular along the exceptional divisor. The codimension-two blowup has ambient discrepancy one, and (30) has common factor of order one. Hence

\[
K_{\mathcal F'}=\pi^*K_{\mathcal F}.
\]

Since the transformed foliation is canonical, this equality proves that (29) is canonical as well.

Write the tangent syzygies as vector fields in the frame \((\partial_x,\partial_y,\partial_t)\):

\[
\begin{aligned}
s_1&=(ty,-x,0),\\
s_2&=(y^2,0,-2x),\\
s_3&=(0,y,-2t).
\end{aligned}
\qquad
y s_1-t s_2+x s_3=0.
\tag{31}
\]

These generate \(E=\ker\omega\). Indeed, from \(2xa+2tyb+y^2c=0\), reduction modulo \(x\) gives \(b=yd+xb'\) and \(c=-2td+xc'\), whence \((a,b,c)=-b's_1-(c'/2)s_2+ds_3\). The displayed relation generates the relation module: any relation first gives its \(s_1\)-coefficient divisible by \(y\), then forces the other two coefficients. Thus (31) is a minimal presentation at the origin, and \(E\) is nonfree there.

On \(C\), whose parameter is \(t\), the restricted relation is \(-t s_2=0\). After removing torsion,

\[
E_C=\mathcal O_C\bar s_1\oplus\mathcal O_C\bar s_3,
\qquad
K_C=\mathcal O_C\bar s_1,
\qquad
\varphi(\bar s_3)=-2t\,\partial_t.
\tag{32}
\]

The cross product of \(s_1,s_3\) is

\[
s_1\times s_3=(2xt,2t^2y,ty^2)
=t(2x,2ty,y^2).
\]

Thus the determinant map sends \(\bar s_1\wedge\bar s_3\) to \(t\), up to a unit, and

\[
\Delta_C=[0],
\qquad
L_C=K_C^*(-[0]).
\tag{33}
\]

The transverse derivative of \(s_1=ty\,\partial_x-x\,\partial_y\) in the normal frame \((\partial_x,\partial_y)\) is

\[
\theta(\bar s_1)=
\begin{pmatrix}0&t\\-1&0\end{pmatrix},
\qquad
\operatorname{tr}\theta=0,
\qquad
\det\theta=t.
\tag{34}
\]

If \(k^*\) is dual to \(\bar s_1\), the holomorphic isotropy determinant is \(t(k^*)^2\). A local frame of \(L_C\) is \(t k^*\), so the same determinant has coefficient \(1/t\) in that frame squared. It does not extend as a holomorphic section of \(L_C^2\): its zero has order one, whereas \(2\Delta_C\) has multiplicity two.

There is no vertical incidence component at this origin. Formula (7) gives \(M\simeq\omega_C\simeq\mathcal O_C\) locally, hence \(\mu(M_0)=1\). The example therefore isolates an actual horizontal descent obstruction, even for a canonical germ with smooth reduced pure singular curve. It is a local example; no compact realization satisfying (1) is asserted, and it does not decide the global Euler sign.
