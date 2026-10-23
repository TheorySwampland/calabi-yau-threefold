# Cubic annihilators force quintic tangent values to vanish

Date: 2026-10-23. Status: new deduction for the actual section ring, pending separate mathematical review. A primitive cubic can be lifted to the parameter section with support on the finite base and one residual point. This gives enough linear annihilators to eliminate every quintic linear value of a weight-minus-four tangent class whose quartic constants vanish. The proof retains the sextic quadratic values throughout; it does not set their socle contributions to zero.

## Result

Retain the Calabi–Yau, birational finite-base, residual linear general position, and exact cubic quotient hypotheses of [the quintic relation count](quintic-relation-count-from-residual-position.md#result). Write

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad r=\dim R_1,
\qquad a=r-3,\qquad \beta=\operatorname{length}B>0.
$$

For three general linear parameters, let $Z=Z_{\mathrm{base}}\sqcup\Gamma$ be their finite complete intersection, let $J_B=I_{B/Z}$, and set

$$
M=\operatorname{length}(J_B|_{Z_{\mathrm{base}}})
=\operatorname{length}Z_{\mathrm{base}}-\beta.
$$

Assume

$$
\boxed{a\ge M+3,\qquad d=\operatorname{length}\Gamma\ge2a-1.}
\tag{1}
$$

If $\varphi\in T_R^1(-4)$ vanishes on all relations of degree at most four, then it also vanishes on all quintic relations:

$$
\boxed{\varphi(I_{\le4})=0\quad\Longrightarrow\quad
\varphi(I_{\le5})=0.}
\tag{2}
$$

Here $R=P/I$ is a minimal weighted polynomial presentation. Its generators have weights at most three, so there are no degree-minus-four ambient derivations and these conormal values are unambiguous. No reducedness, curvilinearity, or square-zero hypothesis is imposed on the finite base.

## Linear annihilators on the residual section

Choose a quadratic parameter $\eta$ nonvanishing everywhere on $Z$, and put $Q=R/(s_1,s_2,s_3,\eta)$. With $F_i$ denoting the image of restriction to $Z$, one has

$$
Q_1=F_1,qquad Q_2=F_2/\mathbf C\eta,qquad
Q_3=F_3/(\eta F_1),\qquad Q_4=H^0(Z,4A)/(\eta F_2).
$$

The ring $Q$ is Artin Gorenstein with socle degree five. For every $0\ne v\in F_1$, linear general position and (1) leave at least $a$ points of $\Gamma$ where $v$ is nonzero. Evaluation of $F_1$ at any such $a$ points is an isomorphism. Thus multiplication by $v$ from $F_1$ to $F_2$ has rank $a$, and quotienting the target by $\mathbf C\eta$ lowers its rank by at most one. Consequently

$$
\boxed{\dim(\operatorname{ann}_Q v)_1\le1
\quad\text{for every }0\ne v\in Q_1.}
\tag{3}
$$

This is stronger than the vanishing of the common linear annihilator.

## Add one residual point to the cubic support

Fix a point $p\in\Gamma$. Adjunction gives the trace map on $H^0(Z,3A)$, and the degree-three Koszul calculation identifies $F_3$ with its kernel. Let

$$
E=\left\{z\in H^0(Z,3A):
\operatorname{Supp}z\subset Z_{\mathrm{base}}\cup\{p\},
\operatorname{Tr}_Z z=0\right\}.
\tag{4}
$$

Restriction maps $E$ onto $H^0(B,3A)$: extend arbitrary data from $B$ to $Z_{\mathrm{base}}$, then use the single value at $p$ to cancel its trace. The exact cubic quotient therefore makes $E$ surject onto the primitive cubic space

$$
C=Q_3/(Q_1Q_2)\simeq H^0(B,3A).
$$

For every $z\in E$, multiplication $F_1\to Q_4$ factors through restriction to $J_B(A)$ on $Z_{\mathrm{base}}$ and the single value at $p$. Its rank is at most $M+1$. Hence

$$
\boxed{\dim(\operatorname{ann}_Q z)_1\ge a-M-1\ge2.}
\tag{5}
$$

There is also an element of $E$ whose multiplication by $Q_1$ is nonzero. To see this, choose $x\in F_1$ with $x(p)\ne0$. Write a section in $E$ as its arbitrary base part $u$ plus the uniquely determined value at $p$ which cancels the trace. Under the perfect socle pairing $Q_4\otimes Q_1\to Q_5$, multiplication by this section is detected by

$$
\operatorname{Tr}_Z\!\left(\frac{x^2z}{\eta}\right)
=\operatorname{Tr}_{Z_{\mathrm{base}}}\!\left[
\left(\frac{x^2}{\eta}-\frac{x(p)^2}{\eta(p)}\right)u\right].
\tag{6}
$$

On every local base factor, $x$ vanishes at its closed point, so $x^2/\eta$ is nilpotent. The parenthesized function in (6) is therefore a unit. Perfectness of the local trace pairing shows that (6) is nonzero for some $u$.

Choose a linear space of primitive lifts $Z_3\subset E$ mapping isomorphically onto $C$. It can be chosen to contain an element whose multiplication by $Q_1$ is nonzero: if such an element has zero primitive class, add a suitable multiple of it to one member of any primitive lift basis. Thus the lifts satisfy both

$$
\boxed{\dim(\operatorname{ann}_Q z)_1\ge2
\text{ for every }z\in Z_3,qquad
Z_3\not\subseteq(\operatorname{ann}_Q Q_1)_3.}
\tag{7}
$$

The lift space may be chosen after $\eta$; this causes no problem in proving the vanishing of the induced quintic values. The support bound (5) holds for every choice.

## Polarize the quintic product relations

Let $\phi$ be the induced degree-minus-four conormal map on $Q$. It vanishes on every relation of degree at most four, including the parameter equations. If $y\in Q_2$, $z\in Z_3$, and $yz=0$, then for every $x\in(\operatorname{ann}_Q z)_1$,

$$
x\phi(yz)=\phi\bigl(x(yz)\bigr)
=\phi\bigl(y(xz)\bigr)=0.
$$

The value $\phi(yz)$ lies in $Q_1$. Equations (3) and (7) force it to be zero.

Fix a nonzero socle element $s$, choose $z_0\in Z_3$ and $y_0\in Q_2$ with $y_0z_0=s$, and use polynomial lifts to represent $s$ by $h=y_0z_0$. Write $\langle y,z\rangle$ for the scalar with $yz=\langle y,z\rangle s$. Define the bilinear map

$$
L(y,z)=\phi\bigl(yz-\langle y,z\rangle h\bigr).
\tag{8}
$$

The preceding argument shows that $L(y,z)=0$ whenever $\langle y,z\rangle=0$. Therefore, for each fixed nonzero $z$,

$$
L(y,z)=\langle y,z\rangle\ell_z
\quad\text{for some }\ell_z\in Q_1.
\tag{9}
$$

Perfectness of $Q_2\otimes Q_3\to Q_5$ makes the functionals associated to two independent elements of $Z_3$ independent. Comparing (9) for their sum shows that their $\ell_z$ agree. The normalization $L(y_0,z_0)=0$ makes the common value zero. This argument also covers a one-dimensional $Z_3$ directly. Hence $\phi$ kills every relation in (8).

No value of a sextic relation $xh$ was discarded here. The argument first treats products with zero socle coefficient, then uses bilinearity and the chosen normalization.

## These relations span the minimal quintic space

Use the dual Koszul description from [the quintic relation theorem](quintic-relation-count-from-residual-position.md#the-remaining-pairing). After the scalar Euler boundary is removed, a dual quintic cycle has

$$
b_x=0,\qquad
b_y\in U=(\operatorname{ann}_Q Q_1)_2,\qquad
b_z\in W=(\operatorname{ann}_Q Q_1)_3,
\tag{10}
$$

with $yb_z=zb_y$ in the socle. Choose the primitive cubic generators from $Z_3$. The cycle represented by a relation in (8) pairs with this dual cycle as

$$
\operatorname{Tr}_Q\bigl(yb_z-\langle y,z\rangle y_0b_{z_0}\bigr).
$$

If this pairing vanishes for every $y\in Q_2$ and $z\in Z_3$, perfectness gives

$$
b_z=\kappa z\quad(z\in Z_3)
\tag{11}
$$

for one scalar $\kappa$. But some element of $Z_3$ is not annihilated by $Q_1$, by (7), whereas every $b_z$ is. Thus $\kappa=0$. The remaining symmetry equations and the perfect pairing of $U$ with the primitive cubic space then give $b_y=0$ as well. The annihilator of the relations (8) in the entire dual quintic space is zero, so they span that space modulo lower equations. Therefore every induced quintic value vanishes.

The original quintic values of $\varphi$ belong to $R_1$ and project to these zero values in $Q_1=R_1/S$, where $S=\langle s_1,s_2,s_3\rangle$. Varying the general three-plane $S$ forces each original value to be zero. This proves (2) in the full section ring, without lifting any Artin tangent class.

## A uniform numerical range

At a smooth or cDV threefold point, the local ring has dimension three and multiplicity at most two. Lech's inequality gives

$$
e(I_p)\le3!\,e(\mathcal O_{Y,p})\,operatorname{length}(\mathcal O_{Y,p}/I_p)
\le12\beta_p.
\tag{12}
$$

See [Ma–Smirnov, *Uniform Lech's inequality*, Theorem 1, p. 1](https://arxiv.org/pdf/2203.06739#page=1), which states the classical inequality for every primary ideal. General three-generator reductions have length $e(I_p)$ because these local rings are Cohen–Macaulay. For $\beta\le5$, this yields $\operatorname{length}Z_{\mathrm{base}}\le60$ and $M\le55$.

Suppose $V=H^3$, $0\le c=c_2(X)H\le2V+24$, and $r=V/6+c/12$. Then

$$
\boxed{V\ge366\Longrightarrow r\ge61,\quad
a\ge M+3,\quad d\ge V-60\ge2a-1.}
\tag{13}
$$

The required residual linear general position and exact cubic quotient remain hypotheses of the established birational finite-base branch. Under them, (13) covers the existing $V\ge730$ range.

This note eliminates the quintic linear values of a class with zero quartic constants. The remaining sextic quadratic values require the separate fixed-section argument; no vanishing of those values is asserted here merely from the quintic calculation.
