# The low-degree canonical field and the generated degree-one model

Date: 2026-10-28. Starting state: 7c2b350. Status: new consequences for the actual jet-adjoint field and the generated smooth pencil, with derivations below; pending separate mathematical review. The inherited selector, jet construction, and accepted MMP and abundance results are used at their recorded scope.

## The original jet surface has zero irregularity

Use the original, possibly nonfree, jet construction of [the adjoint-section field theorem](jet-adjoint-section-field.md). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is the stated minimum selector, $U=H^0(X,H\otimes I_Q^m)$, and

$$
A=H^0(X,H\otimes\mathcal J(\mathfrak b)),\qquad
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X).
$$

Exclude the inherited Hodge-sum-$42$ alternative, so that the full $U$-system has three-dimensional image. Resolve its full base ideal by $f:W\to X$ and write $f^*H=M+B$, where the transformed $U$-system generates $M$. Then $M$ is nef and big. A general member $Y$ of that transformed subsystem is smooth and birational to the original generic pencil surface. The restriction sequence and Kawamata–Viehweg vanishing give

$$
H^2(W,\mathcal O_W(-M))
\simeq H^1(W,K_W+M)^*=0.
$$

Since $H^1(W,\mathcal O_W)=H^1(X,\mathcal O_X)=0$, the sequence $0\to\mathcal O_W(-M)\to\mathcal O_W\to\mathcal O_Y\to0$ gives

$$
\boxed{q(Y)=0,\qquad\chi(\mathcal O_Y)=p_g(Y)+1.}
\tag{1}
$$

This holds for the geometric generic surface by base change. It assumes neither normality downstairs nor that the prescribed point singularities account for the entire base ideal. A smooth model $\Sigma$ of the generically finite canonical image also has $q(\Sigma)=0$, by injectivity of pullback of holomorphic one-forms.

## Positive geometric genus makes the volume form descend

Let $k=\mathbf C(t)$ be the pencil field. [Beauville, Theorem 3.1, printed pp. 127–128](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=7) says that the canonical image has geometric genus zero or geometric genus equal to $p_g(Y)$; in the latter case it is canonically embedded and of general type. Assume the latter case. On a smooth projective model $\Sigma/k$ of $R/k$, pullback is an isomorphism

$$
H^0(\Sigma,K_\Sigma)\xrightarrow{\sim}H^0(Y,K_Y),
\tag{2}
$$

because it is injective and the dimensions agree. This statement is defined over $k$ and follows from equality after geometric base change.

Write the original pencil as $s_1-ts_0=0$, with $s_0,s_1\in U\subseteq A$, and choose a nowhere-zero volume form $\Omega_X$. The residue form associated to $a\in A$ is

$$
\omega_a=\frac a{s_0}\frac{\Omega_X}{dt}.
\tag{3}
$$

Choose $a_0$ with nonzero residue. By (2), a two-form $\theta\in\Omega^2_{R/k}$, regular on $\Sigma$, pulls back to $\omega_{a_0}$. Since $s_0/a_0\in R$ and $t\in R$, the rational three-form

$$
\eta=\frac{s_0}{a_0}\,dt\wedge\theta\in\Omega^3_{R/\mathbf C}
$$

pulls back to $\Omega_X$, up to the sign convention for residues. Hence

$$
\boxed{p_g(\Sigma)>0\quad\Longrightarrow\quad
\Omega_X\text{ descends to a rational volume form on }R.}
\tag{4}
$$

This uses the complete canonical space of the actual jet surface. An unrelated geometric surface or a chosen geometric quotient would not supply (2)–(3).

## The target and the remaining extraction

Let $Z$ be any smooth projective model of $R$. Resolve the rational map to obtain a proper generically finite $g:W'\to Z$, with $W'$ smooth and birational to $X$. Its pullback of $\eta$ is regular. If $\eta$ had order $a<0$ at a prime of $Z$, an extension valuation of ramification index $r$ would give pullback order $r(a+1)-1<0$, a contradiction. Thus $\eta$ is regular on $Z$. Pullback of forms and pluricanonical sections gives

