# Parabolic affine meridian forces divisor collapse

Date: 2026-10-16. Status: a local analytic consequence of the flat period/developing-coordinate setup, finite trace, and continuous local potentials. This note accepts the flat connection supplied under the hypotheses of [smooth flatness](quotient-null-smooth-flatness.md). It assumes an analytic divisor and a smooth flat pencil on its complement; it does not construct either from the measurable pencil.

## Local statement

Let
\[
V=\Delta_z\times\Delta_w^2,
\qquad B=\{z=0\},
\qquad V^*=V\setminus B.
\]
On the universal cover of \(V^*\), assume a holomorphic period \(\tau=u+iv\in\mathbb H\), real flat affine developing coordinates \((x_j,y_j)\), and holomorphic functions
\[
W_j=x_j+\tau y_j,
\qquad
\alpha_j=\frac{dW_j-y_j\,d\tau}{\sqrt v},
\qquad
P=i\sum_{j=1}^2\alpha_j\wedge\bar\alpha_j.
\tag{1}
\]
Assume the positive generator of meridian monodromy acts by
\[
\tau\longmapsto\tau+1,
\qquad
W_j\longmapsto W_j+A_j+B_j\tau,
\tag{2}
\]
with constant affine coefficients. In the real affine model the constants \(A_j,B_j\) are real. Suppose \(P\) is single-valued on \(V^*\), has finite trace on smaller neighborhoods of \(B\), and is the restriction of a positive closed current on \(V\) with continuous local potentials.

**Theorem.** After shrinking around any point of \(B\), a holomorphic change of the normal coordinate and constant real translations of the Betti developing coordinates put (1) in the form
\[
\tau=\frac{\log z}{2\pi i},
\qquad
W_j=H_j(z,w),
\qquad H_j\in\mathcal O(V).
\tag{3}
\]
The extension of \(P\) has a continuous potential that vanishes identically on \(B\). In particular,
\[
\boxed{P|_B=0,\qquad (P|_B)^2=0.}
\tag{4}
\]
Here restriction means restriction of a current with continuous local potentials, not a limit of all ambient coefficients. In particular, normal coefficients may still be unbounded.

## Period coordinate

The function
\[
q=e^{2\pi i\tau}
\]
is single-valued, holomorphic, and bounded by one on \(V^*\), so it extends holomorphically across \(B\). Its winding number on each positively oriented normal circle is one, because the change of \(\tau\) is one. Its extension therefore has a simple zero on every normal disc. Consequently
\[
q=z\,h(z,w),\qquad h\in\mathcal O(V),\quad h|_B\neq0.
\tag{5}
\]
After shrinking, \(q\) is a holomorphic normal coordinate. Replacing \(z\) by \(q\) and choosing the logarithm on the cover gives the first formula in (3) exactly. In particular, \(\tau\) is independent of \(w\) in these coordinates. Write
\[
z=e^{2\pi i\tau},\qquad u\in[-1/2,1/2],\quad v>v_0.
\tag{6}
\]
This also shows that a negative translation \(\tau\mapsto\tau-1\) cannot occur for a holomorphic period with values in \(\mathbb H\) around the positive meridian: it would give a bounded holomorphic \(q\) of winding number minus one.

## Affine term

The real affine transformation inducing (2) is
\[
y_j\longmapsto y_j+B_j,
\qquad
x_j\longmapsto x_j-y_j+(A_j-B_j).
\tag{7}
\]
This explains the reality of \(A_j,B_j\). Solving the difference equation (2) gives
\[
W_j=\frac{B_j}{2}\tau^2+C_j\tau+H_j(z,w),
\qquad C_j=A_j-\frac{B_j}{2},
\tag{8}
\]
where \(H_j\) is single-valued and holomorphic on \(V^*\). At this point no bound or meromorphic extension of \(H_j\) is assumed.

For one component, omit the subscript and put
\[
Q=W_\tau-\frac{\operatorname{Im}W}{v}.
\tag{9}
\]
Since \(y=\operatorname{Im}W/v\), the normal coefficient of \(\alpha\) in (1) is \(Q/\sqrt v\) in the \(\tau\)-coordinate. The change of variables \(dz=2\pi iz\,d\tau\) shows that its normal trace integral is exactly, up to the fixed convention for Euclidean area,
\[
\int_{\Delta_w^2}\int_{v_0}^{\infty}\int_{-1/2}^{1/2}
\frac{|Q(u+iv,w)|^2}{v}\,du\,dv\,dV_w<\infty.
\tag{10}
\]
This follows from finite trace of the positive current; a local holomorphic coordinate change preserves the relevant finiteness on smaller polydiscs.

Let \(h_0(w)\) be the zeroth Laurent coefficient of \(H\) in \(z\). Circular averaging gives
\[
\int_{-1/2}^{1/2}H\,du=h_0(w),
\qquad
\int_{-1/2}^{1/2}H_\tau\,du=0.
\tag{11}
\]
For the real constants in (8), direct substitution into (9) yields
\[
\int_{-1/2}^{1/2}Q\,du
=iBv-\frac{\operatorname{Im}h_0(w)}{v}.
\tag{12}
\]
By Jensen's inequality, (10) is bounded below on each normal disc by the integral of the squared modulus of (12), divided by \(v\). If \(B\neq0\), this contains \(B^2\int_{v_0}^{\infty}v\,dv\), a contradiction. Fubini supplies finite normal energy for almost every \(w\), which suffices since \(B\) is constant. Hence
\[
B_j=0\quad(j=1,2).
\tag{13}
\]

