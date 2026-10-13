# Global vanishing of the transverse twist

Date: 2026-10-14. Status: new derived global regularity bridge. Compactness removes the transverse twist of a smooth corank-one semipositive form when the canonical bundle is trivial. A weighted capacity estimate extends the argument across a singular set under explicit bounds. The accepted Hölder Green current has not been shown to satisfy those bounds.

The local Betti model in [quotient-null-continuation.md](quotient-null-continuation.md) does not survive arbitrary global continuation. A nowhere-vanishing holomorphic volume form converts the transverse determinant into a global leaf metric. Two curvature identities then produce a scalar maximum principle. This needs neither a Ricci-flat splitting nor an a priori parabolicity assumption on the leaves.

## The scalar twist

Let \(X\) be a complex manifold of dimension \(n=p+1\), with a nowhere-vanishing holomorphic \(n\)-form \(\Omega\). On \(U\subset X\), suppose \(P\) is a smooth closed semipositive real \((1,1)\)-form of constant rank \(p\). Its kernel is a smooth foliation \(\mathcal L\) by complex curves. Locally \(P=i\partial\bar\partial u\), so this is a locally Monge–Ampère foliation.

Choose holomorphic coordinates \((z,w_1,\ldots,w_p)\) adapted to one leaf, which is \(w=0\), and write
\[
\Omega=f\,dz\wedge dw_1\wedge\cdots\wedge dw_p,
\qquad
H=(u_{w_a\bar w_b})_{a,b=1}^p>0
\quad\text{on }w=0.
\tag{1}
\]
Set
\[
S=\partial_z\partial_{\bar z}\log\det H.
\tag{2}
\]
The two external differential identities used below are
\[
S=\|\mathfrak t\|_H^2\ge0,
\qquad
\partial_z\partial_{\bar z}\log S\ge\frac2pS
\quad\text{where }S>0,
\tag{3}
\]
where \(\mathfrak t\) is the Bedford–Burns twist. Its vanishing is equivalent to holomorphicity of the kernel distribution. These are [Kalka–Patrizio, *Locally Monge–Ampère parabolic foliations*, Propositions 4.4–4.5 and equation (26) in the arXiv version](https://arxiv.org/pdf/1311.1226#page=13), or Propositions 3.4–3.5 in the [published version](https://flore.unifi.it/retrieve/e398c379-9c37-179a-e053-3705fe0a4cff/advgeom-2015-0029.pdf). The identities are local computations and do not require parabolic leaves.

Contraction with \(\Omega\), followed by the determinant norm of the transverse metric \(P\), defines an intrinsic Hermitian metric on the complex line \(\mathcal L\). Its leafwise area form is
\[
\gamma=i h\,dz\wedge d\bar z,\qquad
h=\frac{|f|^2}{\det H}>0.
\tag{4}
\]
Although adapted coordinates are chosen separately for each leaf, this intrinsic metric varies smoothly on \(U\). The same is true of the nonnegative scalar
\[
k=\frac{S}{h}.
\tag{5}
\]
Indeed, \(iS\,dz\wedge d\bar z\) is the intrinsic leafwise twist form, and (5) is the ratio of two leafwise forms.

Holomorphicity and nonvanishing of \(f\) give
\[
\partial_z\partial_{\bar z}\log h=-S.
\tag{6}
\]
Consequently, on \(\{k>0\}\),
\[
\boxed{\quad
\partial_z\partial_{\bar z}\log k
\ge\left(1+\frac2p\right)S
=\left(1+\frac2p\right)kh.
\quad}
\tag{7}
\]
Its additional positive term, compared with the inequality for \(S\), comes from the holomorphic volume form.

## Compact smooth continuation

**Theorem.** Let \(X\) be compact with \(K_X\simeq\mathcal O_X\). The kernel of every smooth closed semipositive \((1,1)\)-form of constant rank \(\dim X-1\) is a regular holomorphic foliation.

**Proof.** The scalar \(k\ge0\) is smooth on compact \(X\). If its maximum were positive, its restriction to the complex leaf through a maximum point would satisfy
\[
\partial_z\partial_{\bar z}\log k\le0,
\]
contradicting (7). Thus \(k=0\), hence the twist vanishes and the kernel is holomorphic. \(\square\)

The theorem does not require \(X\) to be Kähler. Kählerness, finite fundamental group, and the actual automorphism action enter the residual exclusion below. It requires less than the smooth Ricci-flat splitting criterion from [quotient-null-harmonic.md](quotient-null-harmonic.md).

**Residual consequence.** The accepted orbit current \(P\) cannot become a globally smooth constant-rank-two form while preserving its order and cohomology properties.

Those properties are
\[
a_gP\le g^*P\le b_gP\quad(a_g,b_g>0),\qquad
[P^2]=\kappa c_2(X),\quad\kappa>0,
\qquad W^G=0,\quad W=\ker(c_2(X)\cdot-).
\tag{8}
\]
The order comparison makes \(\ker P\) \(G\)-invariant. The theorem makes it a regular holomorphic line foliation \(\mathcal F\), and \(P^2\) is directed by it. A smooth Bott connection has curvature zero along the leaves, hence
\[
c_1(K_{\mathcal F})\cdot[P^2]=0.
\tag{9}
\]
This canonical class lies in \(W\) and is fixed by \(G\), so it vanishes numerically. On the finite simply connected étale cover, \(K_{\mathcal F}\) is trivial. The inclusion \(T_{\mathcal F}\hookrightarrow T_X\) supplies a nonzero holomorphic vector field, parallel for a Ricci-flat metric by Bochner, contradicting \(H^1=0\). This is the regular, elementary branch of [quotient-null-foliation-obstruction.md](quotient-null-foliation-obstruction.md#consequence-of-a-zero-pairing); no singular-foliation residue theorem is used.

Thus global smoothness and constant rank already close the residual branch. The local Betti example does not refute this bridge: its scalar \(k\) escapes to infinity toward the boundary of a noncompact domain.

## An integral inequality

The maximum principle identifies a boundary term when \(P\) is regular only on an open set. Put
\[
R_P=\frac{P^p}{p!},\qquad
dV_\Omega
=|f|^2(i\,dz\wedge d\bar z)
\bigwedge_{a=1}^p(i\,dw_a\wedge d\bar w_a).
\tag{10}
\]
The volume normalization is coordinate-independent, and \(\gamma\wedge R_P=dV_\Omega\). Write \(D=i\partial\bar\partial\). Expanding (7) gives
\[
Dk\wedge R_P
\ge c_p k^2dV_\Omega
+\frac{i\partial k\wedge\bar\partial k}{k}\wedge R_P,
\qquad c_p=1+\frac2p.
\tag{11}
\]
Only derivatives along the kernel survive after wedging with \(R_P\). At \(k=0\), nonnegativity of \(k\) gives nonnegativity of its leafwise Hessian. Therefore, for every \(\delta>0\),
\[
Dk\wedge R_P
\ge c_p k^2dV_\Omega
+\frac{i\partial k\wedge\bar\partial k}{k+\delta}\wedge R_P
\tag{12}
\]
holds everywhere on \(U\).

**Proposition.** For every real \(\chi\in C_c^\infty(U)\),
\[
\boxed{\quad
c_p\int_U\chi^2 k^2dV_\Omega
\le\int_U k\,i\partial\chi\wedge\bar\partial\chi\wedge R_P.
\quad}
\tag{13}
\]

**Proof.** Multiply (12) by \(\chi^2\) and integrate. Closedness gives
\[
\int\chi^2Dk\wedge R_P
=-2\operatorname{Re}\int
\chi i\partial\chi\wedge\bar\partial k\wedge R_P.
\]
Cauchy–Schwarz for the positive rank-one tensor \(R_P\), followed by \(2ab\le a^2+b^2\), bounds this above by
\[
\int\frac{\chi^2 i\partial k\wedge\bar\partial k}{k+\delta}\wedge R_P
+\int(k+\delta)i\partial\chi\wedge\bar\partial\chi\wedge R_P.
\]
Cancel the first term and let \(\delta\downarrow0\). \(\square\)

For threefolds, \(p=2\) and \(c_p=2\). Equation (13) converts continuation into a weighted leafwise capacity problem.

## Removal by weighted capacity

**Theorem.** Suppose \(U=X\setminus A\) and the assumptions preceding (1) hold there. If cutoffs \(0\le\chi_j\le1\), compactly supported in \(U\), converge pointwise to one and satisfy
\[
\int_U k\,i\partial\chi_j\wedge\bar\partial\chi_j\wedge R_P
\longrightarrow0,
\tag{14}
\]
then \(\ker P\) is holomorphic on \(U\).

**Proof.** Equation (13) and Fatou's lemma give \(\int_Uk^2dV_\Omega=0\). The smooth nonnegative function \(k\) vanishes identically. \(\square\)

A useful sufficient condition does not ask for a pointwise bound on \(P\).

**Corollary.** Assume \(X\) is compact Kähler, \(A\) is a proper closed analytic subset, \(R_P\) extends to a global positive closed curve current \(R\), and \(k\) is bounded on \(U\). Then (14) holds and the kernel is holomorphic on \(U\).

**Proof.** Choose a global quasi-psh function \(\varphi\le-1\), smooth off \(A\), with logarithmic poles precisely on \(A\), and \(D\varphi\ge-C\omega\). Local generators of the analytic ideal with smooth metric and partition-of-unity data supply such a function. For \(L>2\), use a smooth convex truncation \(\varphi_L\) of \(\max(\varphi,-L)\), equal to \(-L\) where \(\varphi\le-L-1\), equal to \(\varphi\) where \(\varphi\ge-L+1\), and satisfying
\[
-L\le\varphi_L\le0,\qquad D\varphi_L\ge-C'\omega.
\]
Then \(\chi_L=1+\varphi_L/L\) lies in \([0,1]\), is zero near \(A\), and tends to one on \(U\).

Let \(M=\int_X\omega\wedge R\). The positive measure
\[
\nu_L=(D\varphi_L+C'\omega)\wedge R
\]
has total mass \(C'M\). Integration by parts gives
\[
\begin{aligned}
\int_X i\partial\varphi_L\wedge\bar\partial\varphi_L\wedge R
&=-\int_X\varphi_LD\varphi_L\wedge R\\
&=-\int_X\varphi_L\nu_L+C'\int_X\varphi_L\omega\wedge R\\
&\le LC'M.
\end{aligned}
\tag{15}
\]
Every differential is supported off \(A\); the truncation is constant near \(A\). It is thus globally smooth, and the products and integration by parts are valid for the closed current \(R\). Dividing by \(L^2\) yields
\[
\int_U i\partial\chi_L\wedge\bar\partial\chi_L\wedge R_P
=O(L^{-1}).
\tag{16}
\]
Multiplication by the bound for \(k\) proves (14). \(\square\)

There is a sharper growth criterion, also obtained without any bound on the coefficients of \(P\).

**Proposition.** In the setting of the corollary, put \(\rho=-\varphi\ge1\). Boundedness of \(k\) can be replaced by
\[
k\le C_0f(\rho),\qquad f:[1,\infty)\longrightarrow(0,\infty),
\qquad \int_1^\infty\frac{ds}{f(s)}=\infty,
\tag{17}
\]
where \(f\) is smooth and positive. In particular, \(f(s)=1+s\) and \(f(s)=(1+s)\log(e+s)\) are allowed.

**Proof.** For any nonnegative smooth function \(w\) of compact support in \((1,\infty)\), choose a convex function \(\Psi\) with
\[
\Psi''(t)=w(-t),\qquad
\Psi'(t)=\int_{-\infty}^{t}w(-s)\,ds.
\]
The function \(\Psi(\varphi)\) is constant near \(A\), so its extension is smooth there. Closedness of \(R\) and \(D\varphi\ge-C\omega\) give
\[
\begin{aligned}
\int_Uw(\rho)i\partial\rho\wedge\bar\partial\rho\wedge R_P
&=-\int_X\Psi'(\varphi)D\varphi\wedge R\\
&\le CM\int_1^\infty w(s)\,ds.
\end{aligned}
\tag{18}
\]
Fix \(a<b\), and let
\[
I_{a,b}=\int_a^b\frac{ds}{f(s)}.
\]
Choose a scalar cutoff equal to one on \(\rho\le a\), zero on \(\rho\ge b\), and with derivative \(-1/(I_{a,b}f(\rho))\) on the transition interval. Smooth endpoint approximations preserve the estimates up to a fixed constant. Apply (18) with \(w=f|\chi'|^2\). Then
\[
\int_U k\,i\partial\chi\wedge\bar\partial\chi\wedge R_P
\le \frac{C C_0M}{I_{a,b}}.
\tag{19}
\]
By (17), choose \(a_j\to\infty\) and then \(b_j>a_j\) with \(I_{a_j,b_j}\to\infty\). These cutoffs tend to one and satisfy (14). \(\square\)

Thus even certain unbounded twist densities are removable. When \(\varphi\) has logarithmic analytic poles, (17) includes logarithmic growth in the inverse distance to \(A\), and an additional logarithmic factor.

These criteria allow an analytic set of any codimension and conclude holomorphicity on its complement. They do not by themselves extend across a divisor or control singular residues.

For a direct regular residual contradiction, a sufficient additional hypothesis is that \(P\) extends as a continuous constant-rank-two form on all of \(X\), that \(A\) has complex codimension at least two, and that its square is the stated closed current. Then its kernel extends continuously. In a projective tangent chart selected by continuity, the direction coefficients are locally bounded holomorphic functions on \(U\); Hartogs extends them across \(A\). The extension agrees with the continuous kernel and is regular. Under (8), the elementary foliation contradiction applies.

## The remaining estimate

The accepted \(P\) has Hölder potentials and is a positive closed current. This is not coefficient continuity, and it does not give a smooth rank-two locus with analytic complement. Nor does it define the classical scalar \(k\). These are conditional global bridges, not an exclusion of the actual residual branch.

The new target is more specific than co-closedness or a Ricci-flat splitting. It suffices to construct the regular null form on a large open set and control the weighted boundary energy (14); bounded \(k\) and a global closed extension of its square are one sufficient condition. The quantitative trace method in [quotient-null-transverse-energy.md](quotient-null-transverse-energy.md) addresses the different route through weakly holomorphic projections. Neither route presently follows from the known Hölder exponent alone.
