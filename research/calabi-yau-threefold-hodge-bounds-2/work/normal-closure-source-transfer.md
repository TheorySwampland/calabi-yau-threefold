# An actual source class from the normal closure

Date: 2026-10-28. Starting state: `f2a94a1`. Status: constructive source transfer with an explicit finite-MMP compatibility factor, pending separate mathematical review. An integral movable-big divisor is produced on the original smooth Calabi–Yau source. Its complete volume is compared with the normal-closure canonical volume while retaining all exceptional conditions. No uniform lower bound for the compatibility factor is proved, so this does not yet give an absolute minimum-volume or Hodge bound.

## Result

Let $X$ be the original smooth strict projective Calabi–Yau threefold, $F=\mathbf C(X)$, and let $\mathscr L/F$ be a finite Galois extension with group $H$ and order $h$. Assume $\mathscr L$ is of general type, and set

$$
b=\frac{\operatorname{vol}(\mathscr L)}h.
\tag{1}
$$

The actual retained quartic normal closure has $h\le6$ and

$$
b<5740\mu(X)^{3/4}
\tag{2}
$$

by [ruled-height-repair.md](ruled-height-repair.md). The construction below uses this actual extension.

Fix a universal integer $m_3$ for which $|m_3K_Y|$ is birational on every projective canonical threefold with ample canonical class. This is the specialization of [Birkar, *Geometry of polarised varieties*, Theorem 1.1](https://arxiv.org/pdf/2006.11238#page=3) already used in [the integral-Weil extraction theorem](transition-denominator-repair.md), taking its integral Weil polarization to be $K_Y$.

**Theorem.** There are actual projective models and a generated Cartier divisor

$$
Z\xrightarrow{q}W\xrightarrow{g}X,
\qquad q\text{ finite of degree }h,
\qquad g\text{ birational},
\qquad D\in\operatorname{Pic}(W),
\tag{3}
$$

with the following properties.

* $Z$ is smooth with field $\mathscr L$, $W=Z/H$ is $\mathbf Q$-factorial klt, and $K_W$ is effective and exceptional over $X$.
* $D$ is generated, nef and big, its complete map is birational, and
  $$
  \boxed{D^3\le h^3m_3^3b.}
  \tag{4}
  $$
* Its pushforward $D_X=g_*D$ is an actual integral Cartier movable-big divisor on the original $X$, and $|D_X|$ is birational.

Choose a finite relative $K_W$-MMP over $X$, which ends in $X$, and define its compatibility number $\tau$ by (12) below. Then $0<\tau\le1$ and

$$
\boxed{
\mu(X)\le\operatorname{vol}_X(D_X)
\le(\tau^{-1}+hm_3)^3b.
}
\tag{5}
$$

The factor depending on $\tau$ is retained. In the actual quartic branch, (2) and (5) give

$$
\boxed{
\mu(X)\le5740^4(\tau^{-1}+hm_3)^{12}.
}
\tag{6}
$$

A uniform positive lower bound for $\tau$ would close this sector. More generally, $\tau\ge c\mu(X)^{-\alpha}$ with fixed $c>0$ and $\alpha<1/12$ would suffice. Such a bound has not been produced.

## Why the canonical quotient alone is insufficient

Let $Y_{\mathrm{can}}$ be the canonical model of $\mathscr L$. The group $H$ acts on it, and $Y_{\mathrm{can}}/H$ is birational to $X$. Its branch pair has ample log canonical divisor of volume $b$.

One cannot infer that the quotient's reflexive canonical ring has Kodaira dimension zero merely from this birationality. A noncanonical klt model can have pluricanonical sections which do not extend to a resolution. Nor is the pullback of an integral Weil polarization to a resolution automatically integral.

Construction (3) handles both points directly. Its quotient maps to the original smooth source, making its canonical divisor visibly exceptional and rigid. Products over the finite group descend an actual generated line bundle, with no implicit Cartier-index clearing. The remaining cost is measured when this quotient is contracted back to $X$.

## Equivariant resolution and the actual moving system

Take an $H$-equivariant smooth projective common resolution of $Y_{\mathrm{can}}$ and the normalization of $X$ in $\mathscr L$. Resolve the complete $m_3$-canonical base ideal equivariantly as well, and call the resulting smooth model $Z$.

It has an $H$-equivariant morphism to $X$, with $H$ acting trivially on $X$. Write its complete canonical system as

$$
|m_3K_Z|=|M|+F_{\mathrm{fix}},
\qquad F_{\mathrm{fix}}\ge0,
\tag{7}
$$

where $M$ is an integral generated Cartier divisor with birational complete map. The line bundle $\mathcal O_Z(M)$ has its natural $H$-linearization, since both the full canonical system and its fixed divisor are $H$-invariant.

The moving system belongs to the actual pluricanonical ring, so

$$
M^3=\operatorname{vol}(M)
\le m_3^3\operatorname{vol}(\mathscr L).
\tag{8}
$$

This does not require $m_3K_{Y_{\mathrm{can}}}$ to be Cartier. It also does not identify the small space of canonical-orbit forms with the complete canonical section space.

## Products over H descend a generated Cartier class

For $s\in H^0(Z,M)$, form the orbit product

$$
\operatorname{Nm}_H(s)=\prod_{\gamma\in H}\gamma s
\in H^0(Z,hM)^H.
\tag{9}
$$

Let $N$ be the complex span of these products. It generates $hM$: at any point, choose $s$ nonzero at every point of its finite orbit, avoiding finitely many proper linear subspaces. The orbit product is nonzero there.

The generated map given by $N$ is $H$-invariant and factors through the finite geometric quotient $q:Z\to W=Z/H$. The hyperplane bundle of the factored map gives a generated Cartier divisor $D$ on $W$ satisfying

$$
\boxed{q^*D\sim hM.}
\tag{10}
$$

The descended map is birational. On the open set where $|M|$ is birational, the polynomial
$$
s\longmapsto\prod_{\gamma\in H}s(\gamma z)
$$
records the unordered orbit of the projective point defined by $|M|$. Equality of these polynomials up to scalar means equality of their multisets of linear factors, hence the same generic $H$-orbit. Thus these actual norm sections separate generic points of $W$.

It follows that $D$ is nef and big and its complete map is birational. Taking cubes in (10), then using (8), gives
$$
D^3=h^2M^3
\le h^2m_3^3\operatorname{vol}(\mathscr L)
=h^3m_3^3b.
$$
This proves (4), with no canonical-index denominator.

Since $Z$ is smooth, $W$ has quotient singularities, which in characteristic zero are $\mathbf Q$-factorial and klt. The equivariant morphism to $X$ descends to a projective birational morphism $g:W\to X$.

## The original source class is integral and movable

Choose a general effective divisor representing $D$ and push it to $X$. The resulting $D_X=g_*D$ is integral Cartier because $X$ is smooth.

Pushing principal divisors through the birational morphism shows that every section ratio of $D$ supplies an actual section ratio for $D_X$. The pushed subsystem has no fixed prime: every source prime has a strict transform on $W$, and some upstairs section avoids its generic point. Its ratios generate $F$, since $|D|$ is birational. Thus the complete $|D_X|$ is movable and birational.

This already produces an eligible class for the original source minimum. It does not give $\operatorname{vol}(D_X)\le D^3$, which is generally false. The following comparison instead preserves complete section rings after adding a canonical term.

## The finite program and its compatibility number

Choose canonical divisors using the pullback of the nowhere-vanishing source volume form. At each prime of $W$ exceptional over $X$, its coefficient is $A_X(v)-1>0$; at each prime mapping onto a source prime it is zero. Therefore

$$
K_W=E\ge0,\qquad E\text{ is }g\text{-exceptional},
\qquad H^0(W,nK_W)=\mathbf C\quad(n\ge0).
\tag{11}
$$

The final assertion is a section statement: functions with poles only on $E$ have no pole at any prime of the normal projective $X$, and are constant.

Run a finite relative $K_W$-MMP over $X$. This is the ordinary projective klt threefold MMP; log-flip existence and termination are established in dimension three, for example in [Shokurov, *Three-fold log flips*](https://www.mathnet.ru/eng/im960) and [*Letters of a birationalist V*](https://www.mathnet.ru/eng/tm165). The adopted ordinary-pair minimal-model input is compatible with this use and is not re-audited.

The endpoint is exactly $X$. Its canonical divisor remains effective and exceptional over $X$. Relative nefness and the negativity lemma force it to be zero. Every prime exceptional over smooth $X$ would have positive canonical coefficient, so none remains. A projective small birational morphism to the factorial $X$ is an isomorphism.

Write the program as $W=W_0\dashrightarrow\cdots\dashrightarrow W_r=X$, and let $D_i$ be the transform or pushforward of $D$. Choose a curve $C_i$ spanning the ray of each step, and define

$$
\boxed{
\tau=\min\left(
\{1\}\cup
\left\{
\frac{-K_{W_i}C_i}{D_iC_i}:D_iC_i>0
\right\}
\right).
}
\tag{12}
$$

There are finitely many steps and every numerator is positive. Thus $0<\tau\le1$. The ratios are independent of the chosen ray generator. No uniform positive lower bound is asserted.

For every rational $0<t<\tau$, each step is also negative for $K_{W_i}+tD_i$. This is automatic when $D_iC_i\le0$, and otherwise follows from (12). A general member of the generated $|D|$ gives a klt starting pair for $t<1$, so the sequence can also be viewed as its log MMP. In a flip, relative Picard number one ensures that the same flipped model works.

Divisorial steps preserve the complete section ring: the divisor differs from the pullback of its pushforward by an effective exceptional divisor. Small steps preserve divisorial sections through their codimension-one description. Since $K_X=0$, sufficiently divisible integers $n$ therefore satisfy

$$
\boxed{
H^0(W,n(K_W+tD))=H^0(X,ntD_X).
}
\tag{13}
$$

Consequently
$$
\operatorname{vol}_W(K_W+tD)
=t^3\operatorname{vol}_X(D_X).
\tag{14}
$$

The exceptional conditions are retained by the sign choice defining $\tau$. Equation (13) is not obtained by simply pushing a class and discarding vanishing conditions.

## Comparison with the genuine cover volume

Finite ramification gives
$$
K_Z=q^*K_W+\operatorname{Ram}(q),
\qquad\operatorname{Ram}(q)\ge0.
$$
Using (7) and (10), one obtains the divisor comparison

$$
\begin{aligned}
(1+thm_3)K_Z-q^*(K_W+tD)
&\sim_{\mathbf Q}\operatorname{Ram}(q)+thF_{\mathrm{fix}}
\ge0.
\end{aligned}
\tag{15}
$$

Volume monotonicity and finite pullback yield

$$
\begin{aligned}
\operatorname{vol}_W(K_W+tD)
&\le\frac1h(1+thm_3)^3\operatorname{vol}(K_Z)\\
&=(1+thm_3)^3b.
\end{aligned}
\tag{16}
$$

Combine (14) and (16), then take rational $t\uparrow\tau$:
$$
\operatorname{vol}_X(D_X)\le(\tau^{-1}+hm_3)^3b.
$$
The original minimum applies to the actual integral movable divisor $D_X$, proving (5). No guessed polarization on another endpoint or uncontrolled Cartier multiple has entered the source class.

## Consequence for the retained quartic branch

Put $V=\mu(X)$ and use (2). Equation (5) gives
$$
V^{1/4}<5740(\tau^{-1}+hm_3)^3,
$$
which implies (6). Any sequence of these actual sources with $V\to\infty$ would necessarily satisfy

$$
\boxed{
\tau^{-1}>\frac{V^{1/12}}{5740^{1/3}}-hm_3.
}
\tag{17}
$$

Thus the required loss is located in actual extremal-ray intersection ratios of a finite relative program. A lower bound decaying more slowly than $V^{-1/12}$ would suffice, but is not supplied here.

## Why the compatibility factor cannot simply be removed

The authorized companion [quotient-mmp-volume-transfer.md](quotient-mmp-volume-transfer.md) constructs smooth canonical double covers of a fixed point blowup of a fixed Calabi–Yau source. Its exact formulas are
$$
\frac{\operatorname{vol}(K_{Y_m})}{2}
=d(15m^2+15m+35),
\qquad
\operatorname{vol}(\pi_*L_m)=d(m+3)^3.
$$
The ratio tends to infinity, and its natural boundary-scaling threshold is $2/m$. All required divisors in that construction are explicitly very ample.

The same family applies to the orbit-product construction here. Its $K_{Y_m}$ is generated, so the moving part of $|m_3K_{Y_m}|$ equals $m_3K_{Y_m}$. The descended class is numerically $D=2m_3L_m$. Its compatibility number is
$$
\tau=\min\left\{1,\frac1{m_3(m-2)}\right\},
$$
which tends to zero. Thus complete canonical sections and orbit products do not yield a uniform threshold from bounded group order alone.

That source is fixed and already has a fixed small ample class. Its scaled classes are not source minima, and it does not carry all the extra retained quartic normal-closure data. The family therefore refutes neither an existential uniform source-minimum comparison nor the Hodge bound. It rules out replacing (5) by the unproved comparison for the naturally pushed class, or deleting its compatibility factor without further source input.

## Remaining source requirement

The new output is an actual integral movable-big divisor on the original $X$, with the complete-volume comparison (5). This advances beyond a small class living only on a different field or a noncrepant model.

The unresolved step is quantitative: control $\tau$ using the actual source minimum, quartic group action, canonical-section data, or a different integral source class. The existing global branch and normal-closure estimates alone do not provide that control. No absolute Hodge bound is claimed; the direct-Hodge and positive-fixed-part routes remain separate.
