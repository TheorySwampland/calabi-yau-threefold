# Null-twisted foliation patterns

Research date: 2026-10-16. Status: new deductions from the completed null-prime elimination and finite-section theorem, pending separate independent review. The principal new constraint is rational independence of the twists of two independent one-forms. The analogous two-form argument produces a flat partial connection, with an explicit remaining extension obstruction.

## Setting and inputs

Use the endpoint of [Null-prime wall elimination](null-prime-wall-elimination.md#a-finite-total-of-twisted-differential-sections), with notation

$$
g:X\longrightarrow Y,\qquad L=g^*D,\qquad
\Gamma=\{B\in\operatorname{Pic}(Y):D^2B=0\}.
$$

Thus $Y$ is a projective $\mathbf Q$-factorial canonical threefold, $K_Y\sim0$, $X$ is a smooth simply connected strict Calabi–Yau threefold, $g$ is crepant, and $D$ is nef with $\nu(D)=2$. No prime divisor on $Y$ has zero $D^2$-degree. Write

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,
\qquad W=\mathbf RD+R.
$$

For $p=1,2$, let

$$
S_p=\bigoplus_{B\in\Gamma}
H^0\bigl(X,\Omega_X^p\otimes\mathcal O_X(g^*B)\bigr),
\qquad n_p=\dim S_p.
$$

The cited endpoint theorem supplies

$$
n_1\le2,\qquad n_2\le2,\qquad n_1+n_2\le3,
\tag{1}
$$

and identifies each $n_p$ with the dimension of the generic span of its homogeneous sections. One-forms and two-forms pair to zero under exterior product. We use these statements as completed inputs.

The group $\operatorname{Pic}(Y)$ embeds into the torsion-free group $\operatorname{Pic}(X)$, and numerical equivalence is injective on it. Every nontrivial $B\in\Gamma$ satisfies

$$
H^0(Y,\mathcal O_Y(B))=0.
\tag{2}
$$

Indeed, any divisor of a nonzero section would be effective and $D^2$-null, hence zero, trivializing $B$. The degree-zero summands of $S_1$ and $S_2$ vanish because $X$ is strict Calabi–Yau.

## Location of the twists and absence of divisorial zeros

Every occupied form degree $B\in\Gamma$ is nonzero and pseudoeffective on $Y$. To see this, let $E$ be the divisorial zero part of a nonzero section of $\Omega_X^p(g^*B)$. Saturation gives

$$
\mathcal O_X(E-g^*B)\lhook\joinrel\longrightarrow\Omega_X^p.
$$

Generic semipositivity, in the form already used by the null-twist module theorem, makes the determinant $g^*B-E$ of the torsion-free quotient pseudoeffective. Pairing with $L^2$ gives

$$
0\le L^2(g^*B-E)=-L^2E\le0.
$$

Thus every prime in $E$ is $g$-exceptional. Pushing forward the pseudoeffective class $g^*B-E$ shows that $B$ is pseudoeffective. In particular the induced form on $Y_{\mathrm{reg}}$ has no divisorial zero. This applies also to every nonzero wedge used below.

The [closed divisor null-face theorem](closed-divisor-null-face.md) now gives

$$
B\in\mathcal F_D\subseteq W.
\tag{3}
$$

Writing $B=\beta D+M$ with $M\in R$, one has $\beta>0$. Indeed, the accepted strict positivity of $DH$ on nonzero pseudoeffective divisor classes gives $DHB>0$ for an ample $H$, whereas $DHB=\beta D^2H$.

## Integrability and the complete numerical pattern list

Let $\alpha$ be a nonzero one-form of degree $B$. On $Y_{\mathrm{reg}}$, choose a local frame of $\mathcal O_Y(B)$ and write its coefficient form as $\omega$. Under a change $\omega\mapsto u\omega$, the expression $\omega\wedge d\omega$ changes by $u^2$. It therefore defines a section of

$$
K_{Y_{\mathrm{reg}}}\otimes\mathcal O_Y(2B).
$$

It extends across the singular set as a scalar section of $\mathcal O_Y(2B)$, and is zero by (2). Hence every such one-form defines an integrable codimension-one foliation. Its normal determinant on $Y$ is $\mathcal O_Y(B)$; equivalently its canonical divisor class is $B$, since $K_Y\sim0$ and the form has no divisorial zero.

A two-form of degree $C$, identified with a twisted vector field using a fixed volume form, defines a rank-one foliation. Its canonical divisor class is $C$ by the same absence of divisorial zeros. The annihilation pairing in (1) makes any one-form and any two-form define a nested pair of foliations at the generic point.

If $n_1=2$, two homogeneous basis sections are generically independent, so their wedge is a nonzero two-form. If their degrees are $B_1,B_2$, the wedge has degree $B_1+B_2$. Equation (1) forces $n_2=1$, and this wedge spans $S_2$.

If $n_2=2$, wedge the corresponding twisted vector fields. The volume form identifies the result with a nonzero one-form of degree $C_1+C_2$. Thus $n_1=1$, and this section spans $S_1$. Its integrability says exactly that the plane distribution spanned by the two vector fields is involutive.

Consequently the only possible dimension pairs are

$$
\boxed{(n_1,n_2)\in
\{(0,0),(1,0),(0,1),(1,1),(2,1),(1,2)\}.}
\tag{4}
$$

The foliation canonical classes here are downstairs classes. Upstairs saturation may subtract an exceptional zero divisor; the assertion does not remove such discrepancies.

## Two one-forms force independent twist classes

**Proposition.** If $n_1=2$, the degrees of its two homogeneous basis sections are linearly independent in $\operatorname{Pic}(Y)\otimes\mathbf Q$. In particular every occupied one-form degree contributes exactly one section, and

$$
n_1=2\quad\Longrightarrow\quad\dim R\ge1.
\tag{5}
$$

Suppose instead that two independent one-forms have rationally proportional degrees. Since $\operatorname{Pic}(Y)$ is a torsion-free lattice and the coefficient $\beta$ in (3) is positive, there are a nontrivial line bundle $P$ and positive integers $a,b$ such that their degrees are $aP,bP$.

On a trivializing open set for $P$ in $Y_{\mathrm{reg}}$, write the coefficient forms as $\alpha,\beta$. The individual Frobenius identities are

$$
\alpha\wedge d\alpha=0,
\qquad \beta\wedge d\beta=0.
\tag{6}
$$

There is also a weighted mixed identity. Under a common change of frame, with coefficient forms changing as $\alpha\mapsto u^a\alpha$ and $\beta\mapsto u^b\beta$, the expression

$$
\Xi=a\alpha\wedge d\beta+b\beta\wedge d\alpha
\tag{7}
$$

changes by $u^{a+b}$: the two derivative-of-$u$ terms cancel. It is therefore a global scalar section of $\mathcal O_Y((a+b)P)$, and (2) gives $\Xi=0$.

The wedge $\alpha\wedge\beta$ has no divisorial zero on $Y_{\mathrm{reg}}$. On its rank-two locus, complete $\alpha,\beta$ to a local coframe $\alpha,\beta,\gamma$. Equations (6) give

$$
d\alpha=p\alpha\wedge\beta+q\alpha\wedge\gamma,
\qquad
d\beta=r\alpha\wedge\beta+s\beta\wedge\gamma.
$$

Equation (7) gives $as=bq$. Consequently

$$
\eta=\frac rb\alpha-\frac pa\beta-\frac qa\gamma
\tag{8}
$$

satisfies

$$
d\alpha=a\eta\wedge\alpha,
\qquad d\beta=b\eta\wedge\beta.
\tag{9}
$$

The form $\eta$ is unique: the difference of two solutions wedges to zero with both independent one-forms and is therefore zero. It is thus independent of the auxiliary coframe, and is holomorphic on the rank-two locus. Hartogs extension fills its omitted codimension-at-least-two set inside the smooth variety $Y_{\mathrm{reg}}$.

Differentiating the frame change in (9) and using uniqueness gives

$$
\eta\longmapsto\eta+d\log u.
\tag{10}
$$

Thus the local operators $d-\eta$ define a holomorphic connection on $P|_{Y_{\mathrm{reg}}}$.

For every sufficiently divisible rational ample class $H$, take a smooth complete-intersection curve $C$ of two divisors in $|mH|$ that misses $\operatorname{Sing}Y$. The restricted line bundle $P|_C$ has a holomorphic connection and hence degree zero. For completeness, if $s$ is a nonzero meromorphic section, the meromorphic one-form $\nabla s/s$ has residue $\operatorname{ord}_x(s)$ at each zero or pole; the residue theorem gives $\deg P|_C=0$.

It follows that $PH^2=0$ for every rational ample $H$. Polarization and the Hodge-index form for an ample class give $P\equiv0$. Numerical injectivity of $\operatorname{Pic}(Y)$ then gives $P\simeq\mathcal O_Y$, a contradiction. This proves the proposition. Equation (5) follows from (3), because $W$ has dimension $1+\dim R$.

For example, if $R=0$, then $n_1\le1$ and the pair $(2,1)$ in (4) is excluded. No corresponding exclusion of $(1,2)$ is asserted.

## Proportional two-forms give a flat partial connection

The analogous operation on two-forms has a different outcome. Suppose $n_2=2$ and its two basis degrees are $aP,bP$ with $a,b>0$. Write their vector fields on a frame domain of $P$ as $v,w$, and use the fixed volume form $\Omega$ to define

$$
\mathcal L_v\Omega=d_v\Omega,
\qquad \mathcal L_w\Omega=d_w\Omega.
$$

The weighted expression

$$
Q=[v,w]-\frac ba d_vw+\frac ab d_wv
\tag{11}
$$

changes by $u^{a+b}$ under $v\mapsto u^av$, $w\mapsto u^bw$. The derivative terms cancel directly. It is a global twisted vector field of degree $(a+b)P$, or equivalently a two-form of that degree. Reflexive extension and the accepted extension theorem lift it to $X$.

The only occupied two-form degrees are $aP,bP$, whereas $(a+b)P$ differs from both. The total-dimension statement therefore forces

$$
Q=0.
\tag{12}
$$

Let $U\subset Y_{\mathrm{reg}}$ be the locus where $v,w$ are independent. Their involutive plane distribution $\mathcal F$ carries the partial connection on $P|_U$ whose local connection form is determined along $\mathcal F$ by

$$
\eta(v)=\frac{d_v}{a},\qquad
\eta(w)=\frac{d_w}{b}.
\tag{13}
$$

The transformation law is again (10), now restricted to $\mathcal F$. This partial connection is flat. Indeed, taking divergence of (12) gives

$$
a\,v(d_w)-b\,w(d_v)=(b-a)d_vd_w,
$$

which is precisely $d\eta(v,w)=0$ after using (12) and (13).

Unlike (8), equation (13) does not determine a full one-form: two extensions differ by a multiple of the annihilator

$$
\alpha=\iota_w\iota_v\Omega,
$$

whose twist is $(a+b)P$. On $U$ the obstruction to a global full connection extending (13) lies in

$$
H^1\bigl(U,\mathcal O_U(-(a+b)P)\bigr).
\tag{14}
$$

The available scalar mixed acyclicity concerns $mD+M$ for sufficiently large $m$ with fixed $M\in R$; it does not imply vanishing at the fixed degree in (14). Moreover, $U$ omits curves. Even vanishing of the corresponding $H^1$ on all of $Y$ would not by itself remove local-cohomology contributions supported on the omitted curves.

Thus (12) gives a new weighted bracket identity and a flat partial connection, but it does not rule out proportional two-form degrees, establish a global flat connection, or produce a rational first integral.

## Remaining gap

These arguments constrain every possible finite form pattern without a nonvanishing or abundance conclusion. A pseudoeffective twist in $W$ need not be nef. Foliation terminalization can also introduce exceptional discrepancy divisors, despite the absence of $D^2$-null prime divisors downstairs. Accordingly, the numerical-dimension-one foliation argument cannot be transferred to this setting merely from integrability. The proportional-two-form case isolates a concrete further target: control the connection-extension obstruction along the omitted curves.
