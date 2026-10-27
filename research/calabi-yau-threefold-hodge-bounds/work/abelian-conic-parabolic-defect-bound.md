# Abelian conic parabolic defect bound

Date: 2026-10-27. Status: completed parabolic conic bound, pending separate mathematical review. When one off-diagonal homomorphism of the two conic involutions vanishes, the actual nef endpoint cancellation bounds the full effective defect and both pulled-back discriminants, independently of the other homomorphism. The abstract cancellation includes arbitrary internal links. The proof gives explicit terminal third-Betti bounds and includes complex multiplication.

## Result

Let $A=E_-\times E_+$ be an actual product abelian surface, with its connected endpoint Albanese fibre classes represented in normalized Hermitian coordinates by

$$
C_-=\begin{pmatrix}0&0\\0&1\end{pmatrix},
\qquad C_+=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\tag{1}
$$

Suppose the two terminal endpoint models are smooth conic Mori fibrations over ruled surfaces $S_i\to E_i$. Use their [double-cover data](rational-abelian-cap-mori-reduction.md#conic-output)

$$
h_i:A\to S_i,\qquad j_i,\qquad R_i=-h_i^*K_{S_i},
\qquad Q_i=\frac14R_i,
\qquad \mathcal D_i=h_i^*\Delta_i.
\tag{2}
$$

Here $\Delta_i$ is the conic discriminant. The terminal boundary normals satisfy

$$
N_i+j_i^*N_i=16Q_i-\mathcal D_i,
\qquad Q_i^2=C_i^2=0,
\qquad Q_i\cdot C_i=1.
\tag{3}
$$

Assume the parabolic configuration, after interchanging the two endpoints if necessary:

$$
Q_-=C_+,
\qquad
Q_+=\begin{pmatrix}q&z\\\bar z&1\end{pmatrix},
\qquad q=|z|^2\ge0.
\tag{4}
$$

This is the case where the linear parts of the involutions have the form

$$
j_-=\begin{pmatrix}-1&0\\0&1\end{pmatrix},
\qquad
j_+=\begin{pmatrix}1&0\\g&-1\end{pmatrix}.
\tag{5}
$$

In the corresponding normalization, $q=\deg(g)/4$ when $g\ne0$. The proof allows arbitrary $q$ and also $g=0$. Translations in the involutions act trivially on divisor classes.

The polarization input is an actual nef decomposition

$$
P_-=N_-+L_--L_+\text{ nef},\qquad
P_+=N_++L_+-L_-\text{ nef},
\tag{6}
$$

where $L_i$ is a nef $j_i$-invariant class, and

$$
S:=P_-+P_+=N_-+N_+
\tag{7}
$$

is the effective integral sum of all endpoint centres and internal normal defects. The [endpoint cancellation formula](abelian-link-polarization-transport.md#endpoint-cancellation), divided by $T>0$, supplies (6) with $L_i=B_i/T$ for an arbitrary chain of smooth internal links. Thus no equality of transported endpoint polarizations is assumed here.

Then the integral ample class

$$
H_*=4Q_++C_+,
\qquad H_*^2=8,
\tag{8}
$$

satisfies

$$
\boxed{H_*\cdot S\le72,\qquad S^2\le256,}
\tag{9}
$$

and

$$
\boxed{
H_*\cdot\mathcal D_-\le144,\qquad
H_*\cdot\mathcal D_+\le80,
\qquad
H_*\cdot(S+\mathcal D_-+\mathcal D_+)\le296.}
\tag{10}
$$

In particular the total defect has at most $72$ irreducible components counted with multiplicity, and the sum of their normalization genera, also counted with multiplicity, is at most $200$.

For each actual terminal conic Mori cap $W_i$, one furthermore has

$$
\boxed{0\le\Delta_i\cdot f_i\le8,\qquad b_3(W_i)\le228,}
\tag{11}
$$

where $f_i$ is a ruled fibre of $S_i\to E_i$.

## Matrix inequality

The nef invariant cones are the nonnegative spans of $(Q_i,C_i)$. Absorb the factor $1/T$ into the invariant classes in (6), and write

$$
L_-=vQ_-+uC_-,\qquad
L_+=wQ_++rC_+,
\qquad u,v,w,r\ge0,
\tag{12}
$$

and

$$
P_-=\begin{pmatrix}a&b\\\bar b&c\end{pmatrix},
\qquad
P_+=\begin{pmatrix}d&e\\\bar e&f\end{pmatrix}.
\tag{13}
$$

Both matrices are positive semidefinite. The intersection pairing is the polarized determinant, and $N_i\cdot C_i\le8$, $N_i\cdot Q_i\le0$ follow from (3). The latter pair of normal inequalities is valid even when a fibre anticanonical degree is initially nonpositive.

Set $p=P_+\cdot Q_+\ge0$. The inequalities $N_-\cdot Q_-\le0$ and $N_+\cdot C_+\le8$ read

$$
u\ge w+c,
\qquad f+u-w\le8.
\tag{14}
$$

Thus

$$
S\cdot C_+=c+f\le8.
\tag{15}
$$

The other two normal inequalities, $N_+\cdot Q_+\le0$ and $N_-\cdot C_-\le8$, give

$$
r-v\ge qu+p,
\qquad a+qw+r-v\le8.
\tag{16}
$$

Consequently

$$
a+q(u+w)+p\le8,
\qquad a+qc+p\le8.
\tag{17}
$$

Positive semidefiniteness gives $|b|^2\le ac$. Therefore

$$
\begin{aligned}
P_-\cdot Q_+
&=a+qc-2\operatorname{Re}(b\bar z)\\
&\le a+qc+2\sqrt{aqc}
\le2(a+qc).
\end{aligned}
\tag{18}
$$

Adding $p$ and using (17) proves

$$
S\cdot Q_+\le16.
\tag{19}
$$

No bound on $z$, $g$, or $q$ enters (15) or (19). Since $4Q_+=R_+$ is integral, (8) is integral and ample. These two inequalities prove its degree bound in (9). Hodge index in the plane spanned by $Q_+,C_+$ gives

$$
S^2\le2(S\cdot Q_+)(S\cdot C_+)\le256.
\tag{20}
$$

Every integral curve on $A$ has positive integral $H_*$-degree. Also $g(\widetilde C)\le1+C^2/2$ for its normalization. Applying these facts to the effective divisor $S$, with multiplicities and nonnegative pairwise intersections, proves the component-count and genus assertions after (10).

## Discriminant degree

Define the two invariant normal coefficients by

$$
d_i=N_i\cdot C_i,
\qquad n_i=-N_i\cdot Q_i\ge0,
\qquad \delta_i=8-d_i\ge0.
\tag{21}
$$

The matrix expressions above give

$$
\begin{aligned}
n_-&=u-w-c,& d_+&=c+f+n_-,\\
n_+&=r-v-qu-p,& d_-&=a+q(u+w)+p+n_+.
\end{aligned}
\tag{22}
$$

Every term on the right is nonnegative. Since $d_i\le8$, it follows that

$$
0\le d_i,n_i,\delta_i\le8,
\qquad qn_-\le qu\le8.
\tag{23}
$$

The invariant part of $N_i$ is $d_iQ_i-n_iC_i$. Hence (3) becomes

$$
\mathcal D_i=2\delta_iQ_i+2n_iC_i.
\tag{24}
$$

Since $Q_-=C_+$, $Q_+\cdot C_-=q$, and $C_-\cdot C_+=1$, one obtains

$$
\begin{aligned}
H_*\cdot\mathcal D_-&=8\delta_-+2n_-(4q+1)\le144,\\
H_*\cdot\mathcal D_+&=2\delta_++8n_+\le80.
\end{aligned}
\tag{25}
$$

This proves (10), including the direction in which an unbounded shear would otherwise multiply a discriminant coefficient.

## Terminal topology

Since $h_i$ has degree two and $h_i^*K_{S_i}=-4Q_i$, equation (24) gives

$$
\Delta_i^2=4\delta_i n_i,
\qquad \Delta_i\cdot K_{S_i}=-4n_i,
\qquad
p_a(\Delta_i)=1+2n_i(\delta_i-1)\le113.
\tag{26}
$$

For the zero divisor, the arithmetic-genus expression is interpreted as the intersection polynomial; the Euler calculation below still gives zero discriminant contribution.

A smooth complex conic bundle has a reduced nodal discriminant; its nonreduced conics occur precisely at the discriminant nodes. These local facts are [Tanaka, Proposition 7.2 and Theorem 4.3](https://arxiv.org/html/2308.08119v2). The fibre Euler numbers are respectively $2$, $3$, and $2$ off the discriminant, at its smooth points, and at its nodes.

Let $\eta_i$ be the number of nodes. Additivity and normalization of the nodal curve give

$$
\begin{aligned}
e(W_i)
&=2e(S_i)+e(\Delta_i)-\eta_i\\
&=2e(S_i)-\Delta_i\cdot(\Delta_i+K_{S_i})\\
&=-4n_i(\delta_i-1),
\end{aligned}
\tag{27}
$$

because a ruled surface over an elliptic curve has Euler number zero. The terminal Mori cap has $q=1$, $h^{2,0}=0$, and relative Picard number one over the ruled surface. Thus $b_1(W_i)=2$, $b_2(W_i)=3$, and $e(W_i)=4-b_3(W_i)$. Consequently

$$
\boxed{b_3(W_i)=4+4n_i(\delta_i-1)\le228.}
\tag{28}
$$

This obtains the terminal topological bound from the actual discriminant, without controlling the anti-invariant normal class separately.

The same Euler calculation supplies a general conic terminal bound beyond the parabolic case. If an integral ample class $H$ on $A$ satisfies $H\cdot\mathcal D\le M$, where $\mathcal D=h^*\Delta$, then $\Delta\cdot K_S\le0$ because $-h^*K_S=R$ is nef. Since $H^2$ is a positive even integer, Hodge index gives

$$
\boxed{
b_3(W)=4+\Delta\cdot(\Delta+K_S)
\le4+\frac{\mathcal D^2}{2}
\le4+\frac{M^2}{2H^2}
\le4+\frac{M^2}{4}.}
\tag{29}
$$

This statement requires a smooth conic Mori cap over a ruled surface with $q=1$ and $h^{2,0}=0$, as above; it does not require the parabolic involution configuration.

## Mixed degree ceiling

The matrix proof uses the conic normal identity only through $N_i\cdot Q_i\le0$ and $N_i\cdot C_i\le8$. If the latter upper bounds are replaced by $M_-,M_+>0$, the same proof gives

$$
\begin{gathered}
S\cdot C_+\le M_+,
\qquad S\cdot Q_+\le2M_-,
\qquad S^2\le4M_-M_+,\\
n_-\le M_+,\qquad n_+\le M_-,\qquad qn_-\le M_-.
\end{gathered}
\tag{30}
$$

This includes a mixed del Pezzo/conic pair in the parabolic configuration. The del Pezzo normal has the [nef isotropic decomposition](abelian-cap-polarized-defect-bound.md#isotropic-normal-decomposition) $N=dQ-nC$, with $1\le d\le9$, $n\ge0$, and terminal residual a positive multiple of $C$. Thus it meets the same scalar and residual-cone hypotheses with ceiling nine, without introducing a geometric deck involution. The conic ceiling remains eight.

In either orientation, (30) yields

$$
n_{\mathrm{DP}}\le8<9,
\qquad S^2\le288,
\qquad n_{\mathrm{conic}}\le9,
\qquad 0\le\delta_{\mathrm{conic}}\le8.
\tag{31}
$$

For an integer $m>0$ clearing the denominator of $Q_+$, the ample class $H_*=mQ_++C_+$ has

$$
H_*\cdot S\le2mM_-+M_+.
\tag{32}
$$

If $Q_+$ is conic, take $m=4$ and $(M_-,M_+)=(9,8)$, obtaining degree at most $80$. If $Q_+$ is del Pezzo, take $m=d^2\le81$ and $(M_-,M_+)=(8,9)$, obtaining degree at most $1305$. The latter class is integral because $d^2Q=dN+dnC$ and $dn=-N^2/2\in\mathbf Z$.

In the second orientation, where $Q_{\mathrm{conic}}=C_{\mathrm{DP}}$, the discriminant estimate is

$$
H_*\cdot\mathcal D_{\mathrm{conic}}
=2m\delta_{\mathrm{conic}}+2n_{\mathrm{conic}}(mq+1)
\le32m+18\le2610.
\tag{33}
$$

In the first orientation its degree is at most $88$. Thus the mixed parabolic branch also has a bounded integral degree for the complete defect and the actual conic discriminant.

The [del Pezzo terminal theorem](del-pezzo-abelian-cap-terminal-bound.md) applies with its shift parameter $M=9$, while (28) applies to the conic cap. Consequently

$$
\boxed{
b_3(W_{\mathrm{DP}})\le11483714090,
\qquad b_3(W_{\mathrm{conic}})\le256.}
\tag{34}
$$

## Scope

The proof uses the actual product-interface normalization and the parabolic arrangement (4). For two conic outputs, this is one vanishing off-diagonal involution homomorphism; the mixed corollary only needs the corresponding numerical isotropic rays. Its polarization input is the abstract nef cancellation (6), already established for arbitrary internal links. It therefore bounds every endpoint centre and every effective internal defect appearing in (7); the number of zero-defect links need not be bounded.

The case with both off-diagonal homomorphisms nonzero requires a different conic estimate. The [common-ramification-ray case](abelian-cap-common-ramification-bound.md) is separate. No assertion about arbitrary Calabi–Yau threefolds without the stated degeneration and terminal-output hypotheses is made.
