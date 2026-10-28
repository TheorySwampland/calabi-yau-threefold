# A Chern bound for a Calabi–Yau small ample model

Date: 2026-10-28. Starting state: `876fc24`. Status: new singular-jet argument with the full proof below, pending separate mathematical review. It proves an Euler–Chern inequality with a positive local correction on every isolated terminal Gorenstein ample model admitting a smooth projective small crepant resolution. No global smoothing is assumed. The resulting Hodge estimates still depend on the polarization; no absolute bound is proved.

## Result

Let

$$
f:X\longrightarrow Y
\tag{1}
$$

be a projective small crepant resolution of a normal projective threefold with isolated terminal Gorenstein singularities. Assume that $X$ is smooth and $K_X\simeq\mathcal O_X$. Let $A$ be a very ample Cartier divisor on $Y$, and set

$$
H=f^*A,\qquad d=A^3=H^3,\qquad
c=c_2(X)H,\qquad e=e(X).
\tag{2}
$$

At each singular point $p$, let $\mu_p$ be its threefold Milnor number and let $n_p$ be the number of irreducible curves in the reduced exceptional fibre. Put

$$
\sigma(Y)=\sum_{p\in\operatorname{Sing}Y}(\mu_p+n_p).
\tag{3}
$$

**Theorem.** One has $0\le c\le10d$ and

$$
\boxed{
e+6c\ge\sigma(Y)+Q(d,c),
\qquad
Q(d,c)=20d(1-s)^2(1+2s),\quad
s=\sqrt{1-\frac{c}{10d}}.
}
\tag{4}
$$

In particular,

$$
\boxed{e(X)+6c_2(X)f^*A\ge\sigma(Y)\ge0.}
\tag{5}
$$

The same construction gives the additional inequality

$$
\boxed{e\ge\sigma(Y)-5d-c-\frac{c^2}{4d}.}
\tag{6}
$$

If $X$ is strict Calabi–Yau, smallness identifies $H^k(X)$ with $IH^k(Y)$ as pure Hodge structures, and (4) gives

$$
\boxed{
h^{2,1}(X)-h^{1,1}(X)
\le3c-\frac{\sigma(Y)+Q(d,c)}2.
}
\tag{7}
$$

There is also a direct sum estimate, at arbitrary Picard number:

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le\frac{4d+14c}{3}
-\frac{\sigma(Y)+Q(d,c)}2.
}
\tag{8}
$$

No claim of equality between ordinary cohomology and intersection cohomology of $Y$ is used.

For an arbitrary ample Cartier divisor $A_0$ on a strict canonical Calabi–Yau $Y$, the universal multiple $16A_0$ is very ample, as proved below from the published basepoint-free theorem. Thus, with $V=A_0^3$ and $c_0=c_2(X)f^*A_0$,

$$
\boxed{
e(X)+96c_0\ge\sigma(Y)+Q(4096V,16c_0).
}
\tag{9}
$$

In particular $h^{2,1}-h^{1,1}\le48c_0-\sigma(Y)/2$. The [small-model production theorem](nef-model-hodge-transfer.md) supplies this setting for every residual actual minimum selector with $V\ge168^4$, outside its already bounded alternatives. Equation (9) therefore extends the direct Euler–Chern control to that nef sector, including models not known to be globally smoothable.

## Input and the new mechanism

The full [entry](../ENTRY.md) was reread. The preceding minimum-selector and small-model deductions retain their recorded evidence status.