For completeness, finite trace also excludes the proposed nonreal linear coefficient even if one temporarily allows complex constants in (8). Write \(B=p+iq\) and \(C=a+ib\). The same centered angular average is
\[
\int_{-1/2}^{1/2}Q\,du
=\left(-\frac q2+ip\right)v+ib
 -\frac{q/24+\operatorname{Im}h_0(w)}{v}.
\tag{14}
\]
Finite integral (10) first forces \(p=q=0\), and then \(b=0\) because otherwise it contains a positive multiple of \(\int dv/v\). Thus the energy argument itself forces \(B=0\) and \(\operatorname{Im}C=0\).

The remaining real linear term is removable by a constant real Betti translation:
\[
\widetilde y_j=y_j-C_j,
\qquad
\widetilde W_j=W_j-C_j\tau,
\qquad
\widetilde x_j=x_j.
\tag{15}
\]
It preserves \(dW_j-y_jd\tau\), hence preserves \(\alpha_j\) and \(P\). After this translation, \(W_j=H_j(z,w)\) is single-valued. Equivalently, finite trace forces the real affine parabolic holonomy to have a fixed point and to be conjugate by a real translation to its linear part.

## Laurent removal

With the normalization just obtained, write
\[
H(z,w)=\sum_{n\in\mathbb Z}h_n(w)z^n.
\tag{16}
\]
The coefficients are holomorphic in \(w\), and the Laurent expansion converges normally on compact subannuli. Since
\[
Q=H_\tau-\frac{\operatorname{Im}H}{v},
\]
its angular Fourier coefficient of index \(k\) is
\[
Q_k(v,w)
=i\left[
\left(2\pi k+\frac1{2v}\right)h_k(w)e^{-2\pi kv}
-\frac1{2v}\overline{h_{-k}(w)}e^{2\pi kv}
\right].
\tag{17}
\]
For \(k=-m<0\), a nonzero \(h_{-m}(w)\) gives exponential growth
\[
|Q_{-m}(v,w)|\geq c_m|h_{-m}(w)|e^{2\pi mv}
\]
for all sufficiently large \(v\). Parseval's inequality then contradicts finite normal energy (10). Thus all negative coefficients vanish for almost every \(w\). Their holomorphic dependence, or simply continuity and their almost-everywhere vanishing, gives
\[
h_{-m}\equiv0\qquad(m\geq1).
\tag{18}
\]
The Laurent expansion therefore extends \(H\) holomorphically across \(B\), jointly in \((z,w)\). Applying this to both components proves (3). In particular, the \(H_j\) are uniformly bounded on every smaller closed polydisc.

## Continuous potential and restriction

Set
\[
\psi=\frac{2}{v}\sum_{j=1}^2(\operatorname{Im}H_j)^2
\quad\text{on }V^*.
\tag{19}
\]
A direct differentiation, using holomorphicity of \(H_j\) and \(\tau\), gives
\[
i\partial\bar\partial\psi
=\frac{i}{v}\sum_{j=1}^2
\left(dH_j-\frac{\operatorname{Im}H_j}{v}d\tau\right)
\wedge
\overline{\left(dH_j-\frac{\operatorname{Im}H_j}{v}d\tau\right)}
=P.
\tag{20}
\]
Since \(v=-\log|z|/(2\pi)\to\infty\) and the \(H_j\) are bounded, \(\psi\to0\) uniformly on compact subsets along \(B\). Thus setting \(\psi|_B=0\) gives a continuous function on \(V\). It is plurisubharmonic: on complex lines not contained in \(B\), use the removable-singularity property for bounded subharmonic functions at the isolated intersection; on lines contained in \(B\), it is identically zero.

It remains to identify this extension with the given current. Let \(\phi\) be a continuous local potential for that current. On \(V^*\), the continuous function \(\phi-\psi\) is pluriharmonic. Its restriction to a complex line not contained in \(B\) extends harmonically across the isolated intersection by continuity. On a line contained in \(B\), use uniform convergence of its restrictions to parallel lines outside \(B\). Hence \(\phi-\psi\) is pluriharmonic on all of \(V\), and the given current equals \(i\partial\bar\partial\psi\) there. Therefore
\[
P|_B=i\partial\bar\partial(\psi|_B)=0,
\]
as claimed.

The same calculation with \(rH_1+sH_2\), for fixed real pencil coefficients \(r,s\), gives a continuous potential vanishing on \(B\) for every rank-one positive member of the pencil. Thus the conclusion applies to the whole pencil whenever those members carry the assumed continuous-potential extensions.

## Lift and scope

If the linear monodromy is a negative unipotent lift of the same projective parabolic element, pass first to the double cover \(z=t^2\). Its square is unipotent. Normalize the resulting positive translation length by a real diagonal change of period/developing coordinates; this preserves the expression (1). Pullback of a continuous plurisubharmonic potential is continuous and plurisubharmonic, so the pulled-back current has finite local trace. The argument above gives zero restriction on \(\{t=0\}\), and this descends because the restriction of the covering map to that divisor is the identity in \(w\).

Finite trace is what excludes the essential affine obstruction and the Laurent poles. Continuous potentials identify the extension uniquely and make divisor restriction available. These hypotheses produce the strong conclusion \(P|_B=0\); they do not address a merely measurable degeneration locus or establish an analytic divisor in the original residual problem.
