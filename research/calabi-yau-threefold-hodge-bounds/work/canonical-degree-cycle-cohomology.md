# Canonical degree controls the cohomology of a small cycle

Date: 2026-10-27. Status: new aggregate cycle bound, pending separate mathematical review. On a smooth surface with nef-big canonical divisor, every effective cycle whose canonical degree is strictly below the canonical square satisfies $h^1(\mathcal O_D)\le KD$. Applied to the actual minimum-selector canonical fixed divisor, this gives $h^1(\mathcal O_Z)\le KZ$ with every multiplicity retained. The argument removes components with negative intersection and then handles the full nef remainder, including a nonprimitive square-zero remainder. It does not by itself replace the existing quartic multiplication bound by a bound in $h^1(\mathcal O_Z)$.

## Result

Let $\Sigma$ be a smooth projective surface over $\mathbf C$, with canonical divisor $K$ nef and big, and put $V=K^2$. Let $D>0$ be any effective divisor, with its full scheme structure. If

$$
e=KD<V,
\tag{1}
$$

then

$$
\boxed{h^1(D,\mathcal O_D)\le KD.}
\tag{2}
$$

The divisor may be nonreduced or disconnected. Its components may have any arithmetic genus, and its intersection matrix need not be negative definite. No section-atomic hypothesis, regularity of $\Sigma$, or fixed-part hypothesis is used in (2).

For the actual canonical resolution of the nonfibred minimum-selector source with $V\ge730$, write

$$
|K|=|M|+Z,\qquad a=KZ,\qquad b=MZ,\qquad Z^2=a-b.
\tag{3}
$$

The accepted [fixed-degree estimate](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate) gives $a\le3V/10+6<V$. Hence

$$
\boxed{h^1(Z,\mathcal O_Z)\le a.}
\tag{4}
$$