The smooth template is [Kanazawa, *Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*, arXiv:2609.17513v2, §5.2](https://arxiv.org/html/2609.17513v2#S5.SS2). Its section estimate uses [Langer, *Moduli spaces of sheaves in mixed characteristic*, Theorem 3.3](https://doi.org/10.1215/S0012-7094-04-12434-0), in the explicit rank-dependent form displayed in Kanazawa's equation (36).

The local virtual-Chern comparison is the isolated-singularity specialization of [Schürmann, *A generalized Verdier-type Riemann–Roch theorem for Chern–Schwartz–MacPherson classes*, arXiv:math/0202175v1, §2, equation (30)](https://arxiv.org/pdf/math/0202175v1). It applies to regular embeddings and local complete intersections, without a global smoothing or a global hypersurface equation.

Two changes are essential here. Positivity is placed on the full projectivization of the singular principal-parts sheaf on $Y$, whose extra singular fibres have controlled dimension. Its sections extend across the exceptional curves to the smooth source. Applying the semistable section estimate with ample polarizations tending to $H$ then supplies the volume bound, even though the smooth jet bundle $J_X^1(H)$ itself is not nef.

## The intrinsic local correction

Isolated terminal Gorenstein threefold singularities are isolated cDV hypersurface singularities. In particular $Y$ is a local complete intersection. For a projective embedding $Y\subset\mathbf P^N$, its virtual tangent bundle is

$$
T_Y^{\rm vir}
=[T_{\mathbf P^N}|_Y]-[N_{Y/\mathbf P^N}]
\quad\text{in }K^0(Y).
\tag{10}
$$

Its Chern class capped with $[Y]$ is the Fulton class $c_F(Y)$. This class is independent of the chosen embedding. Put

$$
e_{\rm vir}(Y)=\int_Yc_3(T_Y^{\rm vir}).
$$

A small resolution of a cDV point has a connected reduced tree of rational curves as its fibre. Thus its Euler characteristic is $n_p+1$. Proper functoriality of the Chern–Schwartz–MacPherson class gives

$$
f_*\bigl(c(T_X)\cap[X]\bigr)
=c_{\rm SM}(Y)+\sum_p n_p[p].
\tag{11}
$$

For a three-dimensional isolated hypersurface singularity, its Milnor fibre has Euler characteristic $1-\mu_p$. The local-complete-intersection Milnor-class formula therefore says

$$
c_F(Y)-c_{\rm SM}(Y)=-\sum_p\mu_p[p].
\tag{12}
$$

Combining (11)–(12) proves the full class identity

$$
\boxed{
f_*\bigl(c(T_X)\cap[X]\bigr)
=c_F(Y)+\sum_p(\mu_p+n_p)[p].
}
\tag{13}
$$

In particular,

$$
\boxed{
e_{\rm vir}(Y)=e(X)-\sigma(Y),\qquad
c_2(T_Y^{\rm vir})A=c_2(X)H=c.
}
\tag{14}
$$

These statements use local Milnor fibres and the intrinsic virtual tangent bundle. They do not require those local fibres to occur in one global algebraic smoothing of $Y$. Nonreduced scheme structure in an exceptional fibre does not change $n_p$ or its topological Euler characteristic.

## The full principal-parts projectivization

Use the embedding defined by $A$, and let

$$
\mathcal E=J_Y^1(A)=\mathcal P_Y^1(\mathcal O_Y(A))
$$

be the coherent sheaf of first principal parts. It is a rank-four vector bundle on $Y_{\rm reg}$, and it is globally generated on all of $Y$. The conormal and ambient jet sequences give an exact presentation

$$
0\longrightarrow\mathcal K
\longrightarrow\mathcal O_Y^{N+1}
\longrightarrow\mathcal E\longrightarrow0,
\qquad
\mathcal K=N^*_{Y/\mathbf P^N}\otimes\mathcal O_Y(A).
\tag{15}
$$

The sheaf $\mathcal K$ is locally free of rank $N-3$ because the embedding is regular. The left-hand map is injective: it is generically injective, and its source is locally free on the integral $Y$.

Use the quotient convention and form

$$
p:\mathcal T=\operatorname{Proj}_Y\operatorname{Sym}\mathcal E
\longrightarrow Y,
\qquad
\xi=c_1(\mathcal O_{\mathcal T}(1)),\quad
\eta=p^*A.
\tag{16}
$$

Then $\mathcal T$ is the zero scheme in $Y\times\mathbf P^N$ of the map

$$
\operatorname{pr}_Y^*\mathcal K\longrightarrow
\operatorname{pr}_{\mathbf P^N}^*\mathcal O(1).
\tag{17}
$$

Over the smooth locus its fibre is $\mathbf P^3$. At a cDV point, the embedding dimension is four, so the fibre of the principal-parts sheaf has dimension five and the projective fibre is $\mathbf P^4$. The latter fibres lie over finitely many points and have dimension four.

The ambient space in (17) is Cohen–Macaulay of dimension $N+3$, and the zero scheme is cut out by $N-3$ equations. Every component consequently has dimension at least six. No component can lie in the four-dimensional fibres over singular points. Over $Y_{\rm reg}$ the projective bundle is integral of dimension six, so it is the only component. The equations have the expected codimension and form a regular sequence. Thus $\mathcal T$ is Cohen–Macaulay, generically reduced, and integral of dimension six.

This dimension argument licenses the regular-zero-locus class calculation

$$
[\mathcal T]
=c_{N-3}\!\left(
\operatorname{pr}_Y^*\mathcal K^*\otimes
\operatorname{pr}_{\mathbf P^N}^*\mathcal O(1)
\right)\cap[Y\times\mathbf P^N].
\tag{18}
$$

Both $\xi$ and $\eta$ are nef: the former is pulled back from the second projective factor and the latter from the ample class on $Y$.

The object in (16) is the full principal-parts projectivization. Replacing it by an unspecified Nash bundle and importing its Chern classes would not justify (18).

## The three intersection numbers

Expanding (18) and integrating over the $\mathbf P^N$ factor gives, for $0\le j\le3$,

$$
p_*(\xi^{3+j})=(-1)^j c_j(\mathcal K)\cap[Y].
\tag{19}
$$

Equivalently these are the Segre polynomials of the virtual dual of $\mathcal E$ in (15). Since $K_Y=0$, the virtual jet sequence gives

$$
\begin{aligned}
c_1(\mathcal E)&=4A,\\
c_2(\mathcal E)&=6A^2+c_2(T_Y^{\rm vir}),\\
c_3(\mathcal E)&=4A^3+2A\,c_2(T_Y^{\rm vir})-c_3(T_Y^{\rm vir}).
\end{aligned}
\tag{20}
$$

The Chern classes here mean those of the locally free resolution (15); local freeness of $\mathcal E$ at singular points is not asserted. Equations (14), (19), and (20) yield

$$
\boxed{
\begin{aligned}
\int_{\mathcal T}\xi^4\eta^2&=4d,\\
\int_{\mathcal T}\xi^5\eta&=10d-c,\\
\int_{\mathcal T}\xi^6&=20d-6c-e_{\rm vir}(Y)
=20d-6c-e+\sigma(Y).
\end{aligned}}
\tag{21}
$$

Nefness gives $10d-c\ge0$, while Miyaoka nonnegativity on the smooth $X$ gives $c\ge0$. This proves the stated range for $c$.

## The section bound across the small exceptional locus

For a rational number $t\in[0,1]$ and a positive integer $m$ with $mt\in\mathbf Z$, a section of

$$
\mathcal O_{\mathcal T}(m)\otimes p^*\mathcal O_Y(-mtA)
$$

restricts over $Y_{\rm reg}$ to a section of

$$
\operatorname{Sym}^m J_{Y_{\rm reg}}^1(A)
\otimes\mathcal O_{Y_{\rm reg}}(-mtA).
$$

Via $f$, this is a section of the corresponding vector bundle on $X\setminus\operatorname{Exc}(f)$. Smallness says that the omitted set has codimension at least two. Since $X$ is smooth, the section extends uniquely. Since $\mathcal T$ is integral, restriction to its dense smooth-base part is injective. We obtain

$$
\boxed{
H^0\!\left(\mathcal T,m\xi-mt\eta\right)
\hookrightarrow
H^0\!\left(X,
\operatorname{Sym}^m J_X^1(H)\otimes\mathcal O_X(-mtH)
\right).
}
\tag{22}
$$

No claim that the smooth jet bundle is nef occurs in (22).

Fix any ample polarization $B$ on $X$. The Ricci-flat polystability theorem makes every $\operatorname{Sym}^j\Omega_X^1$ polystable of $B$-slope zero. The extension

$$
0\longrightarrow\Omega_X^1
\longrightarrow J_X^1(H)\otimes\mathcal O_X(-H)
\longrightarrow\mathcal O_X\longrightarrow0
$$

induces a filtration on its $m$-th symmetric power with successive quotients $\operatorname{Sym}^j\Omega_X^1$. Hence the vector bundle on the right of (22) is $B$-semistable, of rank and slope

$$
\rho_m=\binom{m+3}{3},\qquad
\mu_B=(1-t)m(HB^2).
\tag{23}
$$

Take a very ample multiple of $B$ when applying Langer's estimate. Its leading coefficient is unchanged by scaling $B$. The explicit estimate, with harmonic rank error $O(\log\rho_m)$, gives

$$
\begin{aligned}
h^0\!\left(\mathcal T,m\xi-mt\eta\right)
&\le\rho_m B^3
\binom{(1-t)m(HB^2)/(B^3)+3+O(\log\rho_m)}{3}\\
&=\frac{(1-t)^3}{36}
\frac{(HB^2)^3}{(B^3)^2}\,m^6
+O_{B,t}(m^5\log m).
\end{aligned}
\tag{24}
$$

At $t=1$ the bound is instead $O_B(m^3\log^3m)$, which has zero six-dimensional volume. Multiplying by $6!/m^6$ therefore yields

$$
\operatorname{vol}_{\mathcal T}(\xi-t\eta)
\le20(1-t)^3\frac{(HB^2)^3}{(B^3)^2}.
\tag{25}
$$

Now fix an ample $B_0$ and use $B_j=jH+B_0$. Every $B_j$ is ample, and

$$
\lim_{j\to\infty}
\frac{(HB_j^2)^3}{(B_j^3)^2}=H^3=d.
$$

For each fixed $j$, the limit in $m$ was already taken in (25). No error estimate uniform in $j$ is needed. It follows that

$$
\boxed{
\operatorname{vol}_{\mathcal T}(\xi-t\eta)
\le20(1-t)^3d
\qquad(0\le t\le1).
}
\tag{26}
$$

Initially this is proved for rational $t$, and continuity of volume supplies the remaining values. This is the step that passes from the ample estimates on the smooth source to its nef pullback polarization.

## The Euler inequality

For a nef line bundle on an integral projective variety, volume equals its top intersection. Thus (21) and the $t=0$ case of (26) already give

$$
20d-6c-e_{\rm vir}(Y)=\operatorname{vol}(\xi)\le20d,
$$

or $e_{\rm vir}(Y)+6c\ge0$. By (14), this is (5), with the positive local term retained.

For the refinement, pull $\xi$ and $\eta$ to a resolution of $\mathcal T$ and apply the algebraic Morse inequality. Volume and the indicated nef intersections are unchanged by this birational pullback, including if $\mathcal T$ is not normal. Therefore

$$
\operatorname{vol}(\xi-t\eta)
\ge\xi^6-6t\xi^5\eta.
\tag{27}
$$

Combine (21), (26), and (27):

$$
e_{\rm vir}(Y)+6c
\ge6tc-60t^2d+20t^3d.
\tag{28}
$$

The maximum on $[0,1]$ occurs at $t=1-s$, with $s$ as in (4), and equals $Q(d,c)$. Equation (14) proves (4).

Finally, Khovanskii–Teissier for the two nef classes, again on a resolution, gives

$$
(10d-c)^2\ge4d(20d-6c-e_{\rm vir}(Y)).
$$

Rearranging and using (14) proves (6).

## The intersection-Hodge sum

Assume now that $X$ is strict Calabi–Yau. Let $S_Y\in|A|$ be a general hyperplane section. It avoids the isolated singular points and is smooth. Its inverse image $S\subset X$ is isomorphic to $S_Y$ and belongs to $|H|$.

The small-map identity and intersection-cohomology weak Lefschetz give an injection

$$
H^2(X,\mathbf Q)\simeq IH^2(Y,\mathbf Q)
\hookrightarrow H^2(S,\mathbf Q)
\tag{29}
$$

compatible with Hodge structures. The surface invariants are

$$
q(S)=0,\qquad
p_g(S)=h^0(X,H)-1=\frac{2d+c}{12}-1,
\qquad e(S)=d+c.
$$

The first two follow from the restriction sequence and nef-big vanishing on $X$; the last follows from adjunction. Consequently,

$$
\boxed{h^{1,1}(X)\le h^{1,1}(S)=\frac{4d+5c}{6}.}
\tag{30}
$$

The safe weak inequality suffices here; no additional assertion about a Lefschetz pencil on the singular model is required. Since $e(X)=2(h^{1,1}-h^{2,1})$, equations (4) and (30) prove (7)–(8).

## A uniform very ample multiple on the singular model

Let $A_0$ be any ample Cartier divisor on a strict canonical Calabi–Yau threefold $Y$. [Jie Liu, *Note on quasi-polarized canonical Calabi–Yau threefolds*, arXiv:1809.00481v1, Theorem 1.2](https://arxiv.org/pdf/1809.00481v1) proves that $B=4A_0$ is globally generated. Its complete morphism

$$
g:Y\longrightarrow\mathbf P^M
$$

is finite, because $B$ is ample. Put $\mathcal F=g_*\mathcal O_Y$. For $i=1,2,3$, Kawamata–Viehweg vanishing gives

$$
H^i(\mathbf P^M,\mathcal F(4-i))
=H^i(Y,(4-i)B)=0.
$$

For $i>3$ the cohomology vanishes by the support dimension. Hence $\mathcal F$ is $4$-regular. Castelnuovo–Mumford multiplication gives

$$
H^0(Y,kB)\otimes H^0(Y,B)
\twoheadrightarrow H^0(Y,(k+1)B)
\qquad(k\ge4).
\tag{31}
$$

Write $R_k=H^0(Y,kB)$. Iterating (31) gives

$$
R_{4m}=R_4(R_1)^{4m-4}=(R_4)^m
\qquad(m\ge1),
$$

where the last equality means surjectivity of the indicated multiplication: group each four successive degree-one factors into one degree-four factor. Thus the fourth Veronese of the full section ring $R(Y,B)$ is generated in degree one. Since $B$ is ample, its Proj is $Y$. This proves

$$
\boxed{16A_0\text{ is very ample}.}
\tag{32}
$$

No $\mathbf Q$-factoriality assumption on $Y$ is used. Applying (4) to $16A_0$ proves (9), and (8) becomes

$$
h^{1,1}(X)+h^{2,1}(X)
\le\frac{16384V+224c_0}{3}
-\frac{\sigma(Y)+Q(4096V,16c_0)}2.
\tag{33}
$$

The multiplier $16$ is a sufficient uniform choice; no optimality claim is made.

## Remaining question

The full principal-parts construction proves the Euler transfer that was missing from [the small-model reduction](nef-model-hodge-transfer.md). The correction is $\sum(\mu_p+n_p)$, not the different Chern–Mather correction involving sectional Milnor numbers. All singular contributions in (4) improve the source lower bound.

For the residual actual minimum, the existing sublinear Chern feedback makes the Hodge-number difference in (9) $O(V^{3/4})$ at every Picard number. Equation (33) controls the sum but retains a term linear in $V$. A bound for the remaining Picard contribution, a volume-selection mechanism, or a stronger direct Hodge argument is still required. Neither a uniform conductor estimate nor the unrestricted Calabi–Yau Hodge-bound proposition follows from the present theorem.
