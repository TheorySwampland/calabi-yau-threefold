# K3 path with point or curve Mori base

Date: 2026-10-27. Status: derived whole-path bound for the specified smooth degeneration route. Both cap MMPs are the ordinary programs with scaling selected by one actual ample divisor on the projective central path. Their final Mori bases may be points or curves. The original cap normals need not be nef, effective, or moving. The proof bounds the terminal del Pezzo models using the joint allocation; it does not assert boundedness for unrestricted terminal del Pezzo fibrations with an anticanonical K3 surface.

## Theorem

Let

$$
X_0=V_-\cup U_1\cup\cdots\cup U_k\cup V_+
\tag{MC1}
$$

be a projective simple normal crossing path with smooth projective components, smooth K3 double surfaces, no triple intersection, and trivial dualizing sheaf. Suppose the caps $V_\pm$ are rationally connected and that $X_0$ has a proper semistable smoothing with smooth total space and strict projective Calabi–Yau general fiber.

Choose one ample rational divisor on $X_0$. Run the ordinary $K$-MMP with scaling of its restriction on each cap. Assume that **each final Mori base has dimension at most one**. Then the Hodge numbers of the smooth fibers are uniformly bounded.

The conclusion permits rigid original caps, repeated root increments, arbitrary smooth internal links, arbitrary gluing isomorphisms, and arbitrarily many zero-defect links. The degree of the chosen ample divisor is not bounded in advance. The theorem extends [the point-base result](k3-path-fano-terminal-bound.md); the new cases are point/curve and curve/curve, including coincident or distinct induced elliptic fibrations on the boundary K3.

## Common datum

Identify the boundary K3 surfaces by the internal orbit correspondences and the actual gluing maps. The [polarized cap MMP](k3-cap-polarized-mmp.md) supplies, on this common smooth K3 $S$,

$$
\begin{gathered}
N_\pm=n_\pm-D_\pm,
\qquad H_\pm=t_\pm n_\pm+B_\pm-E_\pm,\\
D_\pm=\sum_i\Gamma_{\pm,i},
\qquad E_\pm=\sum_i\tau_{\pm,i}\Gamma_{\pm,i},
\qquad 0<\tau_{\pm,i}\le t_\pm,
\end{gathered}
\tag{MC2}
$$

with effective rational increments $\Gamma_{\pm,i}$. The class $B_\pm$ is pulled back from a nef class on the final Mori base. For a point base, it is zero and $n_\pm$ is nef and big. For a curve base, that base is $\mathbb P^1$ and $B_\pm=u_\pm C_\pm$ with $u_\pm\ge0$ and $C_\pm$ the integral nef fiber class on $S$.

The uniform boundary index and coefficient quantization proved in the point-base note apply to every intermediate and terminal model, regardless of the final base dimension:

$$
r=\operatorname{lcm}(1,\ldots,20)=232792560,
\qquad rn_\pm\text{ integral},
\qquad r\Gamma_{\pm,i}\text{ effective integral}.
\tag{MC3}
$$

In particular every nonzero increment coefficient is at least $1/r$. Every divisorial MMP step has a nonzero increment; a contraction to a curve has its strict center on $S$ as a coefficient-one summand, with unchanged normalization genus. These facts retain repetitions of the same root.

Let $F$ be the effective integral total link defect, $L\ge0$ the sum of the actual ruling degrees, and $0\le Z\le LF$ the effective polarization-transport divisor. The [actual link formula](k3-link-polarization-transport.md) is

$$
N_-+N_+=F,
\qquad H_+=H_-+LN_--Z.
\tag{MC4}
$$

Put $\Theta=t_-+t_++L>0$ and $b_\pm=B_\pm/\Theta$. Dividing the joint cap identities by $\Theta$ gives effective representatives

$$
\begin{aligned}
A_-&\equiv n_-+b_--b_+
       =\sum_a\lambda_a c_aC_a,\\
A_+&\equiv n_++b_+-b_-
       =\sum_a(1-\lambda_a)c_aC_a,
\qquad 0\le\lambda_a\le1.
\end{aligned}
\tag{MC5}
$$

