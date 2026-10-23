# Sextic tangent generation from a square-zero base

Follow-up: [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md) replaces the local defect bound by a global section-count condition. It proves full weight-minus-five vanishing for arbitrary finite base schemes of length at most five under the stated Chern ceiling and $V\ge360$, including noncurvilinear defect-two cases. The theorem below retains its own smaller-section scope.

Date: 2026-10-23. Status: new full-section-ring generation theorem, pending separate mathematical review. A square-zero residual base ideal forces every weight-minus-five tangent class supported on sextic equations to be a linear multiple of a weight-minus-six class. The same conclusion holds when the total local annihilator-square intersection has dimension at most one. The proof uses varying global linear parameters and the domain property; neither follows from a single Artin reduction. In particular, the result covers a curvilinear base supported at smooth or cDV points, of any length allowed by the stated global hypotheses.

## Result

Retain the Calabi–Yau, birational finite-base, exact cubic quotient, and residual general-position hypotheses of [the sextic relation count](sextic-relation-count-and-single-base-tangent.md#result). In particular, write

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad
r=\dim R_1\ge5,\qquad
\beta=\operatorname{length}B>0,
$$

and suppose that the residual section $\Gamma\subset\mathbf P^{r-4}$ of three general linear sections is in linear general position and satisfies

$$
\operatorname{length}\Gamma\ge2(r-3)-1.
\tag{1}
$$

For such a general triple, write $Z=Z_{\mathrm{base}}\sqcup\Gamma$ for its finite complete intersection and $J_B=I_{B/Z}$. Assume that

$$
\left.J_B^2\right|_{Z_{\mathrm{base}}}=0
\tag{2}
$$

holds on a nonempty open set of choices of the three linear parameters. Let $R=P/I$ be a minimal weighted polynomial presentation. It has generator weights at most three and relation weights at most six. Set

$$
K_{-5}=\{\varphi\in T_R^1(-5):\varphi(I_{\le5})=0\},
\qquad
\delta_2=\dim(R_2/R_1^2).
$$

Then

$$
\boxed{K_{-5}=R_1\,T_R^1(-6).}
\tag{3}
$$

More precisely, every individual class in $K_{-5}$ is a single product $\ell\psi$, with $\ell\in R_1$ and $\psi\in T_R^1(-6)$. Combining this with the [square-zero-base top-tangent criterion](indecomposable-annihilator-top-tangent-vanishing.md#a-square-zero-base-corollary) gives

$$
\boxed{(\beta,\delta_2)\ne(1,1)\quad\Longrightarrow\quad K_{-5}=0.}
\tag{4}
$$

Thus (4) applies, in particular, to every base length $2\le\beta\le5$ satisfying (2). No independently established weight-minus-six vanishing is required for this conclusion. If such a vanishing is available in a wider numerical branch, (3) also handles the remaining pair $(\beta,\delta_2)=(1,1)$.

## An Artin image-rank lemma

Let $Q$ be a connected Artin Gorenstein algebra with socle $Q_5$, generated in weights at most three, and assume

$$
\dim Q_1\ge2,\qquad (\operatorname{ann}_Q Q_1)_1=0.
$$

Put

$$
C=Q_3/(Q_1Q_2),\qquad
U=(\operatorname{ann}_Q Q_1)_2,\qquad
h=\dim(U\cap Q_1^2).
\tag{5}
$$

As in the sextic-count proof, the socle pairing identifies $C\simeq U^*$, and the minimal sextic relation space is identified with $\operatorname{Sym}^2C$ by the products of minimal cubic generators. The latter assertion can also be read directly from that proof: the Tor cycle representing a cubic product $z_i z_j$ is $z_i[z_j]$, and its pairing with a dual Koszul cycle is the matrix entry $\operatorname{Tr}(z_i b_{z_j})$. These products pair perfectly with the symmetric matrices which constitute the entire dual sextic strand.

Let $C_0\subset C$ be the image of $(\operatorname{ann}_Q Q_1)_3$. Then

$$
\boxed{\dim(C/C_0)=h.}
\tag{6}
$$

Indeed, under $Q_3\simeq Q_2^*$, the subspace $(\operatorname{ann}_Q Q_1)_3$ is the annihilator of $Q_1^2$: one implication is immediate, and the reverse uses the perfect pairing $Q_4\otimes Q_1\to Q_5$. Restricting these functionals to $U$ has image precisely the annihilator of $U\cap Q_1^2$, proving (6).

Choose a basis of primitive cubics whose first $\dim C-h$ members have lifts $z_i$ with $z_iQ_1=0$. A degree-minus-five conormal map which vanishes on all relations of degree at most five satisfies

$$
x\,\varphi(z_i z_j)
=\varphi\bigl(x(z_i z_j)\bigr)
=\varphi\bigl(z_j(xz_i)\bigr)=0
\quad(x\in Q_1).
\tag{7}
$$

Here $xz_i$ is a relation of degree four. Since $\varphi(z_i z_j)\in Q_1$ and the linear annihilator is zero, that value must vanish. Thus the sextic value map factors through $\operatorname{Sym}^2(C/C_0)$, and its image in $Q_1$ has dimension at most

$$
\boxed{\frac{h(h+1)}2.}
\tag{8}
$$

In particular, $h\le1$ makes the image at most one-dimensional. This assertion does not say that the Artin tangent class is a multiple of an Artin weight-minus-six class; the [explicit Artin barrier](sextic-linear-tangent-artin-barrier.md) rules out that stronger inference.

## The geometric intersection has dimension at most one

Choose a general triple spanning $S\subset R_1$, and a quadratic section $\eta$ nonvanishing everywhere on $Z$. Put

$$
Q=R/(S,\eta),\qquad
F_i=\operatorname{im}\bigl(R_i\longrightarrow H^0(Z,iA)\bigr).
$$

The [residual general-position argument](sextic-relation-count-and-single-base-tangent.md#the-linear-annihilator-vanishes) gives the Artin hypotheses above. In addition, the multiplier description identifies $U$ with the image in $Q_2=F_2/\mathbf C\eta$ of

$$
W_B=H^0\bigl(Z,\operatorname{Ann}J_B\otimes\mathcal O_Z(2A)\bigr),
\qquad \dim W_B=\beta.
\tag{9}
$$

The subspace $W_B$ is supported on $Z_{\mathrm{base}}$ and lies in $F_2$ by trace orthogonality. Condition (2) says that every element of $F_1^2$ vanishes on $Z_{\mathrm{base}}$. Hence

$$
W_B\cap F_1^2=0.
$$

Moreover $\eta\notin W_B$, since $\eta$ is nonzero on the nonempty residual component. Passing from $F_2$ to $F_2/\mathbf C\eta$ can create an intersection between the images of $W_B$ and $F_1^2$ of dimension at most one. Therefore

$$
\boxed{h=\dim(U\cap Q_1^2)\le1.}
\tag{10}
$$

By (8), every induced sextic-only tangent map on this Artin reduction has image dimension at most one in $Q_1=R_1/S$.

## Vary the linear parameters before dividing

Fix $\varphi\in K_{-5}$, and let $W\subseteq R_1$ be the span of its values on the minimal sextic equations. Quotient its first-order deformation by the fixed lifts of the regular parameters $(S,\eta)$. This is flat and induces the conormal map on $Q$, as in the [direct parameter-quotient construction](indecomposable-annihilator-top-tangent-vanishing.md#injection-from-the-full-cone). Every relation of degree at most five remains fixed, including the parameter equations. The images of the original sextic relations in degree one are exactly the projections of their original values to $R_1/S$.

The dimension bound in (10) and (8) consequently gives

$$
\dim\operatorname{im}(W\longrightarrow R_1/S)\le1
\tag{11}
$$

for every $S$ in a nonempty open set of the Grassmannian of three-planes. Changing the basis of the sextic relation space or the quadratic parameter does not change this image-span assertion. For a general three-plane,

$$
\dim\operatorname{im}(W\longrightarrow R_1/S)
=\min(\dim W,r-3).
\tag{12}
$$

Since $r-3\ge2$, equations (11)–(12) imply $\dim W\le1$.

If $\varphi\ne0$, choose $0\ne\ell\in W$ and write its values as $\varphi(F_j)=c_j\ell$ on sextic generators, with $c_j\in\mathbf C$; its values on all lower generators are zero. Every polynomial syzygy among the generators yields

$$
\ell\sum_{\deg F_j=6}\overline a_j c_j=0
\quad\text{in }R.
\tag{13}
$$

The section ring of the integral normal $Y$ is a domain. Dividing by the nonzero $\ell$ shows that the assignment $F_j\mapsto c_j$ on sextics and zero on all lower equations respects every syzygy. It defines $\psi\in T_R^1(-6)$, and $\varphi=\ell\psi$. There are no ambient derivations in either weight because all polynomial variables have weight at most three. Conversely every linear multiple of a weight-minus-six class vanishes on all lower equations. This proves (3).

## A stronger quadratic-defect case

The same argument gives a direct vanishing when $\delta_2>\beta$. Since $W_B\cap F_1^2=0$, the subspace $F_1^2+W_B$ is then proper in $F_2$. Choose the quadratic parameter $\eta$ outside it and nonvanishing everywhere on $Z$. These are compatible nonempty open conditions. Now $U\cap Q_1^2=0$, so the Artin image in (8) is zero. Varying $S$ makes every original sextic value zero, without any appeal to a separate top-tangent theorem.

One also has

$$
\boxed{\delta_2\ge\beta,\qquad
\delta_2=\beta\Longrightarrow J_B|_{Z_{\mathrm{base}}}=0.}
\tag{14}
$$

For the second claim, equality makes $F_2=F_1^2\oplus W_B$. An everywhere nonvanishing $\eta\in F_2$ therefore restricts on $Z_{\mathrm{base}}$ to a section of $\operatorname{Ann}J_B\otimes\mathcal O_Z(2A)$, because its $F_1^2$ part vanishes there. Thus $\eta J_B=0$, and invertibility of $\eta$ gives $J_B=0$. In particular, any genuinely thicker parameter component forces the direct-vanishing case $\delta_2>\beta$.

## A local-defect extension

There is a useful sufficient condition beyond (2). Retain the same global hypotheses, and for a general linear parameter triple let $D_p$ be each local Artin Gorenstein factor of $Z_{\mathrm{base}}$, with residual base ideal $J_p\subset D_p$. Define

$$
\epsilon=\sum_{p\in\operatorname{Supp}B}
\dim_{\mathbf C}\bigl(\operatorname{Ann}_{D_p}(J_p)\cap J_p^2\bigr).
\tag{15}
$$

If $\epsilon\le1$ for a nonempty open set of triples, then

$$
\boxed{K_{-5}=R_1T_R^1(-6),\qquad
\beta\ge2\Longrightarrow K_{-5}=0.}
\tag{16}
$$

To prove this, put $t=\dim(W_B\cap F_1^2)$. Restriction to the local base factors embeds this intersection into the direct sum in (15), so $t\le\epsilon$. If every $J_p$ is zero, then $t=0$ and passage modulo $\eta$ gives $h\le1$ as before. Otherwise choose a factor with $J_p\ne0$. Its annihilator is contained in the maximal ideal of $D_p$, since an annihilating unit would force $J_p=0$. Both $W_B$ and $F_1^2$ therefore restrict into that maximal ideal, the latter through $J_p^2$. An invertible quadratic parameter cannot belong to their sum. Hence in this case

$$
\eta\notin W_B+F_1^2,
\qquad h=\dim(U\cap Q_1^2)=t\le\epsilon\le1.
\tag{17}
$$

The Artin image-rank lemma and the varying-parameter argument prove the first assertion in (16). For $\beta\ge2$, one also has $\dim U=\beta>h$, so $U\not\subseteq Q_1^2$. The primitive-annihilator theorem gives $T_R^1(-6)=0$, proving the second assertion. No condition $J_p^3=0$ is needed for this extension.

In particular, one local factor with a one-dimensional nonzero intersection in (15), together with square-zero residual ideals at every other factor, is allowed. In total base length at most five there can be at most one noncurvilinear local component, because a noncurvilinear finite local algebra has length at least three. A uniform bound of one for its local intersection would therefore suffice; such a bound is not assumed without a separate local argument.

There is also a quantitative residue when $\epsilon\le2$. In this case $h\le2$: use (17) if a nonzero residual ideal occurs, and the original bound $h\le1$ otherwise. Equations (8) and (12) show that, provided $r\ge7$, every $\varphi\in K_{-5}$ satisfies

$$
\boxed{\dim_{\mathbf C}\operatorname{span}\{\varphi(F):F\in I_6\}\le3.}
\tag{18}
$$

This bounds the number of independent linear sextic values. It does not make them proportional and therefore does not imply generation by weight-minus-six classes.

The [local length-three theorem](cdv-length-five-annihilator-intersection.md#the-valid-length-three-bound) proves a bound of one for every noncurvilinear local quotient of length three at a smooth or multiplicity-two hypersurface point. Together with curvilinear components, such a component satisfies the criterion (16). The same local note constructs an [isolated cDV length-five quotient](cdv-length-five-annihilator-intersection.md#the-local-result) with $\epsilon=2$ for general parameters. If that local pattern occurs in the global setup, (18) applies; the local construction does not establish that all three global values occur, or even that a nonzero global tangent exists.

## Geometric scope

The [local parameter-thickening theorem](curvilinear-base-parameter-square-zero.md#application-to-the-mixed-artin-reduction) proves (2) for a curvilinear finite base supported at smooth or multiplicity-two hypersurface points. Thus (3)–(4) apply to a curvilinear base on a cDV ample model whenever the global residual hypotheses and (1) hold. The conclusion retains the actual full-cone tangent group and uses all its syzygies.

This closes the sextic-only weight-minus-five question in that scope, including curvilinear base lengths two through five. The local-defect extension also applies when (15) is at most one, even if a residual ideal is not square-zero. An arbitrary noncurvilinear base has not been shown to satisfy either sufficient hypothesis. Nor does the present theorem control weight-minus-five classes which take a nonzero constant value on a quintic equation; those belong to the separate extension and Hilbert-series analysis.
