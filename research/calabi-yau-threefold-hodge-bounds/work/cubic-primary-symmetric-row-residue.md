# Symmetry of the cubic primary row residue

Date: 2026-10-25. Status: new exact syzygy and primary-obstruction identities, pending separate mathematical review. The primitive cubic-product part of the remaining degree-seven linear obstruction is symmetric in its two cubic arguments. Enlarging to the full common linear annihilator of suitably chosen supported cubic lifts makes those rows scalar. A single symmetric sextic equation correction removes them. Decomposable cubic-product syzygies and the other degree-seven values remain outside this note's conclusion.

## Setting and result

Use the Calabi–Yau, birational finite-base, exact cubic quotient, and residual-position setting of [degree-seven obstruction vanishing](finite-base-degree-seven-obstruction-vanishing.md). Fix a mixed regular-parameter quotient

$$
Q=R/(s_1,s_2,s_3,\eta),\qquad V=Q_1=F_1,
\qquad Q_2=F_2/\mathbf C\eta.
$$

Choose supported primitive cubic lifts $z_0,\ldots,z_{\beta-1}$ and their common linear annihilator $K\subset V$, as in the [supported-lift construction](finite-base-degree-eight-obstruction-vanishing.md#a-supported-cubic-and-a-decomposable-socle). Assume

$$
\dim K\ge2,\qquad xz_i=0\text{ in }Q_4\quad(x\in K),
\qquad d\ge2a-1,\quad a=\dim V\ge3.
\tag{1}
$$

The space $K$ vanishes at the fixed residual point $p$ used in that construction. The quadratic parameter is invertible there. Residual linear general position gives

$$
\dim(\operatorname{ann}_Q v)_1\le1
\qquad(0\ne v\in Q_1).
\tag{2}
$$

Fix a free relation module with equation weights at most six. For a relation $F$, write $[F]$ for a homogeneous expression in that module, and let $N_Q$ be first syzygies modulo equation Koszul syzygies. Choose the expressions for $R_{xi}=xz_i$ linearly in $x\in K$, and choose one expression for each symmetric sextic relation $F_{ij}=z_i z_j=F_{ji}$. Define

$$
V_{x;ij}=x[F_{ij}]-z_j[R_{xi}],
\qquad
f_{ij}(x)=h(V_{x;ij})\in Q_1,
\tag{3}
$$

where $h:N_Q\to Q$ has degree minus six. Then

$$
\boxed{
f_{ij}=f_{ji},\qquad
x'f_{ij}(x)=xf_{ij}(x')\text{ in }Q_2,
\qquad z_i f_{ij}(x)=z_j f_{ij}(x)=0\text{ in }Q_4.
}
\tag{4}
$$

The statement applies to any such syzygy map, including a representative of the primary obstruction of an actual weight-minus-three tangent. In this supported setting the middle equality also holds on $\Gamma$, so every $f_{ij}$ belongs to the rectangular multiplier space

$$
\mathcal H(K,V)
=\{f:K\to V:\ x'f(x)=xf(x')\text{ on }\Gamma\}.
\tag{5}
$$

Degree-minus-six relation-module coboundaries change these rows by

$$
f_{ij}(x)\longmapsto f_{ij}(x)+\lambda_{ij}x,
\qquad \lambda_{ij}=\lambda_{ji}\in\mathbf C.
\tag{6}
$$

Thus this part of the obstruction residue is a compatible symmetric family of multiplier rows modulo scalar inclusion. Under the usual multiplicity condition $a\ge M+3$, where $M=\operatorname{length}Z_{\mathrm{base}}-\beta$, the supported data can be chosen so that every primitive row is scalar on the full common annihilator. For a map with zero degree-six constants, one sextic cochain then removes all these primitive rows. The final section proves this stronger assertion; it is not a claim about arbitrary decomposable-cubic product rows.

## The rectangular identity

For $x,x'\in K$, the exact identity

