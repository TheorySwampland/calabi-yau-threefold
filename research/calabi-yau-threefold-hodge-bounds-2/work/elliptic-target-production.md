# The actual elliptic torsor degree and the cubic fixed divisor

Date: 2026-10-28. Starting state: `54d1800`. Status: new quantitative control of the actual torsor and an actual cubic fixed-divisor obstruction, with proofs below and in the companion note, pending separate mathematical review. The bounds depend on the geometric genus of the jet surface; no absolute target or source Hodge bound is claimed.

## Actual canonical map

Retain the original field tower

$$
k=\mathbf C(t)\subset R\subset F=\mathbf C(X),
\qquad d=[F:R]\in\{3,4\},
\tag{1}
$$

where $X$ is the smooth strict Calabi–Yau source and $R$ is the actual rationally connected canonical-image field. The degree-two field is already in the inherited quadratic bounded sector. Assume that the geometric generic surface of $R/k$ has $p_g=q=0$ and Kodaira dimension one.

Resolve the actual generic canonical map over $k$:

$$
h:S\longrightarrow T,
\qquad
\pi:T\longrightarrow T_0,
\tag{2}
$$

where $S,T$ are smooth projective surfaces, $T_0$ is the smooth minimal target, and $h$ has degree $d$. Let

$$
p=p_g(S)\ge30,
\qquad v=\operatorname{vol}(K_S),
\qquad L=\nu^*\mathcal O_\Sigma(1),
\qquad \delta=L^2,
\tag{3}
$$

with $\nu:T\to\Sigma\subset\mathbf P^{p-1}_k$ the actual canonical-image resolution. Then $L$ is generated, nef and big, its complete system is birational, and

$$
h^0(T,L)=p,
\qquad K_S\sim h^*L+Z,
\qquad Z\ge0.
\tag{4}
$$

