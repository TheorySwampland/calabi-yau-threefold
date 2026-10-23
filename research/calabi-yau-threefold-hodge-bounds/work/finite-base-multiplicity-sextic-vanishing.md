# Sextic tangent vanishing from finite-base multiplicity

Date: 2026-10-23. Status: new full-section-ring argument, pending separate mathematical review. Many independent linear sections give a stronger annihilator test than the dimension of the quadratic-product defect. This eliminates weight minus five for every finite base of length at most five in the stated high-volume branch, including the retained noncurvilinear cDV defect-two pattern. The proof restricts actual deformations to Artin reductions and never lifts an arbitrary Artin tangent.

## Result

Retain the Calabi–Yau and birational finite-base hypotheses of [quadratic freeness](birational-finite-base-quadratic-freeness.md#result). Put

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad
r=\dim R_1,\qquad a=r-3,\qquad
\beta=\operatorname{length}B>0.
$$

For the complete local base ideal $I_p$, let $\beta_p=\operatorname{length}(\mathcal O_{Y,p}/I_p)$, and define

$$
e_B=\sum_{p\in B}e(I_p,\mathcal O_{Y,p}),
\qquad M=e_B-\beta.
\tag{1}
$$

Assume that the residual section $\Gamma\subset\mathbf P^{a-1}$ of three general linear sections is in linear general position and has length

$$
d\ge2a-1,\qquad a\ge M+2.
\tag{2}
$$

For a minimal weighted polynomial presentation $R=P/I$, write

$$
K_{-5}=\{\varphi\in T_R^1(-5):\varphi(I_{\le5})=0\}.
$$

Then

$$
\boxed{
M>0\ \Longrightarrow\ K_{-5}=0,\qquad
M=0\ \Longrightarrow\ K_{-5}=R_1T_R^1(-6).
}
\tag{3}
$$

For the canonical ample model of a smooth strict Calabi–Yau threefold, suppose also that every base point is smooth or cDV and that

$$
1\le\beta\le5,\qquad V=H^3\ge360,\qquad
0\le c=c_2(X)H\le2V+24.
\tag{4}
$$

Then (2) holds, and the [cyclotomic restriction](highest-cone-weight-cyclotomic-restriction.md) gives

$$
\boxed{T_R^1(-m)=0\quad\text{for every }m\ge5.}
\tag{5}
$$

The finite-base and birationality assumptions remain part of (5). No reducedness, curvilinearity, or square-zero hypothesis on $B$ is used. In particular, the threshold covers the existing actual-minimum branch $V\ge730$.

## The mixed reduction and its trace

Choose three sufficiently general linear parameters $s_1,s_2,s_3$, with complete intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$. Their local ideals are general reductions of the $I_p$. Since $Y$ is Cohen–Macaulay,

$$
\operatorname{length}Z_{\mathrm{base}}=e_B,\qquad
J_B=I_{B/Z_{\mathrm{base}}},\qquad
\operatorname{length}J_B=M.
\tag{6}
$$

These lengths are constant on a nonempty open set of parameter triples. Choose a quadratic parameter $\eta$ nonvanishing on all of $Z$, and set $Q=R/(s_1,s_2,s_3,\eta)$. With $F_n=\operatorname{im}(R_n\to H^0(Z,nA))$, the established complete-intersection calculation gives

$$
Q_1=F_1,\quad Q_2=F_2/\mathbf C\eta,\quad
F_3=\ker\!\left[\operatorname{Tr}:H^0(Z,3A)\to\mathbf C\right],
\tag{7}
$$

$$
Q_3=F_3/(\eta F_1),\quad
Q_4=H^0(Z,4A)/(\eta F_2),\quad
C:=Q_3/(Q_1Q_2)\simeq H^0(B,3A).
\tag{8}
$$

Here $\omega_Z\simeq\mathcal O_Z(3A)$, and the last identification is the exact cubic quotient; its degree requirement follows from (2).

## A nonzero linear value has at most one annihilator

For $0\ne v\in Q_1=F_1$, linear general position leaves at least $a$ points of $\Gamma$ where $v$ is nonzero. Evaluation of $F_1$ on any chosen $a$ such points is an isomorphism. Thus multiplication $F_1\xrightarrow{\cdot v}F_2$ has rank $a$. Quotienting by $\mathbf C\eta$ lowers rank by at most one, so

$$
\boxed{\dim\{x\in Q_1:xv=0\text{ in }Q_2\}\le1
\quad(0\ne v\in Q_1).}
\tag{9}
$$

If a cubic $z\in Q_3$ has at least two independent annihilators in $Q_1$, then every sextic-supported degree-minus-five conormal map $\psi$ on $Q$ satisfies

$$
x\,\psi(zw)=\psi\bigl(w(xz)\bigr)=0
\quad\text{when }xz=0\text{ in }Q_4.
\tag{10}
$$

Indeed $xz$ is a quartic relation and $\psi$ is zero on all relations of weight at most five. Since $\psi(zw)\in Q_1$, equation (9) forces $\psi(zw)=0$ for every primitive cubic $w$. Products of primitive cubics span the minimal sextic relation space by [the canonical sextic identification](square-zero-base-sextic-tangent-generation.md#an-artin-image-rank-lemma).

## Base-supported cubic lifts

Suppose $M>0$. Some local $J_p$ is a nonzero ideal in an Artin local Gorenstein ring, so contains its socle. The Gorenstein trace is nonzero on that socle. Every prescribed element of $H^0(B,3A)$ can therefore be lifted to $Z_{\mathrm{base}}$, extended by zero on $\Gamma$, and corrected by an element of $H^0(J_B(3A))$ to have total trace zero. This correction preserves its restriction to $B$. By (7), the resulting $z\in F_3$ is a base-supported lift of the prescribed primitive cubic.

Multiplication by $z$ factors through

$$
F_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))
\xrightarrow{\cdot z}H^0(Z,4A)\longrightarrow Q_4.
\tag{11}
$$

