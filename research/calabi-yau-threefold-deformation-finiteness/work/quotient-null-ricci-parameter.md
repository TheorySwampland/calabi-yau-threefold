# Parameter regularity of the collapsing Ricci-flat potential

Date: 2026-10-14. Status: unconditional estimates for the actual Ricci-flat family, followed by an exact obstruction to obtaining acceleration-energy decay from its cubic moment. The estimates do not prove a splitting or semiampleness.

The established boundedness of the Ricci-flat potentials has a useful consequence after combining their second variation with Ricci nonnegativity and the uniform diameter bound. Their logarithmic parameter velocity is uniformly bounded, and its normalized Dirichlet energy is uniformly bounded. Their normalized acceleration has a uniform upper bound and a weak \(L^{3/2}\) bound. These conclusions require neither positivity nor a pointwise bound for the harmonic representative of the ample class.

## Setting

Use the family and notation of [quotient-null-ricci-energy.md](quotient-null-ricci-energy.md). In particular,
\[
D^3=0,\qquad D^2=\kappa c_2(X),\qquad
a=D^2H>0,\quad b=DH^2,\quad c=H^3,
\]
\[
Q(t)=(D+tH)^3=t(3a+3bt+ct^2),\qquad
d\mu=\frac{\omega_t^3}{Q(t)}.
\tag{1}
\]
The probability measure \(\mu\) is independent of \(t\). Choose smooth closed representatives, with \(\theta_H>0\), and normalize the potentials by
\[
\omega_t=\theta_D+t\theta_H+dd^c\varphi_t,\qquad
\int_X\varphi_t\,d\mu=0.
\tag{2}
\]
The established bound \(\sup_{0<t\le t_0}\|\varphi_t\|_\infty\le M\) remains valid after this normalization.

Write
\[
b_t=t\dot\omega_t,\qquad B_t=\omega_t^{-1}b_t,\qquad
v_t=t\dot\varphi_t,\qquad u_t=t^2\ddot\varphi_t,
\tag{3}
\]
and use \(\Delta_t=\Lambda_tdd^c\), with nonpositive spectrum. A constant factor between this Laplacian and the real Laplace–Beltrami operator changes only dimensional constants below. Write \(\mathbb E f=\int_Xf\,d\mu\).

