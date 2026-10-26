# A higher cusp in a cE6 blowup

Date: 2026-10-27. Status: a new explicit local family and a smoothness/primitivity obstruction, pending separate mathematical review. The construction is projective over an affine target. It gives no compact Calabi–Yau realization and does not classify other embeddings or ambient targets of these abstract centres.

## Result

For an integer $k\ge1$, put

$$
Y_k=\{t^2=x^{3k+2}-3x^{k+1}yz+xy^3+z^3\}\subset\mathbf A^4
\tag{1}
$$

and let $B_k$ be the curve parametrized by

$$
(x,y,z,t)=(s^3,s^{3k+1},s^{3k+2},0).
\tag{2}
$$

Its ideal is

$$
I_{B_k}=(t,u,v,w),\qquad
u=x^kz-y^2,\quad
v=x^{k+1}y-z^2,\quad
w=x^{2k+1}-yz.
\tag{3}
$$

The hypersurface has generic transverse type $A_1$ along $B_k$ and is cE$_6$ at the origin for every $k$. The ordinary blowup

$$
f_k:X_k^0=\operatorname{Bl}_{B_k}Y_k\longrightarrow Y_k
$$

is normal, Gorenstein and crepant, with one exceptional prime $E_k^0$ and reduced central fibre $C_0\simeq\mathbf P^1$. It is smooth for $k=1$. For $k>1$ it has one isolated singularity, analytically

$$
e j=\zeta^2-x^k.
\tag{4}
$$

If $k$ is even, this singularity has a smooth projective small resolution. The resulting smooth crepant morphism $X_k\to Y_k$ still has one exceptional prime $E_k$, and $-E_k$ is relatively nef. It is not primitive: a new contracted curve $Z$ satisfies $E_kZ=0$, while the strict transform of $C_0$ satisfies $E_kC_0=-1$.

Thus enlarging the cusp in the Brown–Wemyss construction does not preserve its smooth primitive blowup. For even $k$, resolving the new singularity produces exactly the additional zero-intersection curve that the primitive hypothesis forbids. The [ordinary-blowup theorem](primitive-type-iii-ordinary-blowup.md) further shows that, for every $k>1$, no smooth primitive crepant type-III contraction has this fixed target $Y_k$ and reduced centre $B_k$.

## The centre and hypersurface

The curve ring is

$$
\mathcal O_{B_k,0}^{\wedge}
=\mathbf C[[s^3,s^{3k+1},s^{3k+2}]].
$$

The $2k$ positive integers congruent to $1$ or $2$ modulo $3$ below $3k$ are precisely its gaps. Consequently

$$
\delta(B_k,0)=2k,\qquad
c_{B_k}=3k.
\tag{5}
$$

The centre has Cohen–Macaulay type two. For example, the last gap in each nonzero residue class, $3k-2$ and $3k-1$, is a pseudo-Frobenius number, and these are the only two such numbers.

The two Hilbert–Burch relations for (3) are

$$
x^{k+1}u+yv-zw=0,
\qquad
x^kv+zu-yw=0.
\tag{6}
$$

Writing $F_k$ for the right side of (1), one also has

$$
w^2-uv=x^kF_k,
\qquad
wv+xu^2=yF_k,
\qquad
v^2+xuw=zF_k.
\tag{7}
$$

The reduced singular locus of $Y_k$ is exactly $B_k$. Indeed, $\partial F_k/\partial y=-3xu$ and $\partial F_k/\partial z=-3v$. If $x\ne0$, (7) and $t=0$ force $w=0$ as well; if $x=0$, the other derivatives force $y=z=t=0$. Along the punctured curve, the normal quadratic form is nondegenerate, giving transverse $A_1$.

At the origin, take a general section $y=\lambda x$ with $\lambda\ne0$. Its equation is

$$
t^2=z^3+\lambda^3x^4-3\lambda x^{k+2}z+x^{3k+2}.
$$

For weights $(\operatorname{wt}x,\operatorname{wt}z,\operatorname{wt}t)=(3,4,6)$, the first three displayed pure terms have weight twelve and all remaining terms have larger weight. This is an $E_6$ surface singularity, proving the cE$_6$ assertion. In particular, cE$_6$ type by itself does not bound the delta invariant of a centre on the target.