$$
\boxed{h^{1,0}(Z)=h^{2,0}(Z)=0,\qquad h^{3,0}(Z)=1,\qquad\kappa(Z)=0.}
\tag{5}
$$

The corresponding forms on $W'$ are those on the strict Calabi–Yau source, and every pluricanonical section space of $W'$ has dimension one. The accepted minimal-model and abundance inputs give a terminal minimal model with $K\sim_{\mathbf Q}0$. The pushed canonical section has an effective divisor numerically equivalent to zero, which must be zero. This model therefore has Cartier trivial canonical divisor.

There is a directional source-prime conclusion. Let $v$ be a prime-divisor valuation on smooth $X$, and $u$ its normalized restriction to $R$. The pullback form has order zero at $v$. If the centre of $u$ on smooth $Z$ had codimension at least two, positive discrepancy and regularity of $\eta$ would give positive pullback order. For a divisorial centre the formula instead gives $0=r(\operatorname{ord}_u\eta+1)-1$. Consequently

$$
\boxed{\text{every prime of }X\text{ maps onto a prime of }Z,\qquad
r=1,\qquad\operatorname{ord}_u\eta=0.}
\tag{6}
$$

This does not make the normalization of a target minimal model in $F$ quasi-étale. That normalization can contain additional primes exceptional over $X$; these can dominate target divisors and carry ramification. No conclusion that the normal closure has Kodaira dimension zero follows. Proposed orbit propagation and rigidity for varying fields remain unproved and are not used.

## The generated smooth pencil has canonical degree one

The separate [generated-canonical image theorem](generated-canonical-image.md) concerns the actual point blowup $a:T\to X$ with

$$
P=a^*H-mE,\qquad A_0=P+K_T,\qquad D=kA_0,\qquad k=1536,
$$

where $P,A_0$ are nef and big and $|D|$ is generated. It proves

$$
\boxed{|K_T+D|\text{ is free and birational},\qquad
|K_S|\text{ is free and birational for general }S\in|D|.}
\tag{7}
$$

Birationality is classical adjoint birationality for a sufficiently large fixed multiple of a nef-big Cartier divisor. Freeness uses $D-E=(k-\tfrac12)A_0+\tfrac12P$, vanishing, and the full restriction system $\mathcal O_{E_i}(b-2)$ on each exceptional plane, where $b=k(m-2)$.

On the resolved pencil, $L'=K_{W'/\mathbf P^1}=\pi^*(K_T+D)+F'$ is itself generated and birational. Its image field is $F$, its degree is $(L')^3$, and its source trace is $2kH$. The exact surface invariants are

$$
q(S)=0,\qquad
\chi(\mathcal O_S)=\frac{k^3V}{6}+\frac{kc}{12}-N\binom b3,\qquad
K_S^2-6\chi(\mathcal O_S)=Nb(b-2)-\frac{kc}{2}.
$$

The inherited recovery identity remains

$$
k^3V=K_S^2+\frac b2\bigl((L')^3-4K_S^2\bigr).
\tag{8}
$$

The recovery loss therefore already occurs with a free birational first relative canonical image. This generated multiple supplies no nontrivial covering degree to reduce. Equation (7) asserts no birationality for the original nonfree $H$-jet adjoint system.

## Remaining core

For the original field, positive geometric genus of the canonical image now produces a genuine Kodaira-dimension-zero target carrying the descended volume form, with the source-prime property (6). Controlling additional extracted primes remains necessary for finite-model or quasi-étale descent. The geometric-genus-zero image case is untreated by (4). For the generated model, canonical degree is exactly one and the multiplicity recovery term (8) persists. No uniform Hodge bound or smaller positive integral movable source divisor follows.