The middle source has dimension $M$, since every linear section vanishes on $B$. Hence $z$ has at least $a-M\ge2$ independent annihilators in $Q_1$. Equation (10) eliminates every sextic value of $\psi$.

If $M=0$, then $Z_{\mathrm{base}}=B$ and $F_1$ vanishes there. The base-supported trace-zero cubics form a codimension-one subspace of $H^0(B,3A)$, and all these lifts are annihilated by $Q_1$. Equation (10) kills their rows and columns. Thus a sextic-supported tangent on $Q$ has value-span at most one.

## Actual section-ring tangents and the domain

An actual class $\varphi\in K_{-5}$ restricts along the lifted regular parameters to a flat deformation of $Q$. Their weights are one and two, so their degree-minus-five conormal values are zero. The induced class is therefore zero on all relations of $Q$ of weight at most five. There are no ambient derivations of weight minus five, because all algebra generators have weights at most three.

When $M>0$, every linear value of $\varphi$ on a sextic lies in $\langle s_1,s_2,s_3\rangle\subset R_1$. This holds on a nonempty open set of parameter triples, whose spans have zero intersection. All values vanish, and the relation bound of six gives $\varphi=0$.

When $M=0$, the actual sextic-value image projects to dimension at most one modulo every general three-dimensional parameter span. Since $r-3=a\ge2$, generic projection would preserve dimension at least two for any fixed image of dimension at least two. Hence the actual values have a common linear factor: $\varphi(F_i)=\lambda_i\ell$ on the sextics, and zero on lower equations. Every syzygy gives $\ell\sum_i\overline b_i\lambda_i=0$ in the domain $R$. If $\ell\ne0$, division shows that $F_i\mapsto\lambda_i$ defines a degree-minus-six conormal map. This proves (3). No arbitrary Artin class has been lifted.

## Uniform multiplicity and volume

[Lech's inequality, Theorem 1 in Ma–Smirnov, *Uniform Lech's inequality*, p. 1](https://arxiv.org/pdf/2203.06739#page=1), gives

$$
e(I_p)\le3!\,e(\mathcal O_{Y,p})\,
\operatorname{length}(\mathcal O_{Y,p}/I_p).
$$

At a smooth or cDV point the local multiplicity is at most two. Therefore

$$
\boxed{e_B\le12\beta,\qquad M\le11\beta.}
\tag{12}
$$

For $\beta\le5$, this gives $e_B\le60$ and $M\le55$, so $r\ge60$ ensures $a\ge M+2$. In the Calabi–Yau setting of (4),

$$
\frac V6\le r=\frac{2V+c}{12}\le\frac V3+2.
\tag{13}
$$

Thus $V\ge360$ gives $r\ge60$. Moreover

$$
d=V-e_B\ge V-60\ge\frac{2V}{3}-3
\ge2r-7=2a-1.
\tag{14}
$$

The general residual section is in linear general position over $\mathbf C$, as in the quadratic-freeness theorem. This verifies (2). The cyclotomic theorem excludes $T_R^1(-6)$ and all constant quintic components under the Chern ceiling; (3) removes the remaining weight-minus-five part. Together with the full cutoff in weights at most minus seven, this proves (5).

## Scope of the defect-two local pattern

The [isolated cDV length-five pattern](cdv-length-five-annihilator-intersection.md) still has a two-dimensional annihilator-square intersection, and its [stationary binary quotient](sextic-tangent-fixed-radical-and-stationary-base.md) still prevents parameter rotation alone from finishing the argument. Its parameter length is fifteen, so $M=10$. The present proof instead applies once $r\ge15$ and the residual condition (2) holds: the available linear annihilators outnumber those permitted for a nonzero linear tangent value. The local pattern is retained while its obstruction to the earlier global argument is removed.

The proof does not produce a nonzero lower-weight tangent or solve its obstruction equation. The weight-minus-four primary quadratic remains a separate question.