Together with the [fixed-subcycle identity](atomic-base-residual-transfer.md#the-canonical-ring-boundary), this is equivalent to the intrinsic dimension comparison

$$
\boxed{
h^0(Z,\mathcal O_Z)\le\frac b2=h^0(Z,K|_Z).
}
\tag{5}
$$

Equation (5) is a dimension inequality. It does not assert that $K|_Z$ has a section which is a unit at every generic point, or construct an injection $\mathcal O_Z\hookrightarrow K|_Z$.

## Removing a component with negative intersection

Suppose $C$ is an integral component of an effective divisor $D$ and $DC<0$. Put $D'=D-C$. The actual divisor sequence is

$$
0\longrightarrow\mathcal O_C(-D')
\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_{D'}
\longrightarrow0.
\tag{6}
$$

This remains exact when $C$ occurs more than once in $D$. Since $C$ is Cartier on a smooth surface, it is an integral Gorenstein curve. Adjunction and duality give

$$
h^1(C,\mathcal O_C(-D'))
=h^0(C,\mathcal O_C(K+D)).
\tag{7}
$$

The line bundle on the right has degree

$$
KC+DC\le KC-1.
\tag{8}
$$

On an integral projective curve, a line bundle of degree $d<0$ has no section, and one of degree $d\ge0$ has at most $d+1$ sections. The latter follows by subtracting $d+1$ smooth points successively. Since $KC\ge0$, equations (7)–(8) yield

$$
\boxed{h^1(C,\mathcal O_C(-D'))\le KC.}
\tag{9}
$$

In particular, the cost is zero when $KC=0$. No separate smoothness or genus condition on $C$ is required.

The cohomology sequence of (6) therefore gives

$$
h^1(D,\mathcal O_D)
\le h^1(D',\mathcal O_{D'})+KC.
\tag{10}
$$

Repeat this operation whenever a component has negative intersection with the current divisor. Each step lowers the sum of its nonnegative integral coefficients, so the process terminates at a divisor $P\ge0$. Every component of $P$ has nonnegative intersection with $P$. Any curve outside its support also meets the effective divisor $P$ nonnegatively. Thus $P$ is nef, and summing (10) gives

$$
\boxed{
h^1(D,\mathcal O_D)
\le K(D-P)+h^1(P,\mathcal O_P).
}
\tag{11}
$$

The remaining task is to bound the nef divisor $P$. No assertion that the negative-square components of $D$ form a negative-definite configuration is needed.

## A degree-zero section on a one-connected cycle

We use the following fact with the full nonreduced structure. Let $A$ be a numerically one-connected effective divisor on a smooth surface: every decomposition $A=B+C$ into nonzero effective divisors satisfies $BC\ge1$. If a line bundle $T$ on $A$ has degree zero on every integral component, then

$$
\boxed{h^0(A,T)\le1.}
\tag{12}
$$

Here is the section argument, also used in the [nef-cycle theorem](atomic-nef-genus-two-cycle-exclusion.md#a-section-on-a-one-connected-cycle). A nonzero section has an annihilator quotient $\mathcal O_{A'}$ which is pure of dimension one, since it embeds in the line bundle $T$ on the Cohen–Macaulay curve $A$. On the smooth surface it is therefore an actual effective Cartier subcycle $A'\le A$. Write $A=A'+B$. The section becomes a generically invertible section of

$$
T|_{A'}(-B).
\tag{13}
$$

If $B\ne0$, the degree of this bundle is $-A'B<0$, contradicting its finite effective zero scheme. Thus $A'=A$. Its zero scheme has degree zero, so it is empty and $T\simeq\mathcal O_A$.

The same argument shows that every nonzero global function on $A$ is nowhere zero. Subtracting its value at one closed point then shows that the function is constant. Hence $h^0(A,\mathcal O_A)=1$, and (12) follows.

## The nef-big remainder

First let $P>0$ be effective, nef and big. Then it is numerically one-connected. Indeed, suppose $P=B+C$ with $B,C>0$ and $BC\le0$. Nefness gives

$$
B^2=PB-BC\ge0,\qquad C^2=PC-BC\ge0.
\tag{14}
$$

Their intersections with the nef-big class $K$ are positive: a nonzero effective class orthogonal to $K$ has strictly negative square. The Hodge index theorem therefore places $B$ and $C$ in the same closed positive cone, forcing $BC\ge0$. Equality is possible only when both are proportional isotropic classes, which would give $P^2=0$. This contradicts bigness. Thus $BC\ge1$.

By (12), $h^0(P,\mathcal O_P)=1$. Put $u=KP$. Since $P\le D$, one has $0<u\le KD<V$. Hodge index gives

$$
P^2\le\frac{u^2}{V}<u.
\tag{15}
$$

Adjunction makes $P^2+u$ even. The two integers $P^2$ and $u$ thus have the same parity, and the strict inequality in (15) sharpens to

$$
P^2\le u-2.
\tag{16}
$$

Riemann–Roch on the effective Cartier curve now gives

$$
\boxed{
h^1(P,\mathcal O_P)
=1+\frac{u+P^2}{2}\le u=KP.
}
\tag{17}
$$

This is the only step where the strict threshold $KD<K^2$ is needed.

## The nef square-zero multiple

Now let $P>0$ be effective, nef and connected, with $P^2=0$. Write

$$
P=mA,
\tag{18}
$$

where $m\ge1$ is the greatest common divisor of the coefficients and $A$ is the resulting primitive connected effective cycle. It is again nef and square zero.

The cycle $A$ is numerically one-connected. To see this directly, write $A=\sum_i a_iC_i$. Nefness and $A^2=0$ imply $AC_i=0$ for every component. For a subcycle $B=\sum_i b_iC_i$ and $t_i=b_i/a_i$, elimination of the diagonal intersections gives

$$
B^2=-\sum_{i<j}a_ia_j(C_iC_j)(t_i-t_j)^2.
\tag{19}
$$

Connectedness shows that equality requires $B=\lambda A$. If $B$ is integral, primitivity of $A$ forces $\lambda$ to be an integer, by an integral linear combination of the coefficients $a_i$ equal to one. Thus every proper nonzero integral subcycle $B<A$ has $B^2<0$, and

$$
B(A-B)=-B^2\ge1.
\tag{20}
$$

For each integer $j\ge0$, the line bundle $\mathcal O_A(-jA)$ has degree zero on every component, so (12) gives at most one section. The actual multiple-divisor filtration

$$
0\longrightarrow\mathcal O_A(-jA)
\longrightarrow\mathcal O_{(j+1)A}
\longrightarrow\mathcal O_{jA}
\longrightarrow0
\tag{21}
$$

therefore gives

$$
h^0(P,\mathcal O_P)\le m.
\tag{22}
$$

The integer $KA$ is positive: otherwise the nonzero effective $A$ would be orthogonal to the nef-big $K$ and could not have square zero. Adjunction makes $KA+A^2=KA$ even. Hence $KA\ge2$, and

$$
\begin{aligned}
h^1(P,\mathcal O_P)
&=h^0(P,\mathcal O_P)+\frac{KP}{2}\\
&\le m+\frac{mKA}{2}
\le mKA=KP.
\end{aligned}
\tag{23}
$$

No movement of $A$, torsion order of its normal bundle, or primitive reduction of the actual scheme $P=mA$ has been assumed. The full multiplicity is retained in (21)–(23).

If a nef remainder is disconnected, its connected components are disjoint effective nef cycles. Each has nonnegative square and positive canonical degree. Apply (17) or (23) to each component and add the cohomology dimensions. In every case,

$$
h^1(P,\mathcal O_P)\le KP.
\tag{24}
$$

Equations (11) and (24) prove (2), including the case $P=0$.

## Strictness of the threshold

The strict inequality in (1) cannot in general be replaced by $KD\le K^2$. If an effective canonical divisor $D\in|K|$ exists, then it is nef and big and hence one-connected by (14). Consequently

$$
KD=D^2=V,\qquad
h^1(D,\mathcal O_D)=1+V>V.
\tag{25}
$$

Thus the endpoint fails in precisely the elementary canonical example relevant to the source surface.

## The actual fixed-scheme consequence

For the canonical fixed divisor $Z$ in (3), the degree estimate ensures the strict threshold. This proves (4). Its Euler characteristic is

$$
\chi(Z,\mathcal O_Z)
=-\frac{KZ+Z^2}{2}
=-a+\frac b2.
\tag{26}
$$

Therefore (4) gives $h^0(Z,\mathcal O_Z)\le b/2$. The established fixed-subcycle vanishing gives $H^1(Z,K|_Z)=0$ and $h^0(Z,K|_Z)=b/2$, proving (5).

In terms of the accepted moving defect $\beta$ and negative Chern gap $t$, the resulting cohomology estimate is

$$
\boxed{
h^1(Z,\mathcal O_Z)
\le KZ
\le\left\lfloor\frac{3\beta}{5}\right\rfloor
\le\left\lfloor\frac{3(t+10)}5\right\rfloor.
}
\tag{27}
$$

This removes the $b/2$ attachment term from the previous untwisted cohomology estimate $h^1(\mathcal O_Z)\le a+b/2$. It is independent of the number, rank and multiplicity of null components, and applies equally to the higher-section negative-square components.

The current general quartic-generator proof bounds $q_4$ by $3(a+b/2)$ through the genus lost from the moving curve and its attaching scheme. That proof does not state $q_4\le3h^1(\mathcal O_Z)$. Equation (27) therefore cannot be substituted into its right side without a separate multiplication or residual-attachment argument. The [coefficient-one elliptic-block equality](coefficient-one-fixed-quartic-bound.md) has its own additional hypotheses and remains distinct.

Finally, $KZ$ can still grow with the low-Chern gap. Neither an absolute fixed-degree bound nor an unrestricted Hodge bound follows from (2) or (27).