## Blowup chart

In the $u$-chart, write $a=t/u$, $b=v/u$, $c=w/u$. Equations (6)–(7) give

$$
b=c^2-x^ka^2,\qquad z=yc-x^kb,
$$

and, after taking the strict transform,

$$
X_{k,u}^0
=\{x-ya^2+c^3-x^ka^2c=0\}
\subset\mathbf A^4_{x,y,a,c}.
\tag{8}
$$

The target coordinate $t$ is $a(x^kz-y^2)$. If $a\ne0$, the derivative of (8) with respect to $y$ is nonzero; if $a=0$, its derivative with respect to $x$ is one. Thus this chart is smooth for every $k$.

In the $t$-chart, set

$$
e=u/t,\qquad j=v/t,\qquad\zeta=w/t.
$$

Equations (7) give a complete presentation

$$
X_{k,t}^0=\{\zeta^2-ej=x^k\}\subset\mathbf A^4_{x,e,j,\zeta},
\tag{9}
$$

with target functions

$$
\begin{aligned}
y&=j\zeta+xe^2,\\
z&=j^2+xe\zeta,\\
t&=x\zeta^3-3xej\zeta-j^3-x^2e^3.
\end{aligned}
\tag{10}
$$

Substitution in (3) gives $(u,v,w)=(et,jt,\zeta t)$, and substitution in (1) gives an identity modulo (9). These identities also verify that (9) is the actual blowup chart rather than an extra component of the projective ratio equations.

Over the origin, (7) forces $v=w=0$ in the reduced projective fibre, leaving $[t:u]\in\mathbf P^1$. Thus (8) and (9) cover the full central fibre. The first chart is smooth, and the second has singular locus $x=e=j=\zeta=0$ exactly when $k>1$. For $k=2$ this is an ordinary double point; for larger $k$ it is the isolated cA hypersurface (4).

Away from the origin the blowup is the ordinary transverse $A_1$ resolution. The source is therefore normal and has only the stated Gorenstein cA point. There is no additional exceptional prime over the origin. Its only exceptional divisorial valuation has discrepancy zero at the generic point of $B_k$, so $f_k$ is crepant.

## The normalization and conductor before small resolution

Let $S_k^0$ be the normalization of $E_k^0$. In (8), insert the parametrization (2), set $c=sd$, and take the closure from $s\ne0$. This gives

$$
S_{k,u}^0
=\{d^2-d+1=s^{3k-2}a^2\}.
\tag{11}
$$

The other chart, with $e=a^{-1}$ and $q=d/a$, is

$$
S_{k,t}^0
=\{q^2-eq+e^2=s^{3k-2}\},
\tag{12}
$$

and maps to (9) by

$$
x=s^3,\qquad j=s^2(q-e),\qquad \zeta=sq.
\tag{13}
$$

The maps are finite and birational. For example, $s$ is integral because $s^3=x$, while on the second chart $q$ satisfies the monic equation

$$
q^3-eq^2+e^2q-s^{3k-3}\zeta=0.
$$

Both charts are normal: (11) is smooth, and (12) has type $A_{3k-3}$ when $k>1$. Thus they are the normalization.

The fibre over $s=0$ has two reduced components $F_1,F_2$, each mapping isomorphically to $C_0$. Their intersection is the $A_{3k-3}$ point in (12). The minimal resolution replaces it by a chain of $3k-3$ $(-2)$-curves between the two $(-1)$-components. Hence the weighted conic charge is

$$
\Delta_k=3k-2.
\tag{14}
$$

Near a general point of $C_0$, the two branches in (11) satisfy

$$
y=\alpha_i c^{3k+1}+\text{higher terms},\qquad \alpha_1\ne\alpha_2.
$$

Indeed, the two roots of $d^2-d+1$ have ratio a primitive cube root of unity, and $3k+1$ is not divisible by three. The two branches therefore have contact order $3k+1$. Their transverse plane-curve type is $A_{6k+1}$, and the conductor has coefficient $3k+1$ on each normalized branch.

Since $E_k^0$ and $S_k^0$ are Gorenstein, finite duality identifies the full conductor divisor with these generic coefficients. It is