The first and second variations of the Ricci-flat volume equation give
\[
\begin{split}
\operatorname{tr}B_t&=m(t)=\frac{tQ'(t)}{Q(t)},\\
\Delta_tv_t&=m(t)-r_t,\qquad
r_t=t\operatorname{tr}_{\omega_t}\theta_H\ge0,\qquad
\mathbb E r_t=m(t),\\
\Delta_tu_t&=f_t-M_2(t),\qquad
f_t=\operatorname{tr}B_t^2\ge0,\qquad
M_2(t)=\mathbb E f_t.
\end{split}
\tag{4}
\]
Both \(u_t\) and \(v_t\) have mean zero. Explicitly,
\[
\begin{split}
m(t)&=\frac{3(a+2bt+ct^2)}{3a+3bt+ct^2},\\
e(t)&=\mathbb E e_2(B_t)=
\frac{3t(b+ct)}{3a+3bt+ct^2},\\
d(t)&=\mathbb E\det B_t=
\frac{ct^2}{3a+3bt+ct^2},\\
M_2(t)&=m(t)^2-2e(t)=1+O(t^2).
\end{split}
\tag{5}
\]
The threefold is Ricci-flat, and its diameter has a uniform upper bound by [Tosatti, *Limits of Calabi–Yau metrics when the Kähler class degenerates*, Theorem 3.1](https://ems.press/content/serial-article-files/31676#page=5). No lower volume bound will be used.

## A normalized Poisson estimate through collapse

**Lemma.** Let \(M^n\) be a closed connected Riemannian manifold with \(\operatorname{Ric}\ge0\), diameter \(\ell\), and normalized volume measure \(\mu=dV/\operatorname{Vol}M\). Suppose
\[
\Delta u=q-A,\qquad q\ge0,\qquad A=\int_Mq\,d\mu,\qquad
\int_Mu\,d\mu=0.
\tag{6}
\]
Then
\[
\sup_Mu\le C_n\ell^2A,\qquad
\|u\|_{L^1(\mu)}\le 2C_n\ell^2A.
\tag{7}
\]
If \(n>2\), then
\[
\mu\{|u|>\lambda\}
\le C_n\left(\frac{\ell^2A}{\lambda}\right)^{n/(n-2)}
\quad(\lambda>0).
\tag{8}
\]
Thus
\[
\|u\|_{L^{n/(n-2),\infty}(\mu)}
\le C_n\ell^2A,\qquad
\|u\|_{L^p(\mu)}\le C_{n,p}\ell^2A
\quad\left(1\le p<\frac n{n-2}\right).
\tag{9}
\]

**Proof.** The case \(A=0\) is immediate. Let \(P_s=e^{s\Delta}\), with kernel \(h_s\) relative to \(\mu\). The Li–Yau parabolic Harnack inequality and Bishop–Gromov comparison give
\[
0\le h_s(x,y)\le C_n(\ell^2/s)^{n/2},
\qquad 0<s\le\ell^2.
\tag{10}
\]
Indeed, for the kernel \(H_s\) relative to unnormalized volume, Harnack compares \(H_s(x,y)\) with \(H_{2s}(x,z)\), at a dimensional factor whenever \(z\in B(y,\sqrt s)\). Integrating over that ball gives \(H_s(x,y)\le C_n/\operatorname{Vol}B(y,\sqrt s)\). Relative volume comparison gives
\[
\operatorname{Vol}B(y,\sqrt s)
\ge \operatorname{Vol}(M)(\sqrt s/\ell)^n.
\]
This proves (10). The source for the Harnack inequality is [Li–Yau, *On the parabolic kernel of the Schrödinger operator*, Theorem 2.2(i), pp.167–168; see also Theorem 2.3 and Theorem 3.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6384-11511_2006_Article_BF02399203.pdf), with potential and lower Ricci-bound parameter zero.

Apply the same Harnack inequality at times \(\ell^2,2\ell^2\), now comparing arbitrary spatial points, and integrate one of them. It gives
\[
h_{2\ell^2}(x,y)\ge a_n:=2^{-n/2}e^{-1/4}>0.
\tag{11}
\]
Consequently
\[
P_{2\ell^2}=a_n\Pi+(1-a_n)\mathcal R,
\]
where \(\Pi f=\int f\,d\mu\), and \(\mathcal R\) is a Markov operator preserving \(\mu\). The mean-zero part contracts in \(L^\infty\) by \(1-a_n\) at every such time step. Starting with (10) at time \(\ell^2\) gives
\[
\|P_sq-A\|_\infty\le C_nA e^{-c_ns/\ell^2},
\qquad s\ge\ell^2.
\tag{12}
\]

The inverse-Laplacian formula is
\[
u=-\int_0^\infty(P_sq-A)\,ds.
\tag{13}
\]
For \(0\le s\le\ell^2\), positivity gives \(-(P_sq-A)\le A\). The remaining integral is controlled by (12). This proves the upper bound in (7). Mean zero gives \(\|u\|_1=2\int u_+\,d\mu\), proving its second assertion.

To obtain the endpoint estimate, let \(0<\tau\le\ell^2\) and split
\[
u=-w_\tau+R_\tau,\qquad
w_\tau=\int_0^\tau P_sq\,ds\ge0.
\]
Equations (10) and (12) give
\[
\|w_\tau\|_1=\tau A,\qquad
\|R_\tau\|_\infty
\le C_nA\ell^n\tau^{-(n-2)/2}.
\tag{14}
\]
The second bound includes the constant term \(\tau A\) from (13). For \(\lambda\) larger than a dimensional multiple of \(A\ell^2\), choose
\[
\tau\asymp
\ell^2\left(\frac{A\ell^2}{\lambda}\right)^{2/(n-2)}
\]
so that \(\|R_\tau\|_\infty\le\lambda/2\). Markov's inequality now gives
\[
\mu\{|u|>\lambda\}\le\frac{2\tau A}{\lambda},
\]
which is (8). For smaller \(\lambda\), increase the dimensional constant and use \(\mu(M)=1\). Integrating the distribution estimate proves (9). \(\square\)

The constants involve diameter, dimension, and the mass of the positive source. They do not deteriorate when the unnormalized volume tends to zero.

## Acceleration and velocity bound

Apply the lemma with \(n=6\), \(q=f_t\), and \(A=M_2(t)\). The diameter and (5) are bounded. Therefore
\[
\boxed{
\sup_Xu_t\le C,\qquad
\|u_t\|_{L^{3/2,\infty}(\mu)}\le C,\qquad
\|u_t\|_{L^p(\mu)}\le C_p\quad(1\le p<3/2).
}
\tag{15}
\]
In particular, the second parameter derivative obeys the one-sided estimate
\[
\ddot\varphi_t(x)\le K/t^2
\tag{16}
\]
uniformly in \(x,t\).

This one-sided estimate combines with boundedness of \(\varphi_t\) to control the full first derivative. For \(0<t\le t_0/2\), integration of (16) on \([t,2t]\) and \([t/2,t]\), respectively, gives
\[
\begin{split}
t\dot\varphi_t
&\ge\varphi_{2t}-\varphi_t-K(1-\log2),\\
t\dot\varphi_t
&\le 2(\varphi_t-\varphi_{t/2})
+2K(\log2-\tfrac12).
\end{split}
\tag{17}
\]
For example, the forward Taylor remainder is at most
\[
K\int_t^{2t}\frac{2t-r}{r^2}\,dr=K(1-\log2).
\]
Consequently
\[
\boxed{\|v_t\|_\infty=\|t\dot\varphi_t\|_\infty\le C.}
\tag{18}
\]

The same normalization also controls its Dirichlet energy. Since \(r_t\ge0\), \(\mathbb E r_t=m(t)\), and \(\mathbb E v_t=0\), equation (4) implies
\[
\boxed{
\mathcal D_t(v_t):=-\mathbb E(v_t\Delta_tv_t)
=\mathbb E(v_tr_t)
\le m(t)\|v_t\|_\infty\le C.
}
\tag{19}
\]
This is the Dirichlet energy for the selected Laplacian convention. For \(\Delta_t=\operatorname{tr}_{\omega_t}i\partial\bar\partial\), it is \(\tfrac12\mathbb E|\nabla v_t|^2\).

Equations (15), (18), and (19) are estimates for the actual Ricci-flat family under the established hypotheses. In logarithmic parameter \(s=\log t\), they also give
\[
\|\partial_s\varphi_{e^s}\|_\infty\le C,\qquad
\|\partial_s^2\varphi_{e^s}\|_{L^p(\mu)}
=\|u_{e^s}+v_{e^s}\|_{L^p(\mu)}\le C_p,
\quad p<3/2.
\tag{20}
\]

For comparison, an additional uniform-convergence theorem for the potentials would give an actual decay statement. If \(\varphi_t\to\varphi_0\) uniformly, put
\[
\eta(t)=\sup_{r\in[t/2,2t]}\|\varphi_r-\varphi_0\|_\infty.
\]
Apply the slope argument on intervals of relative length \(0<\delta\le1/2\). It yields
\[
\|v_t\|_\infty\le C(\eta(t)/\delta+\delta).
\]
Optimizing gives \(\|v_t\|_\infty=O(\sqrt{\eta(t)})\), and (19) then tends to zero. Uniform convergence is not an assumption of the unconditional estimates and has not been proved here.

## Exact cancellation in the moment evolution

The energy relevant to a projection or harmonic-square argument contains two more spatial derivatives:
\[
G_t=\omega_t^{-1}dd^cu_t,\qquad
\mathcal V(t)=\operatorname{Var}_\mu(f_t)
=\mathbb E|G_t|^2.
\tag{21}
\]
The last equality and the following projection identity were established in [quotient-null-ricci-energy.md](quotient-null-ricci-energy.md):
\[
\mathbb E|B_t^2-B_t|^2=\tfrac12\mathcal V(t)+\mathcal R(t),
\tag{22}
\]
\[
\mathcal R(t)=
m^2(m-1)^2-2(2m-1)(m-1)e+(4m-6)d+2e^2.
\tag{23}
\]
There is a further exact identity, using the actual closed forms of the family, which explains why the natural cubic moment does not bound \(\mathcal V\).

Suppress \(t\), put \(s=\log t\), and let \(g=dd^cu\). Exactness and closedness give
\[
\int_Xg\wedge b^2=0,\qquad
\mathbb E\operatorname{tr}(BG)=0.
\tag{24}
\]
The second equality follows also from harmonicity of \(b\). Expanding the first equality by the mixed determinant identity gives
\[
\mathbb E\left[
(m^2-f)\operatorname{tr}G
-2m\operatorname{tr}(BG)
+2\operatorname{tr}(B^2G)\right]=0.
\]
Since \(\operatorname{tr}G=f-\mathbb E f\), it follows that
\[
\boxed{\mathbb E\operatorname{tr}(B^2G)=\tfrac12\mathcal V(t).}
\tag{25}
\]
The endomorphism evolution is
\[
B_s=B-B^2+G.
\tag{26}
\]
Combining (21), (24), and (25) yields
\[
\boxed{
\mathbb E|B_s|^2
=\mathbb E|B^2-B|^2
=\tfrac12\mathcal V(t)+\mathcal R(t).
}
\tag{27}
\]

Now define the cubic moment
\[
F(t)=\mathbb E\operatorname{tr}
\left(\frac{B_t^3}{3}-\frac{B_t^2}{2}\right).
\]
Differentiating and using (25) gives
\[
\begin{split}
F_s
&=\mathbb E\operatorname{tr}((B^2-B)(B-B^2+G))\\
&=-\mathbb E|B^2-B|^2+\tfrac12\mathcal V(t)
=-\mathcal R(t).
\end{split}
\tag{28}
\]
Thus the acceleration contribution cancels exactly; it does not appear as a dissipated energy.

Substitution from (5) gives the positive rational expression
\[
\mathcal R(t)=
\frac{3t^2}{(3a+3bt+ct^2)^4}
\left[
9a^2(3b^2-2ac)+36a^2bc\,t+36a^2c^2t^2
+12abc^2t^3+c^2(3b^2-2ac)t^4
\right].
\tag{29}
\]
The Khovanskii–Teissier inequality gives \(b^2\ge ac\), so every displayed coefficient is positive. In particular,
\[
\mathcal R(t)=\frac{3b^2-2ac}{3a^2}t^2+O(t^3).
\tag{30}
\]
Since \(F(t)\to-1/6\) at zero, equation (28) gives the exact integrated statement
\[
\int_0^T
\left(\mathbb E|B_s|^2-\tfrac12\mathcal V(t)\right)\frac{dt}{t}
=-\frac16-F(T)
=\frac{3b^2-2ac}{6a^2}T^2+O(T^3).
\tag{31}
\]
This bounds the difference of the two nonnegative quantities, not either quantity separately.

## Remaining estimate

The unconditional estimates now available are
\[
u_t\ \text{bounded above and in weak }L^{3/2}(\mu),\qquad
v_t\ \text{bounded in }L^\infty,\qquad
\mathcal D_t(v_t)\ \text{bounded}.
\]
They do not control \(\|\Delta_tu_t\|_{L^2(\mu)}^2=\mathcal V(t)\), nor the curvature-weighted negative part of \(B_t\) isolated in the preceding energy note. No estimate here makes \(B_t\) positive or controls its pointwise norm.

The cubic evolution supplies a precise barrier: its apparent projection-defect term is canceled by the exact second-variation term. An estimate for the acceleration source \(f_t-\mathbb E f_t\), or a further structural argument giving uniform coercivity through collapse, is still required to reach a projection or a parallel splitting.
