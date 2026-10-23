# Excluding a fixed quadratic value by varying the quadratic parameter

Date: 2026-10-23. Status: a new residual-evaluation lemma and its exact conditional application to full-ring sextic values, pending independent mathematical review. The quadratic value is fixed before the parameter varies. The statement is not a lower-rank bound for every element of one Artin reduction.

## The fixed-multiplier lemma

Let $\Gamma=\{p_1,\ldots,p_d\}$ be in linear general position in $\mathbf P^{a-1}$, and let

$$
V=H^0(\mathbf P^{a-1},\mathcal O(1))|_\Gamma\subset\mathbf C^d,
\qquad \dim V=a.
$$

Assume $d\ge2a+1$. Let $E\subset\mathbf C^d$ be a linear space of dimension at least $d-a$ containing a vector nonzero at every point. Fix

$$
0\ne x\in V,\qquad q\in(\mathbf C^*)^d.
\tag{1}
$$

Then a general everywhere-nonzero $\eta\in E$ satisfies

$$
\boxed{xq\notin\eta V.}
\tag{2}
$$

Products in these formulas are componentwise products of evaluations.

Put $w=xq$, and let $T\subset\Gamma$ be its zero set. Since $q$ is everywhere nonzero, $T$ is the zero set of $x$. Linear general position gives

$$
t:=|T|\le a-1,\qquad \dim V(-T)=a-t.
\tag{3}
$$

Consider an everywhere-nonzero $\eta$ such that $w=\eta g$ with $g\in V$. Necessarily $g$ has exactly the zero set $T$. Thus $g$ ranges over an open subset of the vector space $V(-T)$, of dimension $a-t$. Once $g$ is chosen, $\eta$ is determined at every point outside $T$ by

$$
\eta(p)=w(p)/g(p).
$$

At the $t$ points of $T$, its values are arbitrary nonzero scalars. Therefore the constructible locus of bad everywhere-nonzero multipliers in $\mathbf C^d$ has dimension at most

$$
(a-t)+t=a.
\tag{4}
$$

Its closure cannot contain $E$, because

$$
\dim E\ge d-a>a.
$$

The complement of that closure intersects the nonempty open subset of everywhere-nonzero elements of $E$. This proves (2).

The same argument allows any fixed nonzero $w\in\mathbf C^d$ whose zero set has size at most $a-1$. The factorization $w=xq$ is the form needed below.

## The available quadratic parameter space

Use the finite-base residual notation of [quadratic freeness](birational-finite-base-quadratic-freeness.md). For three general linear parameters spanning $S\subset R_1$, let

$$
Z=Z_{\mathrm{base}}\sqcup\Gamma,
\qquad
F_i=\operatorname{im}\bigl(R_i\to H^0(Z,iA)\bigr),
\qquad a=\dim F_1=r-3.
\tag{5}
$$

Residual evaluation identifies $F_1$ with the full linear evaluation space $V$ above. The finite complete-intersection trace pairing gives

$$
F_2=F_1^\perp.
\tag{6}
$$

After choosing trivializations on the reduced residual points, their trace weights are all nonzero. Any vector on $\Gamma$ trace-orthogonal to $V$, extended by zero on $Z_{\mathrm{base}}$, belongs to $F_2$. Consequently

$$
E:=\operatorname{im}(F_2\to H^0(\Gamma,2A))
\supseteq V^\perp,
\qquad \dim E\ge d-a.
\tag{7}
$$

The quadratic-freeness theorem supplies elements of $F_2$ nonvanishing everywhere on $Z$. Nonvanishing on this finite scheme is a nonempty open condition. Thus the complement furnished by the lemma can be chosen simultaneously with an everywhere-invertible quadratic parameter on the entire $Z$, not just on $\Gamma$.

For such a parameter, the mixed Artin reduction has

$$
Q_1=F_1,\qquad Q_2=F_2/\mathbf C\eta,
\qquad Q_3=F_3/(\eta F_1).
\tag{8}
$$

Fix $q\in F_2$ whose residual restriction is everywhere nonzero, and fix $0\ne x\in F_1$ independently of $\eta$. Equations (2) and (7) imply

$$
\boxed{x[q]\ne0\text{ in }Q_3\text{ for a general quadratic parameter }\eta.}
\tag{9}
$$

Indeed $x[q]=0$ would mean $xq\in\eta F_1$ inside $F_3$, and restriction to $\Gamma$ would contradict (2).

## A nonzero global quadratic value has unit residual restriction

Let $0\ne q_R\in R_2=H^0(Y,2A)$ be fixed. Its zero divisor is a proper closed subset of dimension two. The degree-one rational map is birational in the present setting. A general complementary codimension-three linear section of its image avoids the image of this divisor and the exceptional locus used in defining the residual reduced section. Therefore, for general $S$,

$$
\boxed{q_R|_\Gamma\text{ is nonzero at every residual point}.}
\tag{10}
$$

This is the step that uses an actual global section on the integral threefold. A quadratic representative chosen after an Artin reduction need not satisfy (10) when the linear parameters vary.

## Application to an actual sextic value

Let $\varphi\in T_R^1(-4)$ be a full-ring conormal homomorphism which vanishes on every relation of degree at most five. Its values on sextic equations are fixed elements of $R_2$.

Assume the following annihilator condition has been established from the actual reduced syzygies: for general $S$, there is a nonzero

$$
x_S\in F_1,
\tag{11}
$$

chosen independently of the quadratic parameter, which annihilates every induced sextic value in $Q_3$ for all general admissible $\eta$. Then, provided $d\ge2a+1$,

$$
\boxed{\varphi(I_6)=0.}
\tag{12}
$$

Suppose otherwise and fix one nonzero value $q_R=\varphi(F)$ of an original sextic relation. Choose $S$ satisfying the annihilator condition and (10), and then fix $x_S$. The image of the original value in $Q_2$ is the restriction of $q_R$ modulo $\mathbf C\eta$. It remains this fixed restriction as $\eta$ varies. Changes of minimal relation representatives add only lower relations, on which $\varphi$ is zero. The annihilator condition says $x_S[q_R]=0$ for all general $\eta$, contradicting (9). Thus every original sextic value is zero.

If the full ideal is generated through degree six, (12) and the assumed lower-degree vanishing imply $\varphi=0$. This conclusion uses only reduction of an existing full-ring tangent; no Artin tangent is lifted.

An available candidate for (11) is

$$
K_B=\ker\bigl(F_1\to H^0(Z_{\mathrm{base}},J_B\otimes A)\bigr).
\tag{13}
$$

If the target has dimension at most $M<a$, then $K_B\ne0$ and is independent of $\eta$. When base-supported cubic representatives and the vanished lower conormal values show that $K_B$ annihilates the sextic images, the application above applies. The implication from those reduced syzygies to the annihilator condition is a premise of this application, not a consequence of the evaluation lemma itself.

## Quantifier distinction

The known space $U=(\operatorname{ann}_Q Q_1)_2$ can remain nonzero in every mixed Artin reduction. This does not contradict (9): its representatives may depend on $S$ and $\eta$, whereas (9) fixes the global quadratic value and the linear multiplier before varying $\eta$.

Likewise, the lemma does not claim that every nonzero element of a fixed $Q_2$ has multiplication rank larger than $M$. The useful conclusion is that a fixed nonzero global value cannot be annihilated by a fixed nonzero residual linear form for every general quadratic parameter.