These are actual $k$-defined data. Completeness follows from the global adjoint residue identification in [jet-adjoint-section-field.md](jet-adjoint-section-field.md#the-exact-global-canonical-field). In particular, any additional section of $L$ would pull back, multiplied by the fixed canonical section, to an additional canonical section on $S$.

The inherited nonruled-image and BMY bounds give

$$
\boxed{2p-4\le\delta\le\frac vd\le\frac{9(p+1)}d.}
\tag{5}
$$

Let $T_0\to\mathbf P^1_k$ be the descended Iitaka fibration and let $G_0$ be a fibre divisor. Its base is $\mathbf P^1_k$ by zero irregularity and Tsen's theorem. Write

$$
G=\pi^*G_0,
\qquad a=L\cdot G.
\tag{6}
$$

The geometric generic fibre is elliptic. Over the actual field $K=k(u)=\mathbf C(t,u)$ it is a genus-one curve $E/K$, with $K(E)=R$; it need not have a rational point.

## Full torsor index from the actual polarization

**Theorem.** The index and period of $E$ satisfy

$$
\boxed{\operatorname{per}(E)\mid\operatorname{ind}(E)\mid a.}
\tag{7}
$$

Every geometric multiple-fibre multiplicity $m_i$ of $T_0\to\mathbf P^1$ also divides $a$. In particular their least common multiple divides $a$.

Define the Castelnuovo number by

$$
\delta-1=b(p-3)+\epsilon,
\qquad0\le\epsilon<p-3,
\qquad
\Pi(\delta,p-2)=\frac{b(b-1)}2(p-3)+b\epsilon,
$$

and put

$$
\Gamma(p,\delta)=2\Pi(\delta,p-2)-2-\delta.
\tag{8}
$$

Then

$$
\boxed{3\le a\le6\Gamma(p,\delta).}
\tag{9}
$$

The explicit residual bounds are

$$
\boxed{
\begin{array}{ll}
d=4:& a\le(9p+225)/2,\\[2pt]
d=3:& a\le18p+258.
\end{array}}
\tag{10}
$$

Two general sections on the actual genus-one curve produce a rational function $z\in R$ and an actual rational subfield

$$
\boxed{\mathbf C(t,u,z)\subset R,
\qquad[R:\mathbf C(t,u,z)]=a,
\qquad[F:\mathbf C(t,u,z)]=da.}
\tag{11}
$$

Thus this construction controls the arithmetic torsor index and preserves both $t$ and the intrinsic Iitaka coordinate $u$. It does not merely bound geometric multiple fibres after extending the ground field.

### Why the line bundle already descends

The line bundle $L$ in (3) is pulled back from the actual canonical image over $k$. Its restriction $L|_E$ is therefore a line bundle over $K$, of degree $a$. No separately chosen geometric polarization is introduced.

The birational map given by $L$ restricts birationally to the generic elliptic fibre. A degree-one or degree-two line bundle on an elliptic curve cannot give a birational map, so $a\ge3$. On a genus-one curve over $K$, a line bundle of positive degree $a$ has $a$ sections by Riemann–Roch. Since $a\ge3$, it is generated after geometric base change and hence over $K$. Two general $K$-sections have no common zero and give a degree-$a$ morphism $E\to\mathbf P^1_K$. This proves (11).

The zero divisor of a nonzero section is an actual effective $K$-zero-cycle of degree $a$, proving $\operatorname{ind}(E)\mid a$. The period divides the degree of every rational divisor class, proving (7). For a geometric multiple fibre $m_iG_{i,\mathrm{red}}$, the equality

$$
a=L\cdot\pi^*(m_iG_{i,\mathrm{red}})
$$

proves the simultaneous multiplicity divisibility. Resolving the target image does not lose that integrality.

## The sectional-genus bound

On the smooth minimal geometric target, the characteristic-zero canonical-bundle formula is

$$
K_{T_0}\equiv\alpha G_0,
\qquad
\alpha=-1+\sum_{i=1}^{r}\left(1-\frac1{m_i}\right)>0.
\tag{12}
$$

Here $\chi(\mathcal O_{T_0})=1$ and the base has genus zero. Kodaira's formula, including multiple fibres, is stated in [Song–Tian, *The Kähler–Ricci flow on surfaces of positive Kodaira dimension*, Theorem 2.2](https://www.maths.ed.ac.uk/~icheltso/cambridge/pdf/tian07.pdf). If there are two multiple fibres, the smallest positive value occurs for $(m_1,m_2)=(2,3)$ and equals $1/6$. If there are at least three, the value is at least $1/2$. Therefore

$$
\boxed{\alpha\ge1/6.}
\tag{13}
$$

Take a smooth general member $C\in|L|$ over the algebraic closure. Its image is an integral nondegenerate degree-$\delta$ curve in $\mathbf P^{p-2}$, and $C$ maps birationally to it. The classical Castelnuovo bound gives

$$
g(C)\le\Pi(\delta,p-2);
$$

see [Harris, *A bound on the geometric genus of projective varieties*, §1](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf). Adjunction consequently gives

$$
K_T\cdot L=2g(C)-2-\delta\le\Gamma(p,\delta).
\tag{14}
$$

Write $K_T=\pi^*K_{T_0}+E_\pi$, where $E_\pi$ is effective. Since $L$ is nef,

$$
\alpha a=\pi^*K_{T_0}\cdot L
\le K_T\cdot L.
\tag{15}
$$

Equations (13)–(15) prove (9). All target blowup contributions have a controlled sign; no identification of $L$ with a minimal canonical divisor is made.

For $d=4$, inequalities (5) and $p\ge30$ put the Castelnuovo quotient $b$ equal to two. Thus

$$
\Gamma=3\delta-6p+12
\le\frac34p+\frac{75}4,
$$

proving the first bound in (10). For $d=3$, $b$ is two or three, and

$$
\Gamma(p,\delta)=
\begin{cases}
3\delta-6p+12,&\delta\le3p-8,\\
5\delta-12p+28,&\delta\ge3p-8.
\end{cases}
\tag{16}
$$

The formulas agree at the boundary. Since $\delta\le3p+3$, both are at most $3p+43$. This proves the second bound in (10).

## A sharper excess parameter

In the quartic case, define the actual image-degree excess

$$
\eta=\delta-(2p-4).
$$

Then (9) becomes

$$
\boxed{\operatorname{ind}(E)\mid a,
\qquad a\le18\eta,
\qquad[F:\mathbf C(t,u,z)]\le72\eta.}
\tag{17}
$$

In particular $\eta\ge1$ in the properly elliptic case. The same estimate $a\le18\eta$ holds in the lower branch of (16) for a cubic map, giving source field degree at most $54\eta$ there.

The number $r$ of geometric multiple fibres is also controlled by this actual excess. From (12),

$$
\alpha\ge r/2-1,
\qquad
r\le2+\frac{2\Gamma(p,\delta)}a.
\tag{18}
$$

For $d=4$, this implies $r\le2+2\eta$ because $a\ge3$. Thus a bounded quartic excess would bound the full torsor index, every multiple-fibre order and their number. No uniform bound for $\eta$ is produced here.

Even a bounded index would not by itself bound the height of the Jacobian coefficients along $t$, the variation of the total torsor, or its branch support over a chosen total model. These remain separate target-production conditions.

## The cubic map has a forced divisorial defect

The companion [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md) proves a second statement for the actual cubic canonical map in (2)–(4). Its finite Stein algebra over the smooth target is locally free, even when the Stein normalization has isolated singularities. Canonical evaluation, followed by trace duality, produces effective target divisors $B,P$ and a line bundle $M$ such that

$$
\boxed{h_*Z=2B+P,\qquad P\ge B\ge0,}
\tag{19}
$$

$$
\boxed{2M\sim L+K_T-P,\qquad h^0(T,M)=0.}
\tag{20}
$$

The identities are established over the actual target field and retain all divisorial canonical fixed and resolution contributions. They do not require the isolated Stein singularities to be rational or Gorenstein.

For the elliptic fibre $G$, the obstruction is

$$
\boxed{P\cdot G\ge L\cdot G
\quad\text{or}\quad
(L-P)^2\le K_T^2-8\le-8.}
\tag{21}
$$

In particular $P\ne0$, and $L-P$ cannot be nef and big. Thus the actual cubic field cannot be represented by a finite flat canonical cover of a smooth properly elliptic target with no pushed canonical fixed divisor. The clean model is excluded; the original rational map survives only with the specific defect (19)–(21).

For orientation, the local mechanism is elementary. The rank-three trace algebra has an isotropic unit for the functional supplied by canonical evaluation. Its orthogonal quotient is a line. At a target discrete valuation ring, the symmetric pairing has matrix

$$
\begin{pmatrix}
0&0&a_0\\
0&b_0&c_0\\
a_0&c_0&d_0
\end{pmatrix},
\qquad\det=-a_0^2b_0.
$$

The determinant is the norm of the actual canonical fixed section, giving (19). The resulting line injects into the trace-free canonical sections; completeness forces their vanishing, giving (20). Riemann–Roch and Serre duality then give (21). The full proof and its precise sheaf extensions are in the companion note.

This addresses a real loss in passing to the target. It does not remove $Z$, bound $P$ absolutely, or assert that the jet construction has a basepoint-free complete canonical system. In particular, the clean-cover exclusion cannot be substituted for a proof that the remaining cubic field is absent.

## What the source construction supplies and what it does not

The original condition $K_X\simeq\mathcal O_X$ enters through the adjoint residue theorem: the actual global space of sections of the minimum selector restricts onto the **complete** canonical space of the resolved jet surface. This is what supplies (4), makes the polarization in (6) a line bundle over $k$, and allows the trace-free vanishing in (20). The argument does not replace that space by an arbitrary geometric linear series.

Noether's inequality still allows $p\le v/2+2$, with $v$ controlled only sublinearly by the original minimum volume. Thus the estimates (10) and (11) are quantitative but not absolute. For example, their coarse source-degree consequences are $da\le18p+450$ in degree four and $da\le54p+774$ in degree three. These are not improvements of the existing unrestricted sublinear map-degree construction; their added information is the compatibility with the intrinsic Iitaka base and the control of the actual arithmetic torsor.

An absolute bound or exclusion still needs a new source constraint on the image excess, the cubic fixed divisor, or the variation of the total elliptic torsor. The established Enriques target theorem is not repeated or extended by analogy. The properly elliptic target-production problem and the unrestricted Hodge-bound proposition remain unresolved.