The occurrences $c_aC_a$ are the prime summands of each individual cap increment and of $F$. An occurrence in a minus cap increment at wall $\tau$ has $\lambda=(t_++L+\tau)/\Theta$; one in a plus cap increment has $\lambda=(t_+-\tau)/\Theta$; and a link prime of coefficient $c$ has $\lambda=(t_++z/c)/\Theta$, where $0\le z\le Lc$. Thus all original coefficients have complementary allocations and satisfy $c_a\ge1/r$.

The left sides of (MC5) include the uncancelled base classes. They are not discarded or replaced by a common endpoint polarization.

## Terminal class over a curve

Let $f:W\to\mathbb P^1$ be one of the actual terminal del Pezzo fibrations, with Du Val anticanonical boundary $T$ and minimal resolution $\mu:S\to T$. Write $n=\mu^*(T|_T)$ and let $C$ be the fiber class on $S$. Then

$$
C^2=0,
\qquad d=n\cdot C\in\{1,\ldots,9\}.
\tag{MC6}
$$

The generic fiber of $T\to\mathbb P^1$ is a connected anticanonical genus-one curve on a smooth del Pezzo surface. Thus the induced genus-one fibration on the smooth K3 has connected fibers and $C$ is primitive. In particular, two such fiber classes with zero mutual intersection coincide: Hodge index makes them proportional, and primitivity fixes the proportionality.

The normalization proved in the polarized cap note is

$$
\alpha=d-\frac{n^2}{2d},
\qquad q=n+\alpha C,
\qquad q\text{ nef and big},
\qquad q^2=2d^2\le162.
\tag{MC7}
$$

