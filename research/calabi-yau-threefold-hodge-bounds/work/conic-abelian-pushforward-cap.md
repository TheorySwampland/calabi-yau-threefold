# Conic abelian pushforward cap

Date: 2026-10-27. Status: completed family of smooth conic Mori caps with arbitrary anti-invariant normal term, pending separate mathematical review. It identifies an actual geometric source of the term controlled by the conic Perron argument. The family has bounded topology and is not an unbounded family of Calabi–Yau smoothings.

## Construction

Let $C,E$ be elliptic curves, put $A=C\times E$, and let

$$
j=(-1_C,\operatorname{id}_E),
\qquad
h:A\longrightarrow S=(C/\langle-1\rangle)\times E
\simeq\mathbf P^1\times E.
\tag{1}
$$

The map $h$ is a finite flat branched double cover. Let $R$ be its ramification divisor. If $Q$ is the numerical class of $\{c\}\times E$, then

$$
R=-h^*K_S,
\qquad R\equiv4Q.
\tag{2}
$$

For an arbitrary line bundle $M$ on $A$, set

$$
\mathcal E=h_*M,
\qquad
W=\mathbf P_S(\mathcal E),
\qquad p:W\to S,
\tag{3}
$$

using the convention that $\mathbf P(\mathcal E)$ parametrizes one-dimensional quotients and $p_*\mathcal O_W(1)=\mathcal E$. The bundle $\mathcal E$ has rank two. Evaluation $h^*\mathcal E\to M$ gives a closed embedding

$$
\iota:A\hookrightarrow W,
\qquad
p\iota=h,
\qquad
\iota^*\mathcal O_W(1)=M.
\tag{4}
$$

This includes the ramification points. Locally on $S$, trivialize $M$ on the finite inverse image and write the cover as $\mathcal O_S[u]/(u^2-a)$. The evaluation quotient in the basis $1,u$ is $[1:u]$, whose image is the closed double cover defined by $u^2=a$ in the corresponding affine chart of $\mathbf P^1_S$.

The image is a smooth anticanonical divisor:

$$
\boxed{A\in|-K_W|.}
\tag{5}
$$

Indeed, $A$ has relative degree two, so $A+K_W=p^*D$ for a line bundle $D$ on $S$. Adjunction gives $h^*D\simeq\omega_A\simeq\mathcal O_A$. The map $h^*:\operatorname{Pic}(S)\to\operatorname{Pic}(A)$ is injective. To see this, the norm shows that any kernel element has order dividing two. A nontrivial such element defines a connected étale double cover $S'\to S$ through which $h$ would lift. The lift $A\to S'$ is finite of degree one and hence an isomorphism, since $S'$ is normal. This contradicts the ramification of $h$. Thus $D$ is trivial, proving (5).

## Exact normal

For a double cover, the line-bundle norm gives

$$
h^*\det(h_*M)=M+j^*M-R
\quad\text{in }\operatorname{Pic}(A),
\tag{6}
$$

with additive notation. One can check (6) directly on transition functions: pulling back the norm multiplies a transition function by its conjugate, while $\det(h_*\mathcal O_A)$ pulls back to $-R$.

The projective-bundle canonical formula and (4)–(6) yield

$$
\boxed{N:=\mathcal O_A(A)=M-j^*M+2R,}
\qquad
N+j^*N=4R.
\tag{7}
$$

The conic discriminant is empty because $p$ is a smooth $\mathbf P^1$-bundle. Thus (7) realizes the zero-discriminant case of the [general conic normal identity](rational-abelian-cap-mori-reduction.md#conic-output), with no restriction on the anti-invariant term $M-j^*M$.

For example, take $C=E$, let $\mathcal P$ be the normalized Poincaré bundle on $E\times E$, and put $M_m=\mathcal P^{\otimes m}$. Then $j^*\mathcal P\simeq\mathcal P^{-1}$, and

$$
N_m=2R+2m\mathcal P,
\qquad
N_m\cdot(C\times\{e\})=8,
\qquad
N_m^2=-8m^2.
\tag{8}
$$

Here $c_1(\mathcal P)^2=-2$ and $c_1(\mathcal P)\cdot Q=0$, as follows by representing its class as the diagonal minus the two fibre classes. Consequently the terminal normal square is unbounded below even in this smooth conic family. In particular $2R-N$ is not generally nef: a nonzero anti-invariant class has negative square in this example.

## Actual polarization

The model admits a direct ampleness criterion. Let $t>0$ and let $L$ be an ample rational divisor on $S$. If

$$
P=tA+p^*L,
\qquad H=P|_A=tN+h^*L
\quad\text{is ample on }A,
\tag{9}
$$

then $P$ is ample on $W$. Such $L$ exist for every $t$ and every $M$, by taking a sufficiently large ample divisor on $S$.

A curve inside $A$ has positive $P$-degree by (9). For a curve outside $A$ dominating a curve of $S$, $p^*L$ has positive degree and $A$ has nonnegative intersection. A fibre of $p$ has $A$-degree two. Thus $P$ is nef and positive on every curve. Put $Q_0=p^*L$.

For a surface $T$ dominating $S$, one has $Q_0^2T>0$. For a surface mapping to a curve of $S$, the effective intersection $A\cdot T$ contains a curve dominating that base curve, because $A$ is finite of degree two over $S$. Therefore

$$
P^2T-Q_0^2T=t(P+Q_0)AT>0
\tag{10}
$$

in the latter case, and is nonnegative in the former. For $T=A$, use $H^2>0$ directly. Finally

$$
P^3=t(P^2+PQ_0+Q_0^2)A>0.
\tag{11}
$$

Nakai–Moishezon proves the criterion. Moreover $P-tA=p^*L$ is nef and vanishes exactly on the conic ruling. The polarized minimal model program can therefore end at this very conic contraction, rather than being forced first to a different Mori model. The [boundary blowup ample chamber](boundary-blowup-ample-chamber.md) may then be applied to ordered centre weights below $t$.

## Scope

The map $W\to S$ is a smooth conic Mori fibration, and $W\to E$ is its Albanese map with rational surface fibres. Projective-bundle cohomology gives $q(W)=1$, $h^2(W,\mathcal O_W)=0$, $b_2(W)=3$, and $b_3(W)=4$, independently of $M$. The unbounded normal term in (8) is therefore a genuine local normal phenomenon, not unbounded endpoint topology.

Constructing compatible opposite caps still requires the unweighted normal budget and the actual ample cancellation. The [conic Perron bound](abelian-conic-perron-bound.md) controls that joint problem in its stated nonparallel branch. This construction explains why one cannot discard anti-invariant normal classes or infer a nef majorant $2R-N$ from the conic ramification class alone.