$$
x'V_{x;ij}-xV_{x';ij}
=-z_j\bigl(x'[R_{xi}]-x[R_{x'i}]\bigr)
\tag{7}
$$

has a weight-five syzygy in parentheses. A degree-minus-six map kills it, proving the middle equality of (4).

Before quotienting by $\eta$, that equality has the form

$$
x'f_{ij}(x)-xf_{ij}(x')=c\eta\quad\text{in }F_2
$$

for a scalar $c$. Evaluating at $p$, where $x(p)=x'(p)=0$ and $\eta(p)\ne0$, gives $c=0$. Thus the equality holds on $Z$ and in particular on $\Gamma$, proving membership in (5). No extension of the row map from $K$ to all of $V$ is asserted.

## The antisymmetric row vanishes

Put

$$
S_{x;ij}=z_i[R_{xj}]-z_j[R_{xi}],
\qquad g_{ij}(x)=h(S_{x;ij})=f_{ij}(x)-f_{ji}(x).
\tag{8}
$$

Multiplying by the same $x$ gives an equation Koszul syzygy:

$$
xS_{x;ij}
=R_{xi}[R_{xj}]-R_{xj}[R_{xi}].
\tag{9}
$$

Hence $xg_{ij}(x)=0$ in $Q_2$. On the other hand,

$$
\begin{aligned}
x'S_{x;ij}-xS_{x';ij}
={}&z_i\bigl(x'[R_{xj}]-x[R_{x'j}]\bigr)\\
&-z_j\bigl(x'[R_{xi}]-x[R_{x'i}]\bigr).
\end{aligned}
\tag{10}
$$

Both parentheses are weight-five syzygies, so $x'g_{ij}(x)=xg_{ij}(x')$. Polarizing $xg_{ij}(x)=0$ gives the opposite equality $x'g_{ij}(x)+xg_{ij}(x')=0$. Characteristic zero therefore yields

$$
x'g_{ij}(x)=0\quad(x,x'\in K).
\tag{11}
$$

Every $g_{ij}(x)$ is linear. Equations (1)–(2) force it to be zero. This proves the symmetry in (4), without any primary-origin assumption on $h$ and without a scalar-multiplier conclusion.

There is a further equation Koszul identity:

$$
z_i V_{x;ij}
=R_{xi}[F_{ij}]-F_{ij}[R_{xi}].
\tag{12}
$$

It gives $z_i f_{ij}(x)=0$. Symmetry gives the identical assertion with $z_j$, completing (4).

## The explicit primary value

Let an actual weight-minus-three tangent in $\ker c_3$ restrict to a conormal map $\psi:I_Q/I_Q^2\to Q$. It vanishes on equations of weight at most three. Set

$$
A_i(x)=\psi(R_{xi})\in Q_1,
\qquad B_{ij}=\psi(F_{ij})\in Q_3,
\qquad B_{ij}=B_{ji}.
\tag{13}
$$

Take homogeneous polynomial lifts of these values. A linear value has no ambiguity. Changing a cubic lift $B_{ij}$ by an element of $I_{Q,3}$ does not affect the following formula because $\psi(I_{Q,3})=0$.

The first-order error of the syzygy in (3) is the quartic relation

$$
J_\psi(V_{x;ij})=xB_{ij}-z_jA_i(x)\in I_{Q,4}.
\tag{14}
$$

