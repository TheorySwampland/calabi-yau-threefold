# A fibre repair for the mixed cubic boundary

Date: 2026-10-28. Active batch baseline: `bd9e8da`. Status: a new regular-pencil construction, an exact fibre identity, and an effective-boundary construction under a support-separation hypothesis; proofs below are pending separate mathematical review. The support-separation hypothesis is not produced for every source. Negative normal degree alone is not used as a projective contraction theorem.

## Result

Use the actual non-Galois cubic field and the prepared common-factor construction of [cubic-effectivity-production.md](cubic-effectivity-production.md). Suppress its final stars, so that

$$
\pi:W\to X,\qquad q:W\to Q,\qquad
K_W^{\Omega}=q^*C+Z,\qquad C,Z\ge0,
$$

$$
\Lambda=\Delta-\frac13q_*Z,\qquad
\Gamma=\Lambda-C,\qquad
K_Q+\Lambda\sim_{\mathbf Q}C.
\tag{1}
$$

Here $Q$ is smooth and rationally connected, the full branch, canonical-zero and $C$ support is simple normal crossing, and the actual trace functional has no divisorial common factor. The full pullback of $C$ is exceptional over the original smooth Calabi–Yau $X$. In particular $h^0(Q,mC)=1$ for every $m\ge0$.

Write $N=\Lambda^-$ for the negative part. Let $N_{\mathrm{in}}$ and $N_{\mathrm{out}}$ be its parts respectively contained in and outside $\operatorname{Supp}C$, and put

$$
\widehat C=C+N_{\mathrm{in}}.
\tag{2}
$$

The canonical-orbit pencil gives an actual morphism on this prepared target,

$$
j:Q\longrightarrow\mathbf P^1,
\tag{3}
$$

without another target modification. This pencil is generally different from the original jet pencil used to construct $C$.

**Theorem A.** There is a distinguished fibre $F_*=j^*(\infty)$ with the exact divisor identity

$$
\boxed{
F_*=6N+D_0+3D_{\ge1}.
}
\tag{4}
$$

Here $D_0$ is the reduced transposition support with residual profile $(z_r,z_u)=(0,0)$, and $D_{\ge1}$ is the reduced transposition support with residual profile $(0,k)$, $k\ge1$. The other transposition profile $(1,0)$ and both totally ramified profiles are absent from $F_*$.

Every connected component of $F_*$ contains a component of $D_0$ whose coefficient in $C$ is zero. Consequently $N$ contains no whole fibre of the connected Stein factorization of (3). In particular,

$$
\boxed{N\le\tfrac16F_*,\qquad \kappa(Q,N)=0.}
\tag{5}
$$

Over every external negative prime $D$, the distinguished exceptional sheet is an actual degree-one étale sheet along the whole of $D$, not just at its generic point. It identifies $D$ with a smooth exceptional divisor on a smooth projective model birational to $X$. The surface $D$ is birationally ruled and has negative normal degree on a covering family of rational curves.

**Theorem B.** Suppose

$$
\boxed{
\operatorname{Supp}C\cap\operatorname{Supp}N_{\mathrm{out}}=\varnothing.
}
\tag{6}
$$

Then the entire external negative part is fixed in the adjoint system: for every sufficiently divisible $m$,

$$
\boxed{
H^0\bigl(Q,m(\widehat C+N_{\mathrm{out}})\bigr)
=H^0(Q,m\widehat C)=\mathbf C,
\qquad
\kappa(Q,C+N)=0.
}
\tag{7}
$$

The ordinary good log MMP of the actual effective pair $(Q,\Lambda^+)$ therefore produces a model $Q_0$ of the unchanged cubic field with

$$
\boxed{
\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},\qquad
3(K_{Q_0}+\Gamma_0)\sim0.
}
\tag{8}
$$

Its boundary is the actual canonical norm boundary. Thus (6) gives an effective-model sector allowing external mixed sheets, extending the preceding sector where $N_{\mathrm{out}}=0$. In particular, $C=0$ is sufficient for this effective-model conclusion.

The conclusion does not assert that the finite normalization of $Q_0$ is canonical, or that reverse zero components disappear. Combining it with either source criterion in [reverse-branch-production.md](reverse-branch-production.md) gives the already established Hodge-bound consequence in that combined sector. The unrestricted cubic and Calabi–Yau Hodge problems remain unresolved.

## Input and distinction

The finite-duality common-factor operation, its all-valuation extension, and its remaining residual profiles are inherited from [the preceding cubic construction](cubic-effectivity-production.md). They are not re-audited here. The new argument uses the trace relation on the full normal closure, including its behaviour at intersections, rather than applying the divisorial table independently at each prime.