$$
D_k=(3k+1)(F_1+F_2),\qquad M_k=3k+1.
\tag{15}
$$

Thus the exact local data on the ordinary blowup are

$$
\boxed{(\Delta_k,M_k,\delta_k)=(3k-2,3k+1,2k).}
\tag{16}
$$

For the two conductor targets in [the full-fibre theorem](vertical-type-iii-full-fibre-conductor.md), these give

$$
\Delta_k+4M_k-6\delta_k=3k+2>0,
\qquad
\Delta_k+4M_k-8\delta_k=2-k.
\tag{17}
$$

The second expression is negative for $k\ge3$. This shows that the normalization, Gorenstein property, conic geometry, vertical full-fibre conductor, and type-two centre do not by themselves imply the stronger conductor inequality. For those $k$, the ordinary blowup source is singular, so (17) is not a counterexample to the theorem's smooth primitive setting.

## An even index gives a nonprimitive smooth resolution

Suppose $k=2r$. Equation (9) becomes

$$
ej=(\zeta-x^r)(\zeta+x^r).
$$

Blow up the ideal $(e,\zeta-x^r)$. One chart has smooth coordinates $(e,x,\lambda)$ and

$$
\zeta=x^r+e\lambda,\qquad
j=\lambda(2x^r+e\lambda).
\tag{18}
$$

The other has smooth coordinates $(\mu,j,x)$ and

$$
\zeta=\mu j-x^r,\qquad
e=\mu(\mu j-2x^r).
\tag{19}
$$

The exceptional locus is one rational curve $Z$. The Weil divisor defining this ideal is Cartier away from the isolated singular point, so its closure extends the construction to a projective small resolution of $X_k^0$, trivial away from that point. Denote it by $\pi:X_k\to X_k^0$. It is crepant, and $X_k$ is smooth.

The ordinary blowup has $\mathcal O_{X_k^0}(-E_k^0)=I_{B_k}\mathcal O_{X_k^0}$, so its negative exceptional divisor is relatively ample. Its pullback is

$$
E_k=\pi^*E_k^0,
\qquad -E_k\text{ is nef over }Y_k,
\qquad E_kZ=0.
\tag{20}
$$

On the other hand, (11)–(13) give $\nu_*(F_1+F_2)=2C_0$. The general normalized ruling fibre has canonical degree $-2$, and its conductor correction has fibre degree zero. Consequently

$$
E_k^0C_0=-1.
$$

The strict transform of $C_0$ in (18) is smooth and maps isomorphically to $C_0$, so the same intersection holds on $X_k$. The classes of $C_0$ and $Z$ cannot be proportional, proving

$$
\rho(X_k/Y_k)\ge2.
\tag{21}
$$

This is an actual smooth projective-over-affine crepant one-prime morphism with singular centre and a relatively nef negative exceptional divisor. The added small curve prevents it from being a primitive type-III contraction. No claim is made that its exceptional surface has the same normalized conductor data (16) after the small resolution; the full-fibre theorem requires relative ampleness, which is lost in (20).

## Scope of the obstruction

The $k=1$ member is the Brown–Wemyss example computed in [the cE6 note](ce6-singular-centre-conductor-charge.md). The higher members supply an explicit family in which centre complexity grows while the target remains cE$_6$. Smoothness of the ordinary blowup fails at exactly the displayed isolated cA point. For even $k$, repairing smoothness introduces a second contracted numerical direction.

The [ordinary-blowup theorem](primitive-type-iii-ordinary-blowup.md), obtained from Lipman's relative very-ampleness theorem, now rules out a different smooth primitive crepant type-III contraction with the same pair $(Y_k,B_k)$ for $k>1$: any such contraction would be the singular ordinary blowup calculated here. This does not exclude a different embedding or ambient target of the abstract curve $B_k$, and it does not prove that every non-Gorenstein centre is of this monomial form. The family isolates the extra geometric condition that a general conductor inequality must exploit and provides a direct test for any proposed argument that discards smoothness or primitivity.

The polynomial chart identities were checked exactly for $1\le k\le6$ with SymPy through `uv run`; equations (6)–(10) give the symbolic proof for every $k$.
