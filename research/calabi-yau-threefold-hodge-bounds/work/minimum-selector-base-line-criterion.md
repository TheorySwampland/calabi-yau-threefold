# Degree-one curve criterion for a minimum selector

Date: 2026-10-25. Status: new relative adjoint-freeness and degree-one genus deductions, pending separate mathematical review. The relative Ein–Lazarsfeld theorem handles the null fibres of the actual ample-model contraction, including singular points downstairs. The free double and triple, together with the actual general Du Val section, make every degree-one curve rational or elliptic after normalization. No finiteness assumption on the degree-one base is used.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its integral nef-big minimum positive-volume movable selector. Write the actual full-ring contraction as

$$
h:X\longrightarrow Y,\qquad H=h^*A,
\qquad V=H^3\ge730,
\qquad r=h^0(X,H)=\frac{2V+c_2(X)H}{12},
\tag{1}
$$

where $Y$ is normal and projective and $A$ is ample Cartier. The [Cartier descent and positive-prime theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension) supplies this descent. The [all-Chern normal-section theorem](all-chern-canonical-section-normality.md#result) supplies an actual general normal Du Val member both upstairs and downstairs, without a Chern-ratio hypothesis.

Every integral curve $C\subset Y$ of $A$-degree one satisfies

$$
\boxed{g(C^\nu)\le1,}
\tag{2}
$$

where $C^\nu$ is its normalization. This conclusion applies whether or not $C$ lies in the base locus.

If, in addition,

$$
r\ge228,
\tag{3}
$$

then every point $x\in\operatorname{Bs}|A|$ lies on such a curve:

$$
\boxed{x\in C\subset Y,\qquad A\cdot C=1,
\qquad g(C^\nu)\le1.}
\tag{4}
$$

The point $x$ may be singular on $Y$. Since $c_2(X)H\ge0$, the sufficient volume threshold

$$
V\ge1368
\tag{5}
$$

implies both (1) and (3).

There is a stronger statement when a degree-one curve $C$ through a basepoint $x$ is not wholly contained in the base locus. If $B$ is the complete base scheme of $|A|$, then

$$
\boxed{
A|_C\simeq\mathcal O_C(x),\qquad
x\in C_{\mathrm{sm}},\qquad
p_a(C)\le1,\qquad
I_B\mathcal O_C=I_{x/C}.
}
\tag{6}
$$

For a curve wholly contained in the base, (2) is a normalization-genus bound; no arithmetic-genus bound on the possibly singular curve downstairs is asserted.

## Relative adjoint criterion

The needed primary result is [Ein–Lazarsfeld, *Global generation of pluricanonical and adjoint linear series on smooth projective threefolds*, §3.1 and Theorem 3.2(I), printed pp. 888–889](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Ein.Laz.PALS.pdf#page=14). Its hypotheses distinguish curves and surfaces whose images have positive dimension from those contracted by the birational morphism.

In its notation, let $h:X\to Y$ be a surjective birational morphism with $X$ smooth and projective and $Y$ normal and projective. Let $B_X$ be nef and big, with

$$
B_X=B_1+h^*B_0,\qquad
K_X+B_X=h^*L_0,
\tag{7}
$$

where $B_1$ and $B_0$ are nef line bundles on $X$ and $Y$, respectively, and $L_0$ is a line bundle on $Y$. Fix $x\in Y$ and positive rational numbers $\sigma_i$, with $\sigma_3>3$. The numerical hypotheses are

$$
\begin{aligned}
B_X^3&>\sigma_3^3,\\
B_X^2S&\ge\sigma_2^2
&&\text{if }\dim h(S)=2\text{ and }x\in h(S),\\
B_X\Gamma&>\sigma_1
&&\text{if }\dim h(\Gamma)=1\text{ and }x\in h(\Gamma),\\
B_0C_0&>\sigma_0
&&\text{for every integral }C_0\subset Y\text{ through }x.
\end{aligned}
\tag{8}
$$

Here $S$ ranges over prime surfaces and $\Gamma$ over integral curves upstairs. If

$$
\left(1-\frac3{\sigma_3}\right)\sigma_2\ge2,
\qquad
\left(1-\frac2{\sigma_2}-\frac3{\sigma_3}\right)\sigma_1\ge1,
\qquad
\left(1-\frac3{\sigma_3}\right)\sigma_0\ge1,
\tag{9}
$$

then $L_0$ is generated at $x$. Equivalently, the corresponding adjoint section upstairs is nonzero at every point of $h^{-1}(x)$. There is no smoothness assumption on $x\in Y$ in this part of the theorem.

Apply it with

$$
B_X=H,\qquad B_1=0,\qquad B_0=L_0=A,
\qquad
(\sigma_3,\sigma_2,\sigma_1,\sigma_0)
=\left(9,15,\frac{15}{8},\frac32\right).
\tag{10}
$$

The three left sides of (9) are $10,1,1$. Thus, if

$$
V>729,\qquad H^2S\ge225
\quad\text{for every prime }S\text{ with }\dim h(S)=2,
\tag{11}
$$

and every downstairs curve through $x$ has $A$-degree at least two, the theorem makes $|A|$ free at $x$. Indeed, for any curve $\Gamma$ in (8), projection formula gives

$$
H\Gamma
=\deg(\Gamma\longrightarrow h(\Gamma))\,A\cdot h(\Gamma)
\ge2>\frac{15}{8},
\tag{12}
$$

and the downstairs inequality is $AC_0\ge2>3/2$. No lower bound on the degree of a contracted curve is required.

For the actual minimum selector, the accepted [positive-prime degree bound](minimum-selector-positive-prime-degree.md#result) gives

$$
H^2S\ge r-3\ge225
\quad\text{whenever }H^2S>0.
\tag{13}
$$

The positive-degree condition is equivalent to $\dim h(S)=2$. Since $A$ is ample Cartier, every integral downstairs curve has positive integral degree. The contrapositive of (11)–(13) therefore proves the existence of a degree-one curve through every basepoint under (1) and (3). This proves the curve-existence assertion in (4), including over a nontrivial fibre and at a singular point of $Y$.

## The free double and triple

We record the cubic extension of the accepted [Reider argument for the free double](near-high-chern-quadratic-freeness.md#reider-gives-the-free-double), since the degree-one curve argument needs both powers and permits a positive-dimensional base.

Choose a general normal Du Val $S\in|H|$ and its minimal resolution $\rho:T\to S$. Put

$$
P=K_T=\rho^*(H|_S),\qquad P^2=V.
\tag{14}
$$

The divisor $P$ is nef. [Reider's base-point theorem](https://annals.math.princeton.edu/1988/127-2/p04), applied to $P$ or $2P$, says that a basepoint of the corresponding adjoint system requires an effective divisor $G$ with

$$
(LG,G^2)=(0,-1)\quad\text{or}\quad(1,0),
\qquad L=P\text{ or }2P.
\tag{15}
$$

For $L=P$, both cases contradict the parity of $G^2+PG$. For $L=2P$, the second case is impossible by integrality, while the first has $PG=0$ and again contradicts parity. The square hypotheses of the theorem hold because $V\ge730$. Consequently $|2K_T|$ and $|3K_T|$ are free.

Normality and the crepant pullback descend their complete section spaces to $S$. For $m=2,3$, nef-big vanishing in

$$
0\longrightarrow\mathcal O_X((m-1)H)
\longrightarrow\mathcal O_X(mH)
\longrightarrow\mathcal O_S(mK_S)\longrightarrow0
\tag{16}
$$

makes restriction on global sections surjective. It gives freeness along $S$; away from $S$, the $m$th power of its defining section is nonzero. Thus

$$
\boxed{|2H|,|3H|\text{ and }|2A|,|3A|\text{ are free}.}
\tag{17}
$$

The downstairs assertion follows from $h_*\mathcal O_X=\mathcal O_Y$ and $H=h^*A$: a downstairs basepoint would pull back to a basepoint upstairs. This proof does not use a finite degree-one base or low-degree generation of the full section ring.

## A curve contained in the base locus

Let $C\subset\operatorname{Bs}|A|$ be integral with $AC=1$. The accepted all-Chern theorem makes a general actual $D\in|A|$ a normal Du Val surface. It contains $C$. On its minimal resolution $\pi:T_D\to D$, the strict transform $C_D$ is integral and birational to $C$: a normal surface is regular at the generic point of every curve, and the resolution is an isomorphism there. Adjunction and crepancy give

$$
K_{T_D}=\pi^*(A|_D),\qquad
K_{T_D}^2=V,\qquad
K_{T_D}C_D=AC=1.
\tag{18}
$$

Hodge index, valid for the nef-big canonical class, yields

$$
C_D^2\le\frac{(K_{T_D}C_D)^2}{K_{T_D}^2}
=\frac1V<1.
\tag{19}
$$

Thus $C_D^2\le0$. The integer $C_D^2$ is odd, because adjunction reads

$$
2p_a(C_D)-2=C_D^2+1.
\tag{20}
$$

Hence $C_D^2\le-1$ and $p_a(C_D)\le1$. Normalization cannot increase arithmetic genus, so

$$
g(C^\nu)=g(C_D^\nu)\le p_a(C_D)\le1.
\tag{21}
$$

## Every degree-one curve has small normalization genus

Now let $C\subset Y$ be any integral curve with $AC=1$, and put

$$
\nu:\overline C\longrightarrow C,\qquad
L=\nu^*(A|_C),\qquad\deg L=1.
\tag{22}
$$

By (17), $2L$ and $3L$ are globally generated. Choose generating pencils in each; two general sections suffice because the curve has dimension one. They define finite maps of degrees two and three from $\overline C$ to $\mathbf P^1$. The joint map to $\mathbf P^1\times\mathbf P^1$ is birational onto its image: its function-field degree divides both two and three. That image has bidegree $(3,2)$ and arithmetic genus two. Consequently

$$
g(\overline C)\le2.
\tag{23}
$$

Suppose equality holds. Riemann–Roch and $h^0(2L)\ge2$ force

$$
2L\simeq K_{\overline C}.
\tag{24}
$$

If $h^0(L)>0$, its degree-one divisor gives $L\simeq\mathcal O_{\overline C}(p)$. But then $3L=K_{\overline C}+p$, and

$$
h^0(K_{\overline C}+p)=h^0(K_{\overline C})=2.
\tag{25}
$$

The natural inclusion of these two equal-dimensional section spaces makes $p$ a basepoint of $3L$, contrary to (17). Thus $h^0(L)=0$. Every global section of $A$ restricts to zero on $\overline C$, hence on the reduced integral curve $C$, so $C\subset\operatorname{Bs}|A|$. Equation (21) then contradicts genus two. This excludes the equality case in (23) and proves (2) for every degree-one curve.

The argument (18)–(25) only requires $V>1$, free $2A$ and $3A$, and a general normal Du Val $D\in|A|$ with $K_D=A|_D$ and $K_D^2=V$. The larger selector threshold in (1) is used to supply these hypotheses from the accepted source theorem.

## A curve meeting the base locus properly

Suppose $AC=1$, $C\not\subset B$, and $x\in C\cap B$. Some section of $A$ restricts nontrivially to $C$. Its zero scheme is an effective Cartier divisor of degree one containing $x$, so it is exactly the reduced point $x$. A one-dimensional local ring with a principal maximal ideal is regular; hence $x$ is a smooth point of $C$ and

$$
A|_C\simeq\mathcal O_C(x).
\tag{26}
$$

Every restricted global section vanishes at $x$, and the chosen section generates its ideal there. Therefore $I_B\mathcal O_C=I_{x/C}$, including the scheme structure.

Freeness of $2A$ and $3A$ supplies sections nonzero at $x$ of $\mathcal O_C(2x)$ and $\mathcal O_C(3x)$. Dividing by the canonical powers of the section of $\mathcal O_C(x)$ gives rational functions $f_2,f_3$ regular away from $x$, with exact pole orders two and three at $x$. For every $n\ge2$, monomials in $f_2,f_3$ give functions with distinct pole orders

$$
0,2,3,\ldots,n.
\tag{27}
$$

They are linearly independent, so $h^0(C,\mathcal O_C(nx))\ge n$. Since $x$ has positive degree, Riemann–Roch and Serre vanishing for large $n$ give

$$
n\le h^0(C,\mathcal O_C(nx))=n+1-p_a(C).
\tag{28}
$$

Thus $p_a(C)\le1$, proving all assertions in (6). The same pole-order argument gives $p_a(C)\le1$ for any nonbase degree-one curve by using the zero of a nonzero restricted section, even if the curve meets no global basepoint; the ideal assertion in (6) specifically uses $x\in B$.

## Limitation of the reduced Serre construction

Suppose a degree-one witness has a smooth integral lci representative $\Gamma\subset X$ with $H\Gamma=1$ and normalization genus at most one. Then

$$
H^0(\Gamma,\omega_\Gamma(-H))=0,
\tag{29}
$$

because its degree is $2g(\Gamma)-3<0$. Nef-big vanishing and Serre duality give $H^1(X,-H)=H^2(X,-H)=0$. Applying global Ext to the ideal sequence, and using codimension-two lci duality, gives

$$
\operatorname{Ext}^1_X(I_\Gamma(H),\mathcal O_X)
\simeq H^0(\Gamma,\omega_\Gamma(-H))=0.
\tag{30}
$$

Thus this reduced smooth curve cannot produce a nontrivial Hartshorne–Serre extension with determinant $H$. No claim is made here about a thickening or a different curve with an appropriate dualizing sheaf.

## Scope

The relative adjoint theorem forces a degree-one curve through every basepoint once $V>729$ and the positive prime-surface degree is at least $225$. On the actual selector, $r\ge228$ suffices. Every degree-one curve has rational or elliptic normalization; a nonbase curve through a basepoint has the stronger reduced-intersection and arithmetic-genus conclusion (6).

These statements do not make the degree-one curves move, produce a fibration, remove the base locus, or bound its multiplicity. The normalization-genus conclusion for a base curve does not control its arithmetic genus or its singularity defect downstairs. A further geometric mechanism is required to turn the curve through a basepoint into a contradiction to the nonfibred minimum-selector hypothesis.