The [presentation calculation of the primary obstruction](cubic-primary-obstruction-constant-vanishing.md#the-second-order-calculation) gives the representative

$$
\boxed{
f^\psi_{ij}(x)
=-\psi\bigl(xB_{ij}-z_jA_i(x)\bigr).
}
\tag{15}
$$

An overall change of obstruction sign has no effect on the conclusions. This expression is quadratic in the tangent data after fixed linear choices of representatives. It is the composition of the quartic first-order error with the same quartic conormal map, rather than an arbitrary linear syzygy value.

Since $B_{ij}$ is symmetric, its apparent antisymmetric component is

$$
f^\psi_{ij}(x)-f^\psi_{ji}(x)
=-\Omega_\psi(x;i,j),\qquad
\Omega_\psi(x;i,j)
=\psi\bigl(z_iA_j(x)-z_jA_i(x)\bigr).
\tag{16}
$$

The polynomial inside $\psi$ is an actual quartic relation by first-order compatibility. The preceding syzygy argument proves $\Omega_\psi=0$.

There is also a direct conormal proof. Set $L_i(x,x')=x'A_i(x)-xA_i(x')\in I_{Q,2}$; these quadratic relations have zero $\psi$-value by degree. For $D_x=z_iA_j(x)-z_jA_i(x)$, the identities

$$
xD_x=R_{xi}A_j(x)-R_{xj}A_i(x),
\qquad
x'D_x-xD_{x'}=z_iL_j(x,x')-z_jL_i(x,x')
\tag{17}
$$

give $x\Omega_\psi(x)=0$ and $x'\Omega_\psi(x)=x\Omega_\psi(x')$ after applying $\psi$. Polarization and (2) give zero exactly as in (11). Thus no new antisymmetric quadratic condition survives the first-order conormal identities.

## Scalar correction

The minimal sextic equation space is canonically $\operatorname{Sym}^2 C$, with representatives $F_{ij}=z_i z_j$. A relation-module map of degree minus six is zero on quartics and takes symmetric constant values $\lambda_{ij}$ on these sextics. Its restriction to (3) is $\lambda_{ij}x$, proving (6). Conversely every such symmetric constant matrix occurs as a sextic equation correction.

The primary row class is also unchanged by ambient cubic translations. For $D_\lambda=\sum_i\lambda_i\partial_{z_i}$, replace $\psi$ by $\psi+D_\lambda$. Then

$$
A_i(x)\longmapsto A_i(x)+\lambda_i x,
\qquad
B_{ij}\longmapsto B_{ij}+\lambda_i z_j+\lambda_j z_i.
$$

Substitution in (15) gives

$$
f^{\psi+D_\lambda}_{ij}(x)-f^\psi_{ij}(x)
=-\bigl(D_\lambda B_{ij}+\lambda_i\lambda_j\bigr)x.
\tag{18}
$$

The coefficient is a scalar symmetric in $i,j$. Hence the class of (15) in $\mathcal H(K,V)/\mathbf C\,\operatorname{incl}$ depends only on the tangent class for the fixed parameter quotient and fixed supported cubic lifts. This does not assert independence of those geometric choices.

## Scalarity on the full common annihilator

Assume $a\ge M+3$, and retain a fixed general three-linear-parameter quotient and its residual section. Let

$$
L=\ker\!\left[V\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))\right],
\qquad \dim L\ge a-M\ge3.
\tag{19}
$$

Choose a residual point $p$ whose evaluation on $V$ is outside the dual span of the base-restriction map. This is possible: that span has dimension at most $M<a$, while the residual evaluation vectors span $V^*$. Equivalently, choose $\ell\in L$ with $\ell(p)\ne0$. This linear section vanishes identically on $Z_{\mathrm{base}}$.

Use supported trace-zero cubic lifts on $Z_{\mathrm{base}}\sqcup\{p\}$. They still surject onto the primitive cubic space $C$. Their evaluation at $p$ is not identically zero, because the Gorenstein trace on the base is nonzero and the value at $p$ corrects that trace. A primitive lift basis can therefore be chosen with $z_0(p)\ne0$: if a suitable lift has zero primitive class, add it to a basis lift. For every invertible quadratic parameter $\eta$, this same choice gives

$$
\operatorname{Tr}_Q(\ell^2z_0)\ne0,
\qquad
\operatorname{Tr}_Q(v\ell z_0)=c\,v(p)\quad(v\in V),
\qquad c\ne0.
\tag{20}
$$

Indeed, the socle trace is the complete-intersection trace after division by $\eta$. Since $\ell$ vanishes on the base, only the nonzero contribution at $p$ remains. Thus the same choices supply the decomposable socle representative and the required residual evaluation test.

