# A finite canonical endpoint from contracted adjoint excess

Date: 2026-10-28. Batch: the next exploration after `rc-canonical-surface.md`, which remains unchanged. Status: a new conditional finite-model construction and source boundedness deduction, with proofs below and pending separate mathematical review. The vanishing condition in the theorem is not proved for every actual canonical field.

## Result

Retain the original jet system and its actual adjoint space

$$
U\subseteq A\subseteq H^0(X,H),
\qquad
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X),
\tag{1}
$$

on the smooth strict Calabi–Yau source $X$. Let a general pencil in $U$ have parameter $t$. Assume $R$ is rationally connected and $2\le d=[F:R]\le4$, as in the general-type geometric-genus-zero sector of [rc-canonical-surface.md](rc-canonical-surface.md). Section atomicity supplies the absence of a fixed prime in both $A$ and the general pencil.

The construction below gives a smooth target model $Q$ of the **same** field $R$, a smooth common source resolution

$$
\pi:W\to X,\qquad q:W\to Q,
$$

and effective divisors $C$ on $Q$ and $Z$ on $W$ such that

$$
\boxed{K_W^{\Omega}=q^*C+Z,\qquad
h^0(Q,mC)=1\quad(m\ge0).}
\tag{2}
$$

Here $K_W^{\Omega}$ is the actual zero divisor of the pulled-back nowhere-zero form $\Omega_X$. The divisor $C$ is obtained by principalizing the original pencil inside the actual $A$-image. It is not an arbitrary auxiliary boundary. The effective $Z$ is the remaining adjoint excess.

**Theorem.** If

$$
\boxed{q_*Z=0,}
\tag{3}
$$

there is a projective normal model $Q_0$ of $R$ and a finite projective morphism

$$
\boxed{p_0:V_0=\operatorname{Norm}_F(Q_0)\longrightarrow Q_0,
\qquad \deg p_0=d,}
\tag{4}
$$

such that

* $V_0$ is canonical and $K_{V_0}^{\Omega}=0$ is Cartier.
* Every prime divisor of $V_0$ is represented on the original smooth $X$: $X\dashrightarrow V_0$ extracts no prime divisor.
* The ordinary averaged branch divisor $\Delta_0$ makes $(Q_0,\Delta_0)$ a $1/d$-lc rationally connected log Calabi–Yau pair, with $d(K_{Q_0}+\Delta_0)\sim0$ and all positive coefficients at least $1/d$.
* The original sources satisfying (3) are uniformly birationally and Hodge bounded by the established finite canonical RC endpoint argument.

Condition (3) permits nonzero excess on a resolution, provided all its components map to curves or points of $Q$. It does not require $Z=0$, a smooth finite source model, or an equivariant smooth resolution. It includes vertical excess as well as excess dominating the pencil base; vanishing on a geometric generic fibre alone does not imply (3).

The target operation is an ordinary effective-boundary log MMP. It contracts $C$ because its adjoint has Kodaira dimension zero, after (3) supplies the required uniformly klt pair. Rigidity of $C$ by itself would not justify this operation.

## Input and model convention

The original adjoint-ideal and complete canonical-field identities are those of [jet-adjoint-section-field.md](jet-adjoint-section-field.md). The available bounded birational target field is recorded in [rc-canonical-surface.md](rc-canonical-surface.md); the present construction can use a common resolution of that model and the actual $A$-image. Such a common resolution is not asserted to remain in a bounded family.

The ordinary effective klt minimal-model and abundance inputs are used in the same accepted scope as [the preceding canonical finite-source argument](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair): the supplied [ordinary-pair corollary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) and [log abundance theorem](../input/openai/log-abundance/sections/introduction.tex), both dated 2026-09-24. No new audit of them is made.