Fix $V\ge162$ bounding the anticanonical volumes of terminal Fano threefolds and canonical weak Fano threefolds. Such a constant follows from [Birkar, Theorem 1.1](https://arxiv.org/pdf/1609.05543), with dimension three and $\epsilon=1$.

For every del Pezzo endpoint under consideration,

$$
n^2\le V,
\qquad \alpha\ge-V/2.
\tag{MC8}
$$

Indeed, if $n^2\le2d^2$, the first assertion follows from $V\ge162$. Otherwise $\alpha<0$ and $n=q+(-\alpha)C$ is nef and big. The effective $\mathbb Q$-Cartier divisor $T=-K_W$ then has nonnegative degree on curves contained in $T$, by the nefness of $n$, and on all other curves, by effectivity. Hence $-K_W$ is nef, and its positive cube $n^2$ makes it big. The weak Fano volume bound applies. The second assertion follows from (MC7) and $d\ge1$.

The denominator of $q$ is also uniform. Since $rn$ is an integral K3 class, $n^2=2a/r^2$ for some integer $a$. As every $d\in\{1,\ldots,9\}$ divides $r$,

$$
\alpha=d-\frac{a}{dr^2},
\qquad Rq\text{ is integral for }R=r^3.
\tag{MC9}
$$

The bound (MC8) alone does not bound how negative $n^2$ can become. The joint allocation supplies that missing direction.

## Point and curve case

Suppose the minus endpoint is a point and the plus endpoint is a curve. Write $a=n_-$, $n=n_+$ and $b_+=xC$, with $x\ge0$. Then (MC5) reads

$$
A_-\equiv a-xC,
\qquad A_+\equiv n+xC.
\tag{MC10}
$$

The nef and big class $a$ has $a^2\le V$. Its positive degree on the nonzero nef isotropic class $C$ is at least $1/r$. Intersecting the first effective representative with $a$ therefore gives

$$
0\le x\le\frac{a^2}{a\cdot C}\le rV.
\tag{MC11}
$$

Intersecting the second with the nef class $q$ in (MC7) gives

$$
0\le q\cdot A_+
=2d^2+d(x-\alpha),
\qquad \alpha\le x+2d\le rV+18.
\tag{MC12}
$$

This upper bound on $\alpha$ is joint: it comes from the other endpoint and the actual polarization transport.

For the coefficient budget, $a\equiv A_-+xC$ already completes the point allocation. Put $\beta=\lceil\max\{0,x-\alpha\}\rceil$ and $Q=q+\beta C$. Then

$$
Q\equiv A_++(\alpha+\beta-x)C,
\qquad \alpha+\beta-x\ge0,
\qquad \beta\le\lceil rV+V/2\rceil.
\tag{MC13}
$$

Thus both allocated divisors are contained in effective representatives of bounded nef and big classes. The integral rounding avoids imposing a denominator bound on the actual scaling ratio $x$.

## Curve and curve case

Write the two primitive fiber classes as $C,D$, and put $b_-=xC$, $b_+=yD$ with $x,y\ge0$. The effective allocated classes are

$$
A_-\equiv n_-+xC-yD,
\qquad A_+\equiv n_++yD-xC.
\tag{MC14}
$$

First suppose $m=C\cdot D>0$. Since $C,D$ are integral, $m\ge1$. Intersect the first class with $C$ and the second with $D$:

$$
ym\le d_-\le9,
\qquad xm\le d_+\le9,
\qquad x,y\le9.
\tag{MC15}
$$

Using $q_-=n_-+\alpha_-C$ and $q_+=n_++\alpha_+D$, nefness and effectivity give

$$
\begin{aligned}
0&\le q_-\cdot A_-
=2d_-^2+d_-(x-\alpha_-)-y(q_-\cdot D),\\
0&\le q_+\cdot A_+
=2d_+^2+d_+(y-\alpha_+)-x(q_+\cdot C).
\end{aligned}
\tag{MC16}
$$

The final terms are nonpositive. Consequently $\alpha_-\le x+2d_-\le27$ and $\alpha_+\le y+2d_+\le27$.

The completions are $Q_-=q_-+\beta_-C$ and $Q_+=q_++\beta_+D$, where $\beta_- =\lceil\max\{0,x-\alpha_-\}\rceil$ and $\beta_+ =\lceil\max\{0,y-\alpha_+\}\rceil$. Their differences from the allocated divisors are effective:

$$
\begin{aligned}
Q_--A_-&\equiv(\alpha_-+\beta_--x)C+yD,\\
Q_+-A_+&\equiv(\alpha_++\beta_+-y)D+xC,
\qquad \beta_\pm\le\lceil9+V/2\rceil.
\end{aligned}
\tag{MC17}
$$

Now suppose $C\cdot D=0$. By primitivity, $C=D=F_S$. Put $z=x-y$, which may have either sign and need not be individually bounded. Then

$$
A_-\equiv n_-+zF_S,
\qquad A_+\equiv n_+-zF_S.
\tag{MC18}
$$

Intersecting with the two normalized nef and big classes gives

$$
\alpha_-\le z+2d_- ,
\qquad \alpha_+\le-z+2d_+,
\qquad \alpha_-+\alpha_+\le36.
\tag{MC19}
$$

Together with (MC8), this bounds each $\alpha_\pm$ above by $36+V/2$. Thus equality of the terminal fiber rays causes no loss of control, even though the original cap normals can have mixed sign.

For the completions take

$$
\beta_-=\lceil\max\{0,z-\alpha_-\}\rceil,
\qquad
\beta_+=\lceil\max\{0,-z-\alpha_+\}\rceil.
\tag{MC20}
$$

For example, (MC19) implies

$$
z-\alpha_-\le2d_+-\alpha_+-\alpha_-\le18+V.
\tag{MC21}
$$

The same bound holds for $-z-\alpha_+$. Hence $\beta_\pm\le\lceil18+V\rceil$, and $Q_\pm=q_\pm+\beta_\pm F_S$ dominate $A_\pm$ by effective fiber multiples.

## Joint bound on the terminal polarization

The preceding cases establish the uniform bound

$$
-V/2\le\alpha\le A_0,
\qquad
A_0=\max\{rV+18,\ 36+V/2\}
\tag{MC22}
$$

at every curve endpoint. In particular its unnormalized cube is bounded on both sides:

$$
-18A_0\le n^2=2d(d-\alpha)\le V.
\tag{MC23}
$$

The lower bound is the part that fails to follow from the individual normalized class $q$ alone.

We now construct an ample divisor on the actual terminal threefold. Write $F_W=f^*(\mathrm{point})$ and choose the fixed positive integer

$$
m_0=1+\lceil2A_0\rceil,
\qquad P=r(T+m_0F_W).
\tag{MC24}
$$

Then $P$ is Cartier by (MC3), and both $P$ and $P-K_W$ are ample.

Here is the ampleness argument, including higher-dimensional subvarieties. For a rational number $c>\max\{0,\alpha\}$, put $T_c=T+cF_W$. Its pullback restriction to the boundary is $q+(c-\alpha)C$. It has positive degree on every curve not contracted by $\mu:S\to T$: horizontal curves have positive $C$-degree; noncontracted vertical curves have positive $n$-degree by relative ampleness of $-K_W$. Its square is $2d(d+c-\alpha)>0$. Thus $T_c|_T$ is ample by the surface Nakai–Moishezon criterion.

Every ambient vertical curve has positive $T_c$-degree by relative ampleness. Every horizontal curve outside $T$ has nonnegative $T$-degree and positive $F_W$-degree. Hence $T_c$ is nef and positive on every curve. Its square is positive on every vertical surface, again by relative ampleness. For a horizontal prime surface $R\ne T$,

$$
T_c^2\cdot R
=T_c\cdot T\cdot R+c\,T_c\cdot F_W\cdot R>0:
\tag{MC25}
$$

the first term is nonnegative because $T\cdot R$ is an effective one-cycle, and the second is positive because $F_W\cdot R$ is a nonzero effective vertical curve. The boundary surface was already handled. Finally

$$
T_c^3=n^2+3cd=2d^2+d(3c-2\alpha)>0.
\tag{MC26}
$$

The threefold Nakai–Moishezon criterion proves that $T_c$ is ample. It applies to (MC24) since $m_0>\max\{0,\alpha\}$. Also

$$
P-K_W=(r+1)\left(T+\frac{rm_0}{r+1}F_W\right),
\qquad \frac{rm_0}{r+1}\ge\frac{m_0}{2}>\max\{0,\alpha\},
\tag{MC27}
$$

so $P-K_W$ is ample as claimed.

The effective basepoint-free theorem makes $1536P$ globally generated: apply [Fujino, Theorem 1.1 and Remark 1.2](https://www.math.nagoya-u.ac.jp/~fujino/effective4.pdf) with dimension three, boundary zero, and $a=1$. The constant is $2^{4}4!(1+3)=1536$. Next [Fujino, Lemma 7.1](https://www.math.kyoto-u.ac.jp/~fujino/Fujita-type4.pdf) makes

$$
H_W=6144P
\quad\text{very ample},
\qquad
H_W^3\le(6144r)^3(V+27m_0).
\tag{MC28}
$$

That lemma is in arbitrary dimension despite the paper's surface title: an ample globally generated Cartier divisor $D$ with $D-K_W$ nef and big has $4D$ very ample here. Its positivity hypothesis holds for $D=1536P$ because $P$ and $P-K_W$ are ample.

Bounded degree in a very ample embedding gives a bounded projective family of integral varieties; see the dimension-independent statement [Tanaka, Proposition 5.3](https://arxiv.org/pdf/1905.00143v4). Therefore the **actual joint terminal del Pezzo models** belong to a bounded projective family. Their ordinary Betti numbers are uniformly bounded by constructibility of proper cohomology. Combining them with the bounded point-base Fano class, fix $B_T$ bounding $b_3$ of every terminal model in this theorem.

This argument controls all terminal topology. It does not assume that the 24-Euler budget of the elliptic K3 detects every singular del Pezzo fiber, and it does not replace a fixed boundary by a fictitious moving half-boundary.

## Coefficient and genus budget

Choose uniform constants

$$
\begin{gathered}
R=r^3,
\qquad J=\lceil rV+V+18\rceil,
\qquad D_0=\max\{V,\ 162+18J\},\\
M_0=2\cdot9691\,R D_0,
\qquad G_0=M_0+4rD_0.
\end{gathered}
\tag{MC29}
$$

In all three endpoint combinations, each allocated divisor $A_\pm$ in (MC5) is part of an effective real-divisor representative of a nef and big class $Q_\pm$ with $RQ_\pm$ integral and $Q_\pm^2\le D_0$. For a point endpoint the completion is its terminal normal. For a curve endpoint it is one of the classes constructed in (MC13), (MC17), or (MC20). The additional terms are effective fibers, chosen as actual effective divisors on $S$.

The [K3 coefficient lemma](k3-path-fano-terminal-bound.md) bounds the coefficient sum of an effective real divisor numerically equivalent to a nef and big class $Q$ by $9691R Q^2$ when $RQ$ is integral. Its inverse-Cartan argument controls all null-root multiplicities. Since the two allocated coefficients of each original occurrence add to $c_a$, it gives

$$
\sum_a c_a\le M_0.
\tag{MC30}
$$

For genus, assign each occurrence to a side with allocation weight at least $1/2$. Its allocated coefficient is at least $c_a/2\ge1/(2r)$. For that side's completion $Q$, this implies $Q\cdot C_a\le2rQ^2$. Hodge index and adjunction, exactly as in the accepted genus lemma, give

$$
\sum_a c_a g(\widetilde C_a)
\le M_0+2r(Q_-^2+Q_+^2)
\le G_0.
\tag{MC31}
$$

Negative prime curves are rational roots; normalization genus is used for the other curves. No bound on $Q_-\cdot Q_+$ is required. Both budgets count every cap increment and all link defects, with repetitions retained.

## Whole-path topology

The terminal-MMP topology argument of [the point-base theorem](k3-path-fano-terminal-bound.md) applies unchanged to the birational parts of these programs. Every model stays smooth off its Du Val K3 boundary; the link calculation gives $0\le b_3-Ib_3\le19\cdot119$. A curve contraction adds twice the normalization genus to $IH^3$, a small flip preserves $IH^3$, and a point contraction has an absolute Euler bound depending on its source depth. These assertions concern the link and intersection complex, and impose no bound on the threefold Milnor number.

Every divisorial step consumes at least $1/r$ of (MC30), so the total number of divisorial steps is at most $rM_0$. Starting from a smooth cap, MMP depth is at most the number of preceding point contractions. Define

$$
Q_0=\max_{0\le d\le\lceil rM_0\rceil}D'_d+2+19\cdot119,
\tag{MC32}
$$

where $D'_d$ is the source-depth bound in Chen's point-contraction proposition, as used in the point-base note. Let $G_{\mathrm{cap}}$ and $G_{\mathrm{link}}$ be the respective parts of the weighted genus budget. The initial smooth caps satisfy

$$
\begin{gathered}
b_2(V_-)+b_2(V_+)\le4+rM_0,\\
b_3(V_-)+b_3(V_+)\le2B_T+2G_{\mathrm{cap}}+rM_0Q_0,
\qquad G_{\mathrm{cap}}+G_{\mathrm{link}}\le G_0.
\end{gathered}
\tag{MC33}
$$

The first line uses rational connectedness and the fact that a terminal point-base model has Picard number one while a terminal curve-base model has Picard number two.

For an internal link write $b_2(U_j)=23+a_j$ and $b_3(U_j)=2g_j$. The [smooth-link divisor budget](link-divisor-budget.md) gives $\sum_j a_j\le M_0$ and $\sum_jg_j\le G_{\mathrm{link}}$. The difference-of-restriction map has rank $22k+\kappa$ for some $0\le\kappa\le22$. Hence the [semistable path formula](link-topology-projectivity.md) gives

$$
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le3+(r+1)M_0,\\
h^{2,1}(X_t)&\le B_T+G_0+\tfrac12rM_0Q_0+21.
\end{aligned}}
\tag{MC34}
$$

All constants are uniform. The unrestricted number $k$ cancels in the cohomological formula, so no contraction or new smoothing of a shortened central path is needed.

## Scope

The new geometric step is the joint upper bound on the fiber-normalization coefficient $\alpha$. It controls the negative anticanonical cube and produces a bounded very ample divisor on each actual terminal del Pezzo threefold. The effective completions then bound both repeated-root charge and normalization genus, allowing the existing terminal-MMP and link topology arguments to finish the entire path.

The precise program hypothesis remains essential: both ordinary cap MMPs selected by one actual ample central polarization must end over points or curves. A final Mori base of dimension two, and a reduction of arbitrary strict projective Calabi–Yau threefolds to this degeneration class, remain outside the theorem.