Now enlarge the annihilator to

$$
\mathcal A=(\operatorname{ann}_Q C)_1
=\{x\in V:xz_i=0\text{ for every }i\}.
$$

It contains $K=L\cap\ker(\operatorname{ev}_p)$, so has dimension at least two. If $v\in\mathcal A$, then $vz_0=0$ and (20) gives $v(p)=0$. Hence

$$
\boxed{K\subseteq\mathcal A\subseteq\ker(\operatorname{ev}_p),
\qquad \dim\mathcal A\ge2.}
\tag{21}
$$

Choose the quartic expressions $[xz_i]$ linearly for all $x\in\mathcal A$, and define the rows (3) on this larger space. The preceding proofs apply without change. In particular, $f_{ij}$ is symmetric and satisfies the rectangular identity. For cubic vectors $u,v\in C$, write $f_{uv}$ bilinearly. Equation (12) gives $u f_{uv}(x)=0$. Polarizing in $u$ shows that the tensor

$$
T(u,v,w)=u f_{vw}(x)
$$

is antisymmetric in its first two variables and symmetric in its last two. These two symmetries force it to vanish in characteristic zero:

$$
T(u,v,w)=-T(v,u,w)=-T(v,w,u)
=T(w,v,u)=T(w,u,v)=-T(u,w,v)=-T(u,v,w).
\tag{22}
$$

Thus every cubic generator annihilates every value of every row, not only the two displayed arguments. Consequently

$$
\boxed{f_{ij}:\mathcal A\longrightarrow\mathcal A.}
\tag{23}
$$

Because all of $\mathcal A$ vanishes at $p$, its rectangular commutator in $Q_2$ has zero $\mathbf C\eta$ correction, by the evaluation argument following (7). Hence $f_{ij}\in\mathcal H(\mathcal A,V)$.

Every nonzero map in $\mathcal H(\mathcal A,V)$ is injective. If $0\ne x$ lies in its kernel, its commutator makes $x f(y)=0$ on $\Gamma$ for every $y\in\mathcal A$. Two nonzero linear sections cannot have product zero on all of $\Gamma$: each has at most $a-1$ zeros and $d\ge2a-1$. Thus every $f(y)$ is zero, a contradiction to the map being nonzero. This is the injectivity argument in [the rectangular multiplier calculation](quartic-multiplier-scroll-and-transition.md#dimension-of-the-rectangular-space).

Finally, regard $f_{ij}$ as an endomorphism of $\mathcal A$ using (23). Over $\mathbf C$ it has an eigenvalue $\lambda_{ij}$. The map $f_{ij}-\lambda_{ij}\operatorname{incl}$ belongs to $\mathcal H(\mathcal A,V)$ and has a nonzero kernel, so it is zero. Symmetry gives

$$
\boxed{f_{ij}(x)=\lambda_{ij}x\quad(x\in\mathcal A),
\qquad \lambda_{ij}=\lambda_{ji}.}
\tag{24}
$$

For the application to the remaining primary obstruction, let $h$ have zero degree-six constants, as supplied by [the primary constant calculation](cubic-primary-obstruction-constant-vanishing.md). Since the minimal sextic equation space is $\operatorname{Sym}^2 C$, choose one degree-minus-six relation-module cochain $\nu$ taking value $\lambda_{ij}$ on $F_{ij}$ and zero on lower equations. Equations (6) and (24) give

$$
\boxed{(h-\delta\nu)(V_{x;ij})=0
\quad(x\in\mathcal A,\ i,j).}
\tag{25}
$$

This is a simultaneous correction of all primitive cubic-product rows. It also preserves the zero degree-six constants, since relation-module coboundaries vanish on minimal degree-six syzygies.

The remaining question concerns arbitrary decomposable-cubic product syzygies and the other degree-seven representatives. This note does not remove those values or infer that the actual global primary obstruction vanishes. All arguments constrain a reduction of an actual full-ring class when used globally; no arbitrary Artin tangent or obstruction is lifted.