The bounded-endpoint step uses [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6 and Corollary 5.2](https://arxiv.org/pdf/1804.09127). The nonzero-boundary case is log bounded modulo flops; the zero-boundary case uses its bounded global index. The transfer from a bounded target model to an integral movable source divisor is the established argument in [cubic-residual-bound.md](cubic-residual-bound.md#source-movable-volume-and-hodge-bound), whose canonical, nonextracting source hypotheses are explicitly produced here.

## Principalizing the actual pencil downstairs

Let $T_A$ be the projective image of the actual section space $A$, and normalize it. Its function field is $R$. Pulling back $\mathcal O_{T_A}(1)$ gives a generated ample Cartier line bundle on the normalization. Choose a smooth projective resolution $Q$ which also principalizes the base ideal of the chosen general pencil $\langle s_0,s_1\rangle\subset U$.

Let $L$ be the pulled-back image line bundle. Its actual pencil base ideal is now $\mathcal O_Q(-C)$ for an effective Cartier divisor $C$, and the residual two sections define a morphism $f:Q\to\mathbf P^1$. Thus

$$
\boxed{L\sim F_Q+C,\qquad F_Q=f^*\mathcal O_{\mathbf P^1}(1).}
\tag{5}
$$

Take a smooth common resolution $W$ of $X\dashrightarrow Q$, further resolving the relevant base ideals. Let $B_A$ and $B_P$ be the divisorial base ideals on $W$ of the actual space $A$ and the chosen pencil, respectively. Their moving systems are pullbacks from $Q$, so

$$
\pi^*H=q^*L+B_A,
\qquad
B_P=B_A+q^*C.
\tag{6}
$$

This is an equality of pulled-back ideals, not merely of coefficients at the generic points of target divisors. Since the systems on $X$ have no fixed prime, both $B_A$ and $B_P$ are $\pi$-exceptional. Therefore

$$
q^*C=B_P-B_A\ge0
\quad\text{is supported on }\pi\text{-exceptional divisors}.
\tag{7}
$$

For a general pencil, its generic member is also in the general-member open set of $U$. The two log-resolution descriptions of the same adjoint ideal give

$$
\operatorname{Adj}_X(S)
=\mathcal J(\mathfrak b_U)
=\mathcal J(\mathfrak b_P)
$$

for such a member $S$. Consequently every section of $A$ satisfies the valuation inequality

$$
B_A\ge B_P-K_{W/X}.
$$

Thus the actual divisor

$$
\boxed{Z=K_{W/X}-B_P+B_A=K_W^{\Omega}-q^*C}
\tag{8}
$$

is effective. It is also $\pi$-exceptional. The use of a general pencil is necessary here; an arbitrary special two-section ideal is not substituted for $\mathfrak b_U$.

## Rigidity and its precise limitation

Let $h\in R$ represent a rational section of $\mathcal O_Q(mC)$. Then

$$
\operatorname{div}_W(h)+m q^*C\ge0.
$$

Because the possible poles are $\pi$-exceptional, the function $h$ has no divisorial pole on smooth $X$. It is therefore regular on projective $X$, hence constant. This proves

$$
\boxed{H^0(Q,\mathcal O_Q(mC))=\mathbf C,
\qquad \kappa(Q,C)=0.}
\tag{9}
$$

On a general pencil fibre $\Sigma$ of $Q$, however, (5) gives

$$
\boxed{C|_\Sigma=L|_\Sigma=H_\Sigma,}
\tag{10}
$$

where $H_\Sigma$ is the actual canonical-image polarization. In the general-type image sector it satisfies $H_\Sigma^2\ge2p_g-4$. Thus the rigid global divisor can retain the entire large image polarization on the generic surface. Equation (9) alone supplies no upper bound for $C|_\Sigma\cdot K_{\Sigma,\min}$.

The same construction with the full $U$-space first gives its own rigid fixed divisor; the chosen-pencil $C$ includes the further base divisor of two residual sections. Passing from the resolved actual image to a different bounded birational target does not automatically preserve this rigidity: a pushed divisor can gain sections when exceptional conditions are discarded.

## The norm boundary separates ramification and extraction

Take the Stein factorization

$$
W\xrightarrow{b}V\xrightarrow{p}Q,
\qquad V=\operatorname{Norm}_F(Q),
\qquad \deg p=d.
\tag{11}
$$

Let $E_V=\operatorname{div}_V\Omega_X$. It is effective, since the order of $\Omega_X$ at any divisorial valuation $v$ of $F$ is $A_X(v)-1\ge0$. At a target prime $D$, write $r_i,f_i$ for the ramification indices and residue degrees of its extensions $v_i$ to $F$, and set $a_i=A_X(v_i)-1$. Then

$$
\sum_i r_if_i=d.
$$

Define the ordinary averaged branch divisor and the discrepancy-weighted extraction divisor by

$$
\Delta=\frac1d p_*R_p,
\qquad \mathcal E=\frac1d p_*E_V.
\tag{12}
$$

Their coefficients are

$$
\Delta_D=\frac1d\sum_i f_i(r_i-1)
=1-\frac1d\sum_i f_i,
\qquad
\mathcal E_D=\frac1d\sum_i f_i a_i.
\tag{13}
$$

Thus $\Delta$ is effective, and its positive coefficients lie in $\{1/d,\ldots,(d-1)/d\}$. The support of $\mathcal E$ consists exactly of target primes carrying some extension valuation exceptional over $X$.

Choose a rational top form $\omega$ on $Q$, put $K_Q=\operatorname{div}\omega$, and write $p^*\omega=u\Omega_X$. The norm formula gives

$$
\boxed{d(K_Q+\Gamma)=\operatorname{div}\operatorname{Nm}_{F/R}(u),
\qquad \Gamma=\Delta-\mathcal E.}
\tag{14}
$$

For every divisorial valuation $w$ of $R$, extending it to $v_i$ in $F$ gives the averaged discrepancy identity

$$
\boxed{A_{Q,\Gamma}(w)=\frac1d\sum_i f_i A_X(v_i)\ge\frac1d.}
\tag{15}
$$

For example, if $k_w$ is the order of $\omega$ at $w$, then $v_i(u)=r_i(k_w+1)-A_X(v_i)$; taking the field norm proves (15). The boundary $\Gamma$ can be negative. Effectiveness of $\Delta$ alone does not yet imply that $(Q,\Delta)$ is klt.

Pushing (8) to $V$ and then to $Q$ gives a sharper decomposition:

$$
E_V=p^*C+b_*Z,
\qquad
\boxed{\mathcal E=C+\frac1d q_*Z,
\qquad
\Gamma=\Delta-C-\frac1d q_*Z.}
\tag{16}
$$

At a prime $D$, this reads $a_i=r_i c_D+z_i$ with $z_i\ge0$. If any sheet $v_i$ is a prime of smooth $X$, then $a_i=0$, forcing $c_D=0$. Therefore every target divisor with a represented sheet and an extracted sheet has all its extraction contribution in $q_*Z$. Conversely, $q_*Z$ can also contain divisors all of whose sheets are extracted; it is not identified only with mixed-sheet support.

Any prime in $\operatorname{Supp}\mathcal E$ is uniruled: an exceptional divisor over a smooth threefold is birationally ruled, and its generically finite image has the same uniruledness property. Its ruling need not be vertical over the pencil base. Hence the curves obtained by intersecting it with a general pencil fibre need not be rational, and uniruledness does not bound their canonical degree.

For comparison with the preceding branch inequality, on a common smooth generic surface model and with $A$ the pullback of the minimal target canonical class, (14) gives

$$
\boxed{\mathcal E|_\Sigma\cdot A
=K_{\Sigma,\min}^2+\Delta|_\Sigma\cdot A.}
\tag{17}
$$

If $B$ is the reduced branch curve, then

$$
B\cdot A\le d\left(\mathcal E|_\Sigma\cdot A-K_{\Sigma,\min}^2\right).
\tag{18}
$$

Thus a bound for discrepancy-weighted horizontal extraction would bound the desired branch degree. Equations (9)–(10) do not provide such a bound.

## Contracted excess gives a canonical Stein source

Now impose (3). Because $p$ is finite and $Z$ is effective, it is equivalent to $b_*Z=0$. Equation (16) gives the actual canonical divisor identity

$$
\boxed{K_V^{\Omega}=E_V=p^*C.}
\tag{19}
$$

It is Cartier. Equation (8) becomes

$$
K_W^{\Omega}=b^*K_V^{\Omega}+Z,
$$

with effective $b$-exceptional $Z$. Thus $V$ is canonical. It is birational to $X$, so $\kappa(V)=0$.

For a fixed $Q$ and $C$, condition (3) is unchanged by taking a higher common resolution: the additional relative canonical divisor maps to codimension at least two in $Q$. Equivalently it is the vanishing of the effective divisor $E_V-p^*C$ on the finite Stein model. This avoids imposing vanishing of arbitrary resolution discrepancies.

## The effective averaged branch pair becomes uniformly klt

This is the step which supplies the actual target operation. Since $K_V^{\Omega}=p^*C$, every valuation $v_i$ of $F$ over a valuation $w$ of $R$ satisfies

$$
\boxed{A_X(v_i)=A_V(v_i)+r_i\operatorname{ord}_w(C).}
\tag{20}
$$

Indeed both sides compute the order of the fixed form $\Omega_X$ on a common resolution, once its Cartier divisor on $V$ is pulled back. By (16), $\Gamma=\Delta-C$ under (3). Combining (15), (20), and $\sum_i r_if_i=d$ therefore gives

$$
\begin{aligned}
A_{Q,\Delta}(w)
&=A_{Q,\Gamma}(w)-\operatorname{ord}_w(C)\\
&=\frac1d\sum_i f_i A_V(v_i)
\ge\frac1d.
\end{aligned}
\tag{21}
$$

Thus $(Q,\Delta)$ is an ordinary effective $1/d$-lc, hence klt, pair. The norm relation becomes

$$
\boxed{K_Q+\Delta\sim_{\mathbf Q}C,
\qquad \kappa(Q,K_Q+\Delta)=0.}
\tag{22}
$$

The pair has now acquired the hypotheses which rigidity alone did not supply. No equality of individual ramification indices was used.

## A nonextracting target program removes the pencil divisor

Run the accepted ordinary effective-pair program for $(Q,\Delta)$ to a projective good minimal model $(Q_0,\Delta_0)$. This is a sequence of divisorial contractions and flips; it extracts no target prime divisor. Let $C_0$ be the pushforward of $C$.

The adjoint remains of Kodaira dimension zero. Its semiampleness on the good minimal model gives

$$
K_{Q_0}+\Delta_0\sim_{\mathbf Q}0.
$$

Pushing (22) to $Q_0$ also gives $K_{Q_0}+\Delta_0\sim_{\mathbf Q}C_0$, with $C_0\ge0$. An effective rational divisor rationally linearly equivalent to zero on a projective integral variety is zero. Therefore

$$
\boxed{C_0=0.}
\tag{23}
$$

Every component of $C$ is contracted by this program. Discrepancies do not decrease under the log MMP, so $(Q_0,\Delta_0)$ remains $1/d$-lc. The coefficients of the retained boundary are unchanged. Pushing the norm identity gives the stronger torsion statement

$$
\boxed{d(K_{Q_0}+\Delta_0)\sim0.}
\tag{24}
$$

The field of $Q_0$ is still $R$, so it remains rationally connected. The program is not claimed to preserve the morphism to $\mathbf P^1$. Removing that morphism is compatible with the obstruction noted in the preceding target-model paper: a $K$-trivial source endpoint cannot retain the original general-type pencil as a morphism.

## Normalization introduces no new surviving source prime

Normalize $Q_0$ in $F$ to obtain the finite projective $p_0:V_0\to Q_0$ of degree $d$. A prime divisor of $Q_0$ is represented by a retained prime $D$ on $Q$, since the log MMP extracts no divisors. Its extension valuations in $F$ are consequently the same prime valuations represented in $V$ over $D$.

By (23), such a retained $D$ is outside $\operatorname{Supp}C$. Equation (19) therefore says that every prime of $V_0$ has $\Omega_X$-order zero. Hence

$$
\boxed{K_{V_0}^{\Omega}=0\text{ is Cartier}.}
\tag{25}
$$

For a higher valuation $v$ over $V_0$, its canonical discrepancy is its order on the same form,

$$
a(v,V_0)=\operatorname{ord}_v\Omega_X=A_X(v)-1\ge0.
$$

Thus $V_0$ is canonical. At an actual prime of $V_0$, order zero means $A_X(v)=1$. Over smooth $X$, exceptional prime valuations have log discrepancy at least two. Therefore that prime is represented on $X$, proving the required nonextraction.

The averaged branch divisor of the actual finite morphism $p_0$ is exactly $\Delta_0$: ramification and residue data at retained divisorial valuations are unchanged. This proves every geometric assertion in (4).

## Application of the finite canonical RC endpoint theorem

The endpoint now has precisely the hypotheses used in [the established finite canonical RC argument](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair): canonical Cartier-$K=0$ source, every source-model prime represented on smooth $X$, finite degree at most four, and a rationally connected target with its quantitative norm pair.

If $\Delta_0>0$, [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6](https://arxiv.org/pdf/1804.09127#page=3) gives a bounded target model $Q'$ isomorphic to $Q_0$ in codimension one, with a very ample Cartier divisor $J$ of uniformly bounded cube. If $\Delta_0=0$, then (24) gives a common torsion index dividing $\operatorname{lcm}(1,2,3,4)=12$, and [the same paper, Corollary 5.2](https://arxiv.org/pdf/1804.09127#page=22) gives the required boundedness modulo flops. The zero-boundary case is not excluded merely from rational connectedness of the singular target.

Normalize $Q'$ in $F$, obtaining $V'\to Q'$. The codimension-one identification preserves all extension prime valuations, so every prime of $V'$ is still represented on $X$. Pulling back $J$ gives an ample generated Cartier divisor on $V'$ with cube $dJ^3$. Its integral movable trace $D$ on smooth $X$ satisfies the established prime-by-prime section identity

$$
R(X,D)=R(V',p'^*J),
\qquad
\boxed{\operatorname{vol}_X(D)=dJ^3\le\text{an absolute constant}.}
\tag{26}
$$

The inherited movable-volume theorem gives uniform birational and Hodge boundedness. This is a conclusion conditional on (3), not an upper bound for the original branch divisor on the original bounded target or for the original selector cube obtained directly from that branch.

## The rational multiplier and the unresolved gate

The proof deliberately does not infer uniform ramification from (19). With a rational target form $\omega$, the identity $p^*\omega=u\Omega_X$ generally has $u\in F^*$, not $u\in R^*$. The actual Hurwitz identity is

$$
R_p=p^*(C-K_Q)+\operatorname{div}_V(u)
$$

under (19). The principal term can have different orders on different sheets. Consequently a pulled-back canonical line bundle does not force equal ramification indices, and no assertion that the normal closure has Kodaira dimension zero follows from this line-bundle identity. The norm operation and the averaged discrepancy calculation (21) are what make the valid log MMP argument work.

The remaining production problem is now the concrete effective divisor

$$
\frac1d q_*Z
=\mathcal E-C.
$$

It records the source canonical discrepancy not accounted for by the actual target pencil base. Mixed represented/extracted sheets can occur only in this remainder, but the remainder can also have pure-extraction support. No argument here makes it vanish universally, bounds its horizontal degree, or contracts it while retaining the quantitative pair properties needed above.

The bounded target model, the uniruledness of extraction support, and the rigidity of $C$ therefore remain insufficient on their own. The new result is the complete conditional operation from contracted adjoint excess to an actual finite nonextracting canonical source endpoint, followed by the already established boundedness theorem. The unrestricted Hodge-bound proposition remains unresolved.
