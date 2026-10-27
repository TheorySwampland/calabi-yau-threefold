# Quintic weight linear integration kernel

Date: 2026-10-27. Status: a new consequence of the accepted weighted Francia ring theorem, pending separate mathematical review. The primary zero locus in weight minus five is exactly the linear subspace of tangents with zero quintic constants. A finite linear kernel on actual sextic equation values computes that subspace, with a unique completion on septic and octic equations. Every nonzero kernel vector gives an explicit flat polynomial family and the established Fano volume bound. Nonzero kernel existence is not proved.

## Result

Use the actual nonfibred minimum-selector source and its full section ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad
V=H^3\ge730,\qquad r=\dim R_1,\qquad c=c_2(X)H,
\qquad r=\frac{2V+c}{12}.
\tag{1}
$$

Let \(R=P/I\) be a minimal homogeneous polynomial presentation. Put

$$
C_3=\frac{R_3}{R_1R_2},\qquad \mu_3=\dim C_3,\qquad
W=\frac{R_4}{R_1R_3+R_2R_2},\qquad w=\dim W.
\tag{2}
$$

The accepted [weighted top-strand theorem](weighted-francia-top-resolution-strand.md#result) supplies generation in weights at most four, equation weights at most eight, first-syzygy weights at most twelve, and

$$
T_R^2(-m)=0\quad(m\ge12).
\tag{3}
$$

Here \(T_R^i=\operatorname{Ext}_R^i(\mathbb L_{R/\mathbf C},R)\) is absolute cotangent cohomology. Write

$$
E_d=(I/P_+I)_d,\qquad
S_j=\operatorname{Tor}_2^P(R,\mathbf C)_j.
\tag{4}
$$

The new next-to-top first-syzygy count and full obstruction detector are

$$
\boxed{\dim S_{11}=\mu_3w^2,\qquad
\sigma_{10}:T_R^2(-10)\hookrightarrow S_{10}^*.}
\tag{5}
$$

The second map takes constant values on actual first syzygies of weight ten. It is injective for the full ring, including the possible linear and quadratic values on higher syzygies.

Since all polynomial generators have weights at most four, there is no ambient derivation of weight minus five. Thus quintic constants define

$$
\operatorname{ct}_5:T_R^1(-5)\longrightarrow E_5^*.
\tag{6}
$$

For the primary quadratic obstruction \(\kappa_2:T_R^1(-5)\to T_R^2(-10)\), one has

$$
\boxed{\kappa_2^{-1}(0)=\ker\operatorname{ct}_5.}
\tag{7}
$$

This equality concerns the set of primary zeros; it does not identify the possibly nonreduced scheme defined by the quadratic obstruction equations with a reduced linear scheme.

Here is an explicit finite linear description of that subspace. Choose minimal equation lifts and first-syzygy lifts, and set

$$
\begin{aligned}
A_6&=\operatorname{Hom}_{\mathbf C}(E_6,R_1),\\
H_{\mathrm{tail}}
&=\operatorname{Hom}_{\mathbf C}(E_7,R_2)
\oplus\operatorname{Hom}_{\mathbf C}(E_8,R_3),\\
B_5&=\bigoplus_{j=7}^{12}
\operatorname{Hom}_{\mathbf C}(S_j,R_{j-5}).
\end{aligned}
\tag{8}
$$

Evaluate the actual first-syzygy differential on relation values supported in weight six or in weights seven and eight. This gives linear maps

$$
L_6:A_6\longrightarrow B_5,\qquad
L_{\mathrm{tail}}:H_{\mathrm{tail}}\longrightarrow B_5.
\tag{9}
$$

Then \(L_{\mathrm{tail}}\) is injective, and the computable kernel

$$
\boxed{
K_5=\ker\left[
A_6\longrightarrow B_5/\operatorname{im}L_{\mathrm{tail}},
\quad u\longmapsto[L_6u]\right]
\simeq\ker\operatorname{ct}_5
}
\tag{10}
$$

has a unique full completion: for each \(u\in K_5\), there is a unique \(h\in H_{\mathrm{tail}}\) with

$$
L_{\mathrm{tail}}h=-L_6u.
\tag{11}
$$

Basis choices give coordinates for these maps; the resulting completed conormal map is intrinsic. Arbitrary sextic linear values need not belong to \(K_5\).

Every vector in \(K_5\) integrates. More explicitly, for the corresponding actual conormal map \(\varphi\), choose homogeneous polynomial lifts \(p_i\) of \(\varphi(F_i)\), with \(p_i=0\) when \(\deg F_i\le5\). The family

$$
\boxed{
\mathcal B=
P[t]/(F_i-tp_i)_i,\qquad \deg t=5,
}
\tag{12}
$$

is flat over \(\mathbf C[t]\) and has special fibre \(R\). The nonzero \(p_i\) have weights one, two and three on equations of weights six, seven and eight. Every nonzero \(u\in K_5\) gives, by the accepted intrinsic extension theorem, a normal canonical Gorenstein Fano fourfold with normal polarization \(5H\), and hence

$$
\boxed{0\ne u\in K_5\quad\Longrightarrow\quad125V\le V_4,}
\tag{13}
$$

where \(V_4\) is the absolute canonical Gorenstein Fano fourfold volume bound. No ambient host is assumed. The remaining source-production problem is whether \(K_5\) is nonzero on an appropriate remaining source.

## The actual Artin input

Choose general actual regular parameters

$$
Q=R/(s_1,s_2,\theta_1,\theta_2),\qquad
\deg(s_1,s_2,\theta_1,\theta_2)=(1,1,2,2).
\tag{14}
$$

The quotient is Gorenstein, with socle \(Q_6=\mathbf C\sigma\), and vanishes above weight six. The accepted [moving-curve multiplication theorem](weighted-francia-top-resolution-strand.md#moving-curve-multiplication-kills-a-different-linear-annihilator) gives

$$
Q_5=Q_1Q_4,\qquad
(\operatorname{ann}_Q Q_2)_1=0,\qquad
Q_5=Q_2Q_3.
\tag{15}
$$

Its perfect socle pairings also give \(Q_6=\ell Q_5\) for every nonzero \(\ell\in Q_1\). The actual Hilbert vector has

$$
\dim Q_1=r-2\ge2,\qquad
\dim Q_3=2V-2r+4\ge2.
\tag{16}
$$

The numerical input is the accepted bound \(r\le(V+10)/3\). Primitive cubic and quartic spaces are unchanged by these parameters. Killing \(Q_1\) and \(Q_2\) therefore gives the natural algebra quotient

$$
Q/(Q_1,Q_2)\simeq A:=\mathbf C\oplus C_3\oplus W,
\qquad (C_3\oplus W)^2=0.
\tag{17}
$$

Indeed \(Q_5=Q_1Q_4\) and \(Q_6=Q_1Q_5\), so all weights above four disappear in this quotient.

We also use the accepted [radical localization](canonical-quartic-cohomology-bound.md#restricting-the-radical-to-the-moving-curve). For fixed general \(s_1,s_2\), the corresponding canonical curve on the resolved surface is the full divisor \(D=C+Z\), with \(C\) integral. Let

$$
W_C=\operatorname{im}\left[
H^0(D,2K|_D)\longrightarrow H^0(C,2K|_C)\right].
\tag{18}
$$

If a fixed quadratic section reduces to an element of \((\operatorname{ann}_Q Q_2)_2\), its restriction to \(C\) belongs to \(\langle\theta_1|_C,\theta_2|_C\rangle\). Varying general quadratic pencils forces that fixed restriction to vanish. Varying the two general linear parameters then forces the original section to vanish: these moving curves cover a dense open subset of the actual source. This localization uses the full nonreduced \(D\) and \(Z\).

## The first-syzygy strand of weight eleven

Let \(U_j\) denote the polynomial variable space in weight \(j\). Compute the weight-eleven part of the variable Koszul complex of \(Q\). Every term in homological degree two is a cycle, since the largest weight in homological degree one is ten. The possible coefficient and exterior factors are

$$
\begin{array}{c|c}
\text{coefficient}&\text{exterior factor}\\ \hline
Q_6&U_1\wedge U_4,\quad U_2\wedge U_3\\
Q_5&U_2\wedge U_4,\quad\bigwedge^2U_3\\
Q_4&U_3\wedge U_4\\
Q_3&\bigwedge^2U_4 .
\end{array}
\tag{19}
$$

The \(Q_6(U_1\wedge U_4)\) terms are boundaries. For a linear variable \(x\) with nonzero image, choose another linear image \(y\) independent of it and \(b\in Q_5\) with \(yb=\sigma\), \(xb=0\). The boundary of \(b[y]\wedge[x]\wedge[w]\) is \(\sigma[x]\wedge[w]\); its remaining product with \(w\) is zero by degree. If \(x\) has zero image in \(Q\), choose any nonzero \(y\) and \(yb=\sigma\). The \(Q_6(U_2\wedge U_3)\) terms are boundaries by the same construction with one linear variable and \(Q_6=\ell Q_5\).

Use \(Q_5=Q_1Q_4\) to remove the \(Q_5\) terms by adjoining a linear exterior variable. The additional terms are either zero by degree or among the \(Q_6\) terms just removed. In the \(Q_4\) terms, coefficients in \(Q_1Q_3\) are boundaries obtained by adjoining a linear variable; coefficients in \(Q_2Q_2\) are removed by adjoining a quadratic variable. Their extra terms again belong to the preceding cases. In the \(Q_3\) terms, coefficients in \(Q_1Q_2\) are removed by adjoining a linear variable.

The remaining representatives form

$$
(C_3\otimes\bigwedge^2W)\oplus(W\otimes C_3\otimes W).
\tag{20}
$$

The boundary of a constant coefficient on \(z\wedge w_i\wedge w_j\) is

$$
z\otimes(w_i\wedge w_j)
-w_i\otimes z\otimes w_j
+w_j\otimes z\otimes w_i.
\tag{21}
$$

Its first component is the identity on \(C_3\otimes\bigwedge^2W\). There are no further relations: the natural chain map induced by (17) has exactly these remaining terms and these boundaries in weight eleven. All preceding reductions lift to actual boundaries of \(Q\), and (21) lifts identically. Thus

$$
\operatorname{Tor}_2^P(Q,\mathbf C)_{11}
\simeq W\otimes C_3\otimes W.
\tag{22}
$$

Tensor a minimal free resolution of \(R\) with the Koszul complex of its four regular parameters. This is a minimal free \(P\)-resolution of \(Q\). The extra summands in homological degree two involve \(\operatorname{Tor}_1^P(R,\mathbf C)\) shifted by at most two, or the exterior square of the parameter space. Their weights are at most ten and four, respectively. Therefore (22) is also the actual \(S_{11}\), proving the first part of (5).

For later use, choose lifts \(z\) of a basis of \(C_3\) and \(w_i\) of a basis of \(W\). In the defining ideal of \(Q\), the polynomials

$$
F_{ik}=w_iw_k,\qquad G_{zk}=zw_k
\tag{23}
$$

are exact equations of weights eight and seven. They represent the accepted bases of those equation spaces. Brackets \([F]\) below mean a chosen homogeneous expression of the indicated equation in the free equation module. The exact syzygies

$$
T_{z,i;k}=z[F_{ik}]-w_i[G_{zk}]
\tag{24}
$$

represent the \(\mu_3w^2\) basis in (22), modulo lower-weight syzygies. This can also be checked after (17), where they are the corresponding monomial syzygies of the square-zero algebra. The accepted top strand similarly says that

$$
S_{i,j;k}=w_i[F_{jk}]-w_j[F_{ik}]
\tag{25}
$$

span the first-syzygy space of weight twelve modulo lower-weight syzygies.

## Reduction of an actual obstruction map

Let \(\mathcal E_R\to I\) be the free equation presentation, \(\mathcal Z_R\) its syzygy module, and \(N_R=\mathcal Z_R/\mathcal Z_{\mathrm{Kos}}\). The [absolute cotangent presentation](section-ring-negative-cotangent-degree-bound.md#passage-to-the-full-cotangent-cohomology) and the equation bound eight give

$$
T_R^2(-10)=\operatorname{Hom}_R(N_R,R)_{-10}.
\tag{26}
$$

There is no relation-module coboundary of that degree. A map in (26) is zero below syzygy weight ten; its constants in weight ten descend to \(S_{10}\). This defines \(\sigma_{10}\).

Suppose \(h\in\ker\sigma_{10}\). It is zero on every syzygy of weight at most ten. Add the four regular parameter equations to the presentation over the same \(P\). For one parameter \(u\), the homology sequence of the equation Koszul complex tensored with \(K(u)\), and injectivity of \(u\) on the current quotient, give

$$
H_1(K(\text{equations},u))
=H_1(K(\text{equations}))/uH_1(K(\text{equations})).
\tag{27}
$$

Iterating gives \(N_Q=N_R\otimes_RQ\). This is the same regular-sequence argument recorded in the [earlier constant detector](cubic-cone-tangent-parameter-residue.md#a-constant-detector-for-the-weight-eight-obstruction). Thus \(h\) reduces to a genuine \(h_Q:N_Q\to Q\) which is zero through weight ten. Changes eliminating redundant low-degree presentation data introduce no value in degree minus ten. This reduction does not assert an injection from the full obstruction group to one Artin obstruction group.

## Eliminate the linear obstruction value

Fix \(u\in Q_2\), a primitive cubic \(z\), and indices \(i,k\). By the perfect pairing on \(Q_3\) and (16), choose nonzero \(b\in Q_3\) with \(zb=0\), and choose \(a\in Q_3\) with \(ab=\sigma\). Write \(uw_k=\lambda\sigma\). Choose polynomial lifts and form the exact equations

$$
R_{u,k}=uw_k-\lambda ab,\qquad
H_{b,i}=bw_i,\qquad L_{z,b}=zb.
\tag{28}
$$

Their weights are six, seven and six. The following are exact syzygies in the free equation module:

$$
\begin{aligned}
U_{u;i,k}
&=u[F_{ik}]-w_i[R_{u,k}]-\lambda a[H_{b,i}],
&&\deg U_{u;i,k}=10,\\
V_{u;z,k}
&=u[G_{zk}]-z[R_{u,k}]-\lambda a[L_{z,b}],
&&\deg V_{u;z,k}=9,\\
A_{z;i;b}
&=z[H_{b,i}]-w_i[L_{z,b}],
&&\deg A_{z;i;b}=10.
\end{aligned}
\tag{29}
$$

All three statements follow by expanding their polynomial images. The same expansion gives the identity

$$
uT_{z,i;k}
=zU_{u;i,k}-w_iV_{u;z,k}+\lambda aA_{z;i;b}.
\tag{30}
$$

Applying \(h_Q\) kills the right side. Hence \(u\,h_Q(T_{z,i;k})=0\) for every \(u\in Q_2\). This value has weight one, so (15) makes it zero. The spanning statement (24) then makes every weight-eleven syzygy value zero in \(Q\).

In particular, each fixed original weight-eleven value of \(h\), an element of \(R_1\), belongs to \(\langle s_1,s_2\rangle\). This holds for every general pair of linear parameters. Their spans have zero intersection, so all original values of weight eleven vanish. Thus \(h\) is now zero through weight eleven in the full ring.

## Eliminate the quadratic obstruction value

Fix \(u\in Q_2\), choose \(a,b\in Q_3\) with \(ab=\sigma\), and write \(uw_k=\lambda\sigma\). Use the first syzygy in (29), without imposing any extra orthogonality on \(b\). Direct expansion gives

$$
uS_{i,j;k}
=w_iU_{u;j,k}-w_jU_{u;i,k}
+\lambda a\bigl(w_i[bw_j]-w_j[bw_i]\bigr).
\tag{31}
$$

The parenthesized expression is a syzygy of weight eleven. Its value and those of the \(U\)'s are zero. Consequently \(Q_2h_Q(S_{i,j;k})=0\).

For \(x\in Q_1\), use \(Q_5=Q_2Q_3\) to write \(xw_k=\sum_\alpha u_\alpha z_\alpha\), with \(u_\alpha\in Q_2\) and \(z_\alpha\in Q_3\). Put

$$
\begin{aligned}
R_{x,k}&=xw_k-\sum_\alpha u_\alpha z_\alpha,\\
B_{x;i,k}
&=x[F_{ik}]-w_i[R_{x,k}]
-\sum_\alpha u_\alpha[z_\alpha w_i].
\end{aligned}
\tag{32}
$$

These have weights five and nine; the latter is an exact syzygy. One has

$$
xS_{i,j;k}
=w_iB_{x;j,k}-w_jB_{x;i,k}
+\sum_\alpha u_\alpha
\bigl(w_i[z_\alpha w_j]-w_j[z_\alpha w_i]\bigr).
\tag{33}
$$

Again all syzygies on the right have weight at most eleven. Thus

$$
h_Q(S_{i,j;k})\in
(\operatorname{ann}_Q(Q_1,Q_2))_2.
\tag{34}
$$

By (25), the same holds for the reduction of every fixed original weight-twelve value of \(h\). Hold \(s_1,s_2\) fixed and vary the general quadratic pencils. Radical localization after (18) makes its restriction to \(C\) belong to every general two-dimensional pencil in \(W_C\), so that restriction is zero. Varying the linear parameters makes the original quadratic value zero. There are no first-syzygy generators above weight twelve. Hence \(h=0\), proving the injectivity in (5).

This argument controls the entire full-ring coefficient kernel in this degree by its linear and quadratic tails. It makes no blanket inference from a vanishing Artin class to a vanishing full-ring class.

## A moving-pencil intersection

The tangent calculation needs a second consequence of the same general-position input. Let \(C\) be integral, \(L\) a line bundle, and \(W_C\subset H^0(C,L)\) a basepoint-free series defining a birational map. Suppose

$$
s=\dim W_C\ge3,\qquad d=\deg L>s-1.
\tag{35}
$$

Then

$$
\boxed{
\bigcap_{\substack{P'\subset W_C\\
P'\text{ a general free pencil}}}
P'W_C=0
\quad\text{inside }H^0(C,L^2).
}
\tag{36}
$$

To prove this, fix a general \(a\in W_C\). Its divisor \(\Delta\) consists of \(d\) distinct smooth points in linear general position. This is exactly the input used in the accepted [hyperplane multiplier argument](canonical-quartic-cohomology-bound.md#a-multiplier-on-a-general-hyperplane-section), with its primary reference to Harris. After trivializing \(L\) on \(\Delta\), let

$$
E=\operatorname{im}(W_C\to\mathbf C^d)
\simeq W_C/\mathbf Ca,\qquad \ell=\dim E=s-1.
\tag{37}
$$

Restriction to any \(\ell\) coordinates is an isomorphism. Since \(d>\ell\), \(E\) contains no coordinate axis: choose \(\ell\) coordinates excluding the specified coordinate. Since \(\ell\ge2\), its coordinate hyperplanes are pairwise distinct.

Let \(v\) lie in the intersection in (36). For every general \(b\in W_C\), the inclusion \(v\in aW_C+bW_C\) implies

$$
\left(\frac{v_i}{b_i}\right)_{i=1}^d\in E.
\tag{38}
$$

Here \(b_i,v_i\) denote the restrictions after the chosen trivializations. For each \(\lambda\in E^\perp\), therefore,

$$
\sum_{i=1}^d\frac{\lambda_i v_i}{b_i}=0
\tag{39}
$$

as a rational identity on \(E\). At a general point of the coordinate hyperplane \(b_i=0\), all other coordinates are nonzero, because the coordinate hyperplanes are distinct. The residue of (39) gives \(\lambda_i v_i=0\). For every \(i\), some \(\lambda\in E^\perp\) has \(\lambda_i\ne0\), since \(E\) contains no \(i\)-th coordinate axis. Hence \(v|_\Delta=0\). Varying \(a\) through general sections makes these divisors cover a dense subset of \(C\), and gives \(v=0\).

For the actual series (18), put \(a_0=KZ\) and \(k=h^1(Z,\mathcal O_Z)\). The established numerical and geometric input is

$$
\begin{aligned}
L&=2K|_C,&
d&=2(V-a_0),&
s&=V+1-k,\\
d-(s-1)&=V-2a_0+k
& &\ge\frac{2V}{5}-12>0.
\end{aligned}
\tag{40}
$$

The series is free and birational and has \(s\ge3\). Thus (36) applies to every fixed general pair of linear parameters. General pencils in \(W_C\) can be lifted to general pencils on \(D\), retaining freeness there.

## An actual tangent is detected through weight six

Let \(\varphi\in T_R^1(-5)\) vanish on every equation of weight at most six. We prove \(\varphi=0\).

First reduce its coefficients modulo (14). The relative cotangent complex of a regular parameter sequence is the direct sum of \(Q(-1)[1]\) twice and \(Q(-2)[1]\) twice. Consequently

$$
\operatorname{Ext}_Q^1(\mathbb L_{Q/R},Q)_{-5}
=Q_{-4}^{\oplus2}\oplus Q_{-3}^{\oplus2}=0,
\qquad
\operatorname{Ext}_Q^2(\mathbb L_{Q/R},Q)=0.
\tag{41}
$$

Cotangent transitivity gives a unique extension of the reduced class to \(T_Q^1(-5)\). In the common polynomial presentation, its conormal representative assigns zero to the parameter equations. There is no ambient derivation of degree minus five, so the representative is unique; all quotient equations of weight at most six still have zero values.

For a septic equation \(G_{zk}=zw_k\), let \(q_{zk}=\varphi_Q(G_{zk})\in Q_2\). Given \(u\in Q_2\), choose \(a,b,\lambda\) as in (28), so \(zb=0\), \(ab=\sigma\), \(uw_k=\lambda\sigma\). The exact polynomial identity

$$
uG_{zk}-zR_{u,k}=\lambda aL_{z,b}
\tag{42}
$$

gives \(u q_{zk}=0\), because both sextic equation values vanish. Thus \(q_{zk}\in(\operatorname{ann}_Q Q_2)_2\).

The \(G_{zk}\) represent the entire septic equation space modulo lower equations. Therefore every fixed actual septic value reduces into this radical for every general parameter choice. Radical localization and varying quadratic pencils kill its restriction to \(C\); varying linear pairs then kills that actual value. All full-ring equation values through weight seven are now zero.

For an octic equation \(F_{ik}=w_iw_k\), write \(v_{ik}=\varphi_Q(F_{ik})\in Q_3\). The exact identity

$$
uF_{ik}-w_iR_{u,k}=\lambda aH_{b,i}
\tag{43}
$$

and the vanished sextic and septic values give \(Q_2v_{ik}=0\). The quintic equation in (32) gives the second exact identity

$$
xF_{ik}-w_iR_{x,k}
=\sum_\alpha u_\alpha(z_\alpha w_i),
\tag{44}
$$

so \(Q_1v_{ik}=0\) as well.

Fix an original octic equation and its actual value \(v_R\in R_3\). The octic basis (23), together with vanishing of all lower equation values, implies that its reduction has these annihilation properties for every general parameter choice. Hold \(s_1,s_2\) fixed and choose a fixed \(x\in R_1\) whose restriction to \(C\) is nonzero. Such sections exist because the moving canonical system is nonzero on \(C\). The condition \(xv_R=0\) in \(Q_4\) says, after passing to \(D\) and restricting to \(C\), that

$$
(xv_R)|_C\in
\theta_1|_C\,W_C+\theta_2|_C\,W_C
\tag{45}
$$

for every general quadratic pencil. Formula (36) gives \((xv_R)|_C=0\). Since \(C\) is integral and \(x|_C\ne0\), one gets \(v_R|_C=0\). Vary the linear parameters to obtain \(v_R=0\).

There are no equations above weight eight. We have proved

$$
\boxed{
\varphi|_{I_{\le6}}=0
\quad\Longrightarrow\quad
\varphi=0
\qquad\text{in }T_R^1(-5).
}
\tag{46}
$$

The use of (36) is necessary at the last step: the octic value has weight three, so its product with a linear section belongs to the varying spaces \(P'W_C\), not merely to the pencils \(P'\).

## Compute the sextic-value kernel

For \(\varphi\in\ker\operatorname{ct}_5\), all equation values through weight five are zero. Its remaining possible values are exactly the spaces \(A_6\) and \(H_{\mathrm{tail}}\) in (8). First syzygies of weight at most six impose no condition on those values: a coefficient on a sextic equation in weight six would be constant, and minimality makes it zero.

All other first-syzygy conditions are precisely

$$
L_6u+L_{\mathrm{tail}}h=0
\quad\text{in }B_5.
\tag{47}
$$

Indeed the ideal is generated through weight eight and the first-syzygy module through weight twelve. Satisfying the chosen minimal first syzygies satisfies all their polynomial multiples. No quotient by ambient derivations occurs in this weight.

If \(L_{\mathrm{tail}}h=0\), the tail \(h\) defines an actual tangent whose equation values through six vanish. Formula (46) gives \(h=0\). Thus \(L_{\mathrm{tail}}\) is injective. Existence of a solution to (47) is exactly the kernel condition in (10), and injectivity makes that solution unique. This proves (10) and (11).

These are finite matrices over \(\mathbf C\), using the actual multiplication in the finitely many pieces \(R_{j-5}\) and the actual coefficients of the first-syzygy differential. Neither the Hilbert vector nor the number of sextic equations alone replaces these matrices.

## The primary zero locus is linear

Let \(\varphi\in\ker\operatorname{ct}_5\). Choose minimal equation lifts \(F_i\), with weights \(d_i\le8\), and polynomial lifts

$$
p_i\in P_{d_i-5},\qquad
p_i=0\quad(d_i\le5).
\tag{48}
$$

For a syzygy \(\sum_i a_iF_i=0\) of weight ten, first-order compatibility gives

$$
\sum_i a_ip_i=\sum_i b_iF_i\in I_5,
\qquad b_i\in P_{5-d_i}.
\tag{49}
$$

Every nonzero \(b_i\) occurs on an equation of weight at most five. Hence \(\sum_i b_ip_i=0\) as a polynomial. Expanding gives

$$
\sum_i(a_i-tb_i)(F_i+tp_i)
=-t^2\sum_i b_ip_i=0.
\tag{50}
$$

This is the standard presentation formula for the primary obstruction, as in the [cubic constant calculation](cubic-primary-obstruction-constant-vanishing.md#the-second-order-calculation). Thus its constant values on all weight-ten syzygies vanish:

$$
\sigma_{10}\bigl(\kappa_2(\varphi)\bigr)=0.
\tag{51}
$$

The new full detector (5) makes \(\kappa_2(\varphi)=0\). Every later obstruction has weight \(-5n\), \(n\ge3\), and is zero by (3). The accepted intrinsic graded integration theorem therefore integrates every such \(\varphi\).

Conversely, suppose \(\kappa_2(\varphi)=0\). The same higher cutoff integrates \(\varphi\). If it has a nonzero quintic constant, the integrated graded algebra contains an exact relation \(F=\lambda t\), \(\lambda\ne0\), of weight five. The parameter is eliminated, and that algebra is generated in weights at most four. Its Hilbert series has no pole at a primitive fifth root. Flatness gives

$$
\operatorname{Hilb}_{\mathcal B}(z)
=\frac{P_R(z)}{(1-z)^4(1-z^5)},\qquad
P_R(z)=1+(r-4)z+(V-2r+6)z^2+(r-4)z^3+z^4.
\tag{52}
$$

Therefore \(\Phi_5(z)\mid P_R(z)\). Both polynomials are monic of degree four with constant coefficient one, so they agree. Comparing coefficients gives

$$
(V,r,c)=(5,5,50),
\tag{53}
$$

contrary to \(V\ge730\). This is the [quintic cyclotomic argument](highest-cone-weight-cyclotomic-restriction.md#weight-minus-five), now using the valid inequality \(4<5\) for the present generator bound. Thus every primary zero has zero quintic constants, proving (7).

## The exact polynomial family and its consequence

There is also a direct flatness certificate for (12). For every chosen minimal first syzygy \(\sum_i a_iF_i=0\) of weight \(j\le12\), choose homogeneous \(b_i\) with \(\sum_i a_ip_i=\sum_i b_iF_i\). Primary vanishing and the absence of relation-module coboundaries in degree minus ten imply \(\sum_i b_ip_i\in I\). Choose homogeneous \(c_i\) with

$$
\sum_i b_ip_i=\sum_i c_iF_i,\qquad
\deg c_i=j-10-d_i\le2-d_i.
\tag{54}
$$

Only equations of weight at most two can occur on the right, and their \(p_i\) are zero. Hence the syzygy has the exact lift

$$
\sum_i(a_i+tb_i+t^2c_i)(F_i-tp_i)=0.
\tag{55}
$$

Put \(J_t=(F_i-tp_i)_i\). If \(th=\sum_i a_i(t)(F_i-tp_i)\), the vector \((a_i(0))\) is a syzygy of the original \(F_i\). Express it in the chosen minimal first syzygies and subtract their exact lifts (55) from the coefficient vector. Every remaining coefficient is divisible by \(t\). Cancelling \(t\) in \(P[t]\) proves \(h\in J_t\), so

$$
(J_t:t)=J_t.
\tag{56}
$$

Positive grading then makes \(P[t]/J_t\) torsion-free over \(\mathbf C[t]\): after removing a power of \(t\), a hypothetical polynomial torsion relation has nonzero constant term, whose contribution in the lowest nonzero homogeneous degree cannot cancel. A torsion-free module over \(\mathbf C[t]\) is flat. This proves (12) directly from the finite equation and syzygy data.

The shape of (12) is also forced in any integrated graded deformation. Variables have weights at most four and therefore unique lifts, while equations have weights at most eight, below \(2\deg t=10\), so no equation has a \(t^2\) correction. The displayed polynomial family is exact, not just a first-order approximation.

For a nonzero kernel vector, its unique completed tangent is nonzero by (46). The [higher-weight intrinsic extension theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) then gives the canonical Gorenstein Fano fourfold with normal polarization \(5H\) and the bound (13). This conclusion requires an actual nonzero vector in the linear kernel (10). The theorem does not prove that such a vector exists, and therefore does not by itself supply an unconditional volume or Hodge bound.