The local covering input is the tame Kummer description after normal-crossing preparation, already used there from [Abramovich–Denef–Karu, Lemma 3.3](https://personal.math.ubc.ca/~karu/papers/weaktor.pdf). The fibre intersection argument below includes its needed matrix proof; the standard formulation is [Brosnan, *Algebraic Surfaces*, Lemma 3.33 and Corollary 3.34](https://math.umd.edu/~pbrosnan/notes/Surfaces/sect0025.html). The free-curve implication used only for the negative-normal statement is the deformation argument in [Araujo–Kollár, *Rational Curves on Varieties*, §3](https://arxiv.org/pdf/math/0203173).

The ordinary effective-pair minimal-model and abundance inputs have the same accepted scope as in [rc-branch-production.md](rc-branch-production.md). No additional theorem about a signed-boundary MMP is invoked.

## A trace unit equation resolves the orbit pencil

Let $L/R$ be the $S_3$ normal closure and let $Y=\operatorname{Norm}_L(Q)$. On $L$, denote the three conjugate source forms by $\Omega_1,\Omega_2,\Omega_3$, with

$$
\Omega_1+\Omega_2+\Omega_3=0.
\tag{9}
$$

They span the standard two-dimensional representation. Their projective ratio is nonconstant: otherwise the representation would preserve one line, contrary to its irreducibility. It defines the canonical-orbit rational map to the line

$$
\mathcal P=\{[x_1:x_2:x_3]\in\mathbf P^2:x_1+x_2+x_3=0\}.
$$

Fix a closed point of $Q$. Take a smooth local Kummer cover extracting common multiples of the branch indices along the prepared normal-crossing coordinates. After passing to a strict local chart, the normal closure splits over this cover. The pullbacks of all three forms are regular top forms. Every divisorial zero is a coordinate divisor: outside the prepared branch, $C$, and pushed excess support, all the source-form orders are zero. Relative to a local top-form generator, write their coefficients as

$$
f_i=u_i\prod_{\alpha}x_\alpha^{a_{i\alpha}},
\qquad u_i\text{ a unit},\qquad a_{i\alpha}\ge0.
\tag{10}
$$

Cancel their common monomial. The remaining three coefficients $g_i$ still sum to zero and have no common prime divisor. A prime dividing two would divide the third, so their monomial supports are pairwise disjoint.

At most one $g_i$ can be a nonunit. Indeed, if coordinates $x_\alpha$ and $x_\beta$ divide two distinct $g_i$, reduce the trace equation modulo $(x_\alpha,x_\beta)$. Its third term is a nonzero unit times a monomial in different coordinates, a contradiction in that regular quotient ring. Thus at least two coefficients are units at every point.

Consequently the gcd-divided pencil is regular on the Kummer cover. It descends to $Y$: the subgroup defining its quotient acts trivially on the projective ratios of the forms in $L$. These local morphisms agree with the original rational map on the common dense open set, so they glue to an $S_3$-equivariant morphism

$$
\Phi:Y\longrightarrow\mathcal P.
\tag{11}
$$

Taking the finite quotient gives (3), with target $\mathcal P/S_3\simeq\mathbf P^1$. One convenient rational coordinate is

$$
j=
\frac{(x_1^2+x_2^2+x_3^2)^3}{(x_1x_2x_3)^2}.
\tag{12}
$$

Its polar orbit consists of the three distinct points $p_i=(x_i=0)$ on $\mathcal P$. Each has stabilizer of order two, fixing the label $i$ and exchanging the other two labels. The quotient has degree six, and its pole order at each $p_i$ is two.

This proves regularity on the actual prepared finite models. It is not a declaration that a previously unresolved rational pencil was already a morphism on the original smooth source $X$.

## Exact multiplicity of the special fibre

The common $C$ coefficient contributes the same order to all three forms upstairs and cancels in their projective ratio. The remaining divisorial table gives the following orders and fibre multiplicities.

| Cubic profile on $Q$ | Orders on a normal-closure prime after cancelling their common minimum | Full inertia order | Coefficient in $F_*$ |
| --- | --- | --- | --- |
| Identity $(0,0,k)$, $k>0$ | $(0,0,k)$ | $1$ | $2k$ |
| Transposition $(0,k)$, $k\ge0$ | $(0,0,2k+1)$ | $2$ | $2k+1$ |
| Transposition $(1,0)$ | $(0,0,0)$ | $2$ | $0$ |
| Three-cycle $z=0$ or $1$ | $(0,0,0)$ | $3$ | $0$ |

For example, at a reverse transposition prime the form belonging to the unramified cubic sheet has order $2k+1$ upstairs. The other two have order zero. Formula (12) has pole order $2(2k+1)$ upstairs, and division by the full inertia index two gives the target multiplicity $2k+1$.

For the other two ramified rows, all three leading coefficients after gcd cancellation are nonzero. Thus those points are outside the polar orbit. The identity profile with $k=0$ is also absent from the fibre.

On the other hand,

$$
N_D=
\begin{cases}
k/3,&\text{identity }(0,0,k),\ k>0,\\
(k-1)/3,&\text{transposition }(0,k),\ k\ge2,\\
0,&\text{otherwise}.
\end{cases}
\tag{13}
$$

Comparing these coefficients proves (4), including the zero reverse value $k=1$. No coefficient or component-count bound is hidden in that identity.

## The distinguished sheet persists across intersections

Let $D$ be a component of $F_*$. At its generic point exactly one gcd-divided form vanishes; call its label $i$. Its cubic sheet is unramified and has residue degree one. For identity inertia this follows because the unique positive residual coefficient cannot occur in a residue orbit of size greater than one. For transposition inertia it is the fixed sheet.

The morphism (11) takes the closure of this sheet to $p_i$. At any point on it, the local monodromy fixes its value $p_i$. Hence that local monodromy lies in the transposition subgroup fixing label $i$. Its cubic permutation action has a fixed letter. The local cubic algebra therefore has an étale degree-one summand at that sheet, including at intersections with other boundary components.

In particular, with $V=\operatorname{Norm}_F(Q)$, the corresponding reduced prime $E\subset V$ satisfies

$$
\boxed{E\simeq D,\qquad p:V\to Q\text{ is étale along }E.}
\tag{14}
$$

The degree-one identification can also be checked by finite birationality over the normal surface $D$. The étale assertion is stronger and is supplied by the local monodromy argument.

If two components of $F_*$ meet, their distinguished sheets agree on the overlap. On a Kummer chart, different vanishing labels at the same point would give two vanishing gcd-divided coefficients, which the unit-equation argument forbids. Thus the distinguished degree-one sheets glue along each connected component $F_b$ of $F_*$ to an open-and-closed connected component

$$
E_b\subset p^{-1}(F_b),
\tag{15}
$$

and $p$ is étale along all of $E_b$. This statement concerns the complete fibre, not only the union of its negative components.

For an external negative $D$, its distinguished source discrepancy is $k+1\ge2$, so $E$ is exceptional over $X$. Since $V$ is smooth near $E$, resolve $V$ while keeping that neighbourhood unchanged. The resulting smooth projective threefold $\widetilde V$ is birational to $X$, and $E\simeq D$ remains a smooth divisor on it.

An exceptional divisor over a smooth threefold is birationally ruled: extract its valuation by smooth blowups and use the projective-bundle description of the exceptional divisor when it first appears. Choose a covering family of smooth rational curves $\ell\subset E$ with $N_{\ell/E}$ nef, using ruling fibres on a minimal ruled surface, or general lines on a minimal $\mathbf P^2$ model.

If $E\cdot\ell\ge0$, both terms in

$$
0\longrightarrow N_{\ell/E}
\longrightarrow N_{\ell/\widetilde V}
\longrightarrow \mathcal O_\ell(E)
\longrightarrow0
$$

are nef. Hence $T_{\widetilde V}|_\ell$ is nef and $\ell$ is a free rational curve in $\widetilde V$. Its deformations cover an open subset of $\widetilde V$. This would make a variety birational to the Calabi–Yau $X$ uniruled, contradicting the existence of its nonzero pluricanonical form. Therefore

$$
\boxed{D\cdot\ell=E\cdot\ell<0.}
\tag{16}
$$

This proof avoids assuming that $V\dashrightarrow X$ is already a morphism near $E$, or identifying the normal bundle with one on an unresolved rational graph.

## Every connected special fibre has a represented positive component

Take the connected Stein factorization

$$
Q\xrightarrow{f}B\longrightarrow\mathbf P^1
$$

of (3). Let $F_b$ be a fibre of $f$ above the special value. The distinguished component $E_b$ from (15) is a connected component of the fibre of $V\to B$. In the Stein factorization of that latter morphism, it is the support of a fibre over a point $b'$ on a normal projective curve $B'$. Notice that $\mathbf C(B')\subset F$.

Suppose that every distinguished prime of $E_b$ were exceptional over $X$. Its source form then has positive order along every component of $E_b$. Since $V$ is smooth near $E_b$, the form also has positive order at every divisorial valuation with centre there: the pullback of its effective zero divisor has positive order and the relative canonical contribution over a smooth variety is nonnegative.

Resolve $V$ and its rational map to $X$. Every prime in the full fibre above $b'$ on this resolution is therefore exceptional over $X$. Choose a nonconstant rational function on $B'$ with its only pole at $b'$; Riemann–Roch supplies one after increasing the allowed pole order. Its pullback to $F$ has poles only on divisors exceptional over $X$. It is consequently regular on the projective smooth $X$, a contradiction.

Thus some distinguished prime of $E_b$ is represented on $X$. If $c_D$ is the coefficient of $C$, its source-form order on the distinguished sheet is

$$
c_D+k
$$

in both the identity and reverse-transposition notation. A special identity prime has $k>0$, and a reverse prime with $k\ge1$ also has positive order. The only represented possibility is therefore

$$
\boxed{D\subset D_0,\qquad c_D=0.}
\tag{17}
$$

This proves the asserted positive complement in every connected special fibre. In particular neither $N$ nor $N_{\mathrm{out}}$ contains a whole fibre of $f$.

The full-fibre argument is needed here. Knowing only that the fibre has some component outside a chosen negative divisor would not show that this component is represented on $X$; conversely, ignoring divisors created over codimension-two centres would not justify the pole argument. Smoothness of $V$ along the distinguished complete component controls those higher valuations.

## A fixed-part lemma for separated vertical support

The following elementary lemma supplies the operation in Theorem B.

**Lemma.** Let $f:Q\to B$ be a morphism from a smooth projective threefold to a smooth curve with connected fibres. Let $P\ge0$ be a rational divisor containing no whole fibre and supported on finitely many fibres. Let $A\ge0$ be a rational divisor with

$$
\operatorname{Supp}A\cap\operatorname{Supp}P=\varnothing.
$$

Then, for every sufficiently divisible $m$,

$$
H^0(Q,m(A+P))=H^0(Q,mA).
\tag{18}
$$

The equality uses the natural inclusion, or equivalently removes the fixed divisor $mP$ from the linear system.

**Proof.** Intersect with a sufficiently ample general smooth surface $S$. Its restriction to a general connected surface fibre is a connected ample curve, so the induced surface fibration has connected fibres. The curves obtained from distinct fibre components have nonnegative pairwise intersections. If their multiplicities in a whole connected fibre are $\mu_i>0$, their intersection matrix $M$ satisfies

$$
M\mu=0.
$$

Its graph is connected. Equivalently, the intersection identity

$$
\left(\sum_i b_iF_i\right)^2
=-\sum_{i<j}\mu_i\mu_j
\left(\frac{b_i}{\mu_i}-\frac{b_j}{\mu_j}\right)^2
(F_i\cdot F_j)
$$

shows that the whole matrix is negative semidefinite with the fibre vector as its kernel. Every proper principal submatrix is negative definite.

More directly, a proper principal submatrix $M_I$ has the sign property

$$
M_Iv\ge0\quad\Longrightarrow\quad v\le0.
\tag{19}
$$

To see this, extend $v$ by zero on the missing fibre components. If a positive maximum of $v_i/\mu_i$ occurs, the corresponding row is nonpositive because all off-diagonal entries are nonnegative and $M\mu=0$. Equality propagates that same positive maximum along every adjacent component. Connectedness eventually reaches a missing component, where the ratio is zero, a contradiction.

Now take an effective $G\sim m(A+P)$ and write

$$
G=\sum_{i\in I}a_iP_i+G',
$$

where no component of $P$ occurs in $G'$. Write $P=\sum_{i\in I}p_iP_i$. The ample surface may be chosen so that these intersections are proper. Since $A$ is disjoint from $P$, intersecting with each $P_j|_S$ gives

$$
M_I(mp-a)=\bigl(G'|_S\cdot P_j|_S\bigr)_j\ge0.
$$

By (19), $a_i\ge mp_i$ for every $i$. Therefore $G\ge mP$ and $G-mP\sim mA$ is effective. This proves (18). $\square$

Taking $A=0$ and $P=N$ proves $h^0(Q,mN)=1$, hence the second assertion of (5). For the endpoint construction, take $A=\widehat C$ and $P=N_{\mathrm{out}}$. Their supports are disjoint by (6), and the preceding section proves that $P$ omits a component of every relevant connected fibre.

The full pullback of $\widehat C$ is exceptional over $X$, because its support is the same as that of $C$. The same pole argument as for $C$ gives $h^0(Q,m\widehat C)=1$ for sufficiently divisible $m$. The lemma now proves (7).

## The effective ordinary-pair endpoint

The normal-crossing pair $(Q,\Lambda^+)$ is effective and $1/3$-lc: all of its coefficients are at most $2/3$. Its actual adjoint is

$$
K_Q+\Lambda^+
\sim_{\mathbf Q}C+N
=\widehat C+N_{\mathrm{out}}.
\tag{20}
$$

Under (6), its Kodaira dimension is zero by (7). Apply the accepted ordinary good log MMP. It extracts no target prime. On its endpoint, semiampleness and Kodaira dimension zero make the adjoint rationally linearly trivial. Pushing (20) shows that the effective divisor $(C+N)_0$ is rationally linearly trivial, hence zero. Thus every component of $C$ and every negative component is contracted.

Since

$$
\Gamma=\Lambda^+-(C+N),
$$

the retained actual norm boundary is exactly $\Gamma_0=\Lambda^+_0\ge0$. The log MMP preserves the $1/3$ discrepancy lower bound. The original cubic norm identity pushes forward to $3(K_{Q_0}+\Gamma_0)\sim0$, proving (8).

At a retained target prime, $c_D=0$ and the residual table is nonnegative. Consequently every retained extracted normalization prime has source log discrepancy two, just as in the preceding pure-negative completion. It is an ordinary curve-blowup valuation. This divisorial statement does not control all higher valuations or establish canonicality of the finite normalization.

## Why the general contraction remains open

The new regular pencil and (4) make the negative part vertical and rigid. They do not make its sum with the horizontal rigid divisor rigid. If $C$ meets the external negative support, the matrix equation in the lemma acquires the nonnegative term

$$
m\bigl(\widehat C|_S\cdot P_j|_S\bigr)_j,
$$

and (19) no longer forces the whole $mN_{\mathrm{out}}$ into the fixed part. This is exactly where the new repair uses (6).

Likewise, (16) alone does not supply a projective contraction of every mixed component. For a genuine ruling fibre with $D\cdot\ell=-d<0$, adjunction gives $K_Q\cdot\ell=d-2$, whose sign need not be negative. Other boundary components and the horizontal $C$ can change the log-adjoint intersection as well. No extremality or common supporting nef divisor has been constructed in the intersecting case.

The independent kernel-line calculation gives a useful check on the same obstruction. If $\mathcal S=p_*\mathcal O_V$ and $\mathcal L$ is the kernel line of the primitive trace on its trace-free part, multiplication produces the actual cubic order

$$
\mathcal T=\mathcal O_Q\oplus\mathcal L\oplus\mathcal L^2\subset\mathcal S.
$$

For a local generator $u$ of $\mathcal L$, its index is $h=\lambda(u^2)$ and

$$
\operatorname{div}h=q_*Z.
\tag{21}
$$

Indeed, over a target DVR choose a trace-free complement $v$ with $\lambda(v)=1$. In the basis $1,u,v$, both the change-of-basis determinant for $1,u,u^2$ and, up to sign, the determinant of the pairing $\lambda(ab)$ are $h$. Writing the latter as a trace pairing gives valuation $\sum_i f_i z_i$.

The conductor order on normalization sheet $i$ is

$$
e_i\sum_jf_jz_j-z_i.
\tag{22}
$$

This follows from finite duality: the monogenic order's dualizing generator is $\lambda/h$, whereas the residual form has order $z_i$ on the normal sheet. Thus the reverse profile puts conductor $2k$ on the represented ramified sheet, and the identity profile puts conductor $k$ on each represented sheet. Its normalization remains $V$; this order change is not a contraction of the exceptional sheet.

The determinant relation also gives

$$
\mathcal L\sim_{\mathbf Q}-\frac12\Delta-\frac13q_*Z.
\tag{23}
$$

Here one uses $\det\mathcal S=\mathcal L\otimes\omega_Q(-C)$ and the tame discriminant class $-2c_1(\det\mathcal S)=3\Delta$. Substitution from (1) cancels $C$. Accordingly the kernel presentation recovers the special-fibre relation but does not constrain the horizontal term missing from the fixed-part argument.

The remaining general production problem is to control the intersection of $C$ with the external mixed support, or replace the current construction by one where that interaction is controlled. The proved support-separation sector yields an actual effective endpoint; the general value of $\kappa(Q,C+\Lambda^-)$ is still not bounded here.
