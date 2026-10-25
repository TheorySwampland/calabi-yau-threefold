# A single movable ray in the radical face

Date: 2026-10-23.

Status: a new rank-one theorem for the radical movable face, uniqueness through arbitrary finite divisorial reduction, and zero-volume-slope transfer to the canonical target by a common resolution. Nef attainment and deformation finiteness remain unproved. Independent mathematical review remains pending.

Continuation: [deformation and nef attainment](general-deformation-ray-attainment.md) proves \(\operatorname{Att}(Y)=\overline{\operatorname{Mov}}(Y)\cap\operatorname{Att}(Y^{\mathrm{gen}})\) under the marked divisor identification. Thus passing to a sufficiently very general deformation cannot give a nef model to a closed movable class that had none originally; the attainment problem for the radical ray remains.

## Result

Work on a smooth projective Calabi–Yau threefold \(X\) in the standing actual-wall setup. Fix an ample integral class \(H\) and a nonzero, nonbig, closed movable class \(D\) with infinitely many negative actual walls. Write

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta>0,
\qquad
\mathcal E_D=\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2<\infty.
\tag{1}
\]

Assume also \(f(t)=\operatorname{vol}(D+tH)=o(t)\). The [finite-energy global theorem](general-global-chamber-selection.md) gives the model-independent form

\[
B_D(U,V)=D_XUV+
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)(V\beta),
\tag{2}
\]

with \(D\in\operatorname{rad}B_D\), and the exact positive quadratic asymptotic

\[
f(t)\sim c t^2,\qquad c=3B_D(H,H)>0.
\tag{3}
\]

**Single-ray theorem.** Under these hypotheses,

\[
\boxed{\overline{\operatorname{Mov}}(X)\cap\operatorname{rad}B_D
=\mathbb R_{\ge0}D.}
\tag{4}
\]

No rational-rank or finite-birational-group assumption is needed for (4). Its key new identity is

\[
\boxed{H_XU^2=
\sum_{\beta\in J_D}W_\beta h_\beta(U\beta)^2}
\quad
\left(U\in\overline{\operatorname{Mov}}(X)\cap\operatorname{rad}B_D\right).
\tag{5}
\]

The right side is finite. Polarization makes the fixed ample Hodge form positive semidefinite on the entire linear span of this movable face; its Lorentz signature then forces dimension one.

Now additionally assume \(\operatorname{Bir}(X)\) is finite. Let \(E_1,\ldots,E_k\) be the finite list of primes in the pseudoeffective radical face from [the divisorial reduction theorem](general-radical-face-attainment.md). Combining that theorem with (4) gives

\[
\overline{\operatorname{Eff}}(X)\cap\operatorname{rad}B_D
=\operatorname{Cone}(D,E_1,\ldots,E_k).
\tag{6}
\]

These generators are linearly independent. The entire face has one irrational movable extremal ray and finitely many rational divisorial extremal rays.

After contracting all the \(E_i\) by the established finite crepant program \(X\dashrightarrow T\), the full descended radical face is

\[
F_T=\mathbb R_{\ge0}D_T.
\tag{7}
\]

Its closed movable lift is unique at every stage of the reduction, regardless of the number of exceptional primes or the rational rank of \(D\). Moreover, for every ample target class \(A\),

\[
\boxed{\operatorname{vol}_T(D_T+tA)=o(t).}
\tag{8}
\]

The proof of (8) uses a common smooth resolution and positive products. It does not postulate a smooth actual-wall system on \(T\), or identify the descended form \(B_T\) with a second derivative of target volume.

## Positivity from movability

For a closed movable class \(U\) on a smooth projective threefold and an ample class \(A\),

\[
AU^2\ge0.
\tag{9}
\]

For an integral linear system without fixed divisors, two sufficiently general members intersect in an effective curve cycle. The same holds for positive combinations of such systems by choosing the members to have no common prime component. Continuity gives (9) on the closed movable cone.

For generic positive \(t\), let \(Y_t\) be the smooth marked model on which \(L_t=D+tH\) is ample, and put

\[
q_t(U,V)=L_{t,Y_t}U_{Y_t}V_{Y_t}.
\]

Small modifications preserve the closed movable cone, so (9) applies to the transform of every fixed movable \(U\):

\[
q_t(U,U)\ge0.
\tag{10}
\]

This global movable-square positivity is the additional ingredient beyond the Hodge inequality on the approaching ray.

## A stronger summable wall moment

Fix \(U\) in the left side of (4), and write \(u_\beta=U\beta\). Split \(J_D\) into the head \(a_\beta>th_\beta\) and the tail \(a_\beta\le th_\beta\). The actual quadratic transport formula and \(B_D(U,U)=0\) give the exact equality

\[
q_t(U,U)
=t\left(H_XU^2-
\sum_{\mathrm{head}}W_\beta h_\beta u_\beta^2\right)
-\sum_{\mathrm{tail}}W_\beta a_\beta u_\beta^2.
\tag{11}
\]

Both the last sum and the left side are nonnegative. Therefore every head sum is at most \(H_XU^2\). The heads increase to \(J_D\) as \(t\downarrow0\), proving

\[
M_U:=\sum_{J_D}W_\beta h_\beta u_\beta^2
\le H_XU^2<\infty.
\tag{12}
\]

This moment has \(h_\beta\), rather than \(a_\beta\), as its coefficient. It has not been assumed: it follows from the fact that \(U\) stays movable on every selected smooth model.

## The mixed curve estimate

Since \(U\in\operatorname{rad}B_D\), both \(B_D(D,U)\) and \(B_D(H,U)\) vanish. Expanding the actual cubic and cancelling these two terms gives

\[
\begin{aligned}
L_{t,Y_t}^2U_{Y_t}
&=\sum_{\mathrm{tail}}W_\beta a_\beta^2u_\beta
-2t\sum_{\mathrm{tail}}W_\beta a_\beta h_\beta u_\beta\\
&\quad+t^2\left(H_X^2U-
\sum_{\mathrm{head}}W_\beta h_\beta^2u_\beta\right).
\end{aligned}
\tag{13}
\]

The new moment (12) and the original energy (1) imply

\[
L_{t,Y_t}^2U_{Y_t}=o(t^{3/2}).
\tag{14}
\]

Here are the estimates. On the tail, \(a_\beta/h_\beta\le t\), so Cauchy–Schwarz gives

\[
\begin{aligned}
\sum_{\mathrm{tail}}W_\beta a_\beta^2|u_\beta|
&\le t^{3/2}\sqrt{\mathcal E_{\mathrm{tail}}M_{U,\mathrm{tail}}},\\
t\sum_{\mathrm{tail}}W_\beta a_\beta h_\beta|u_\beta|
&\le t^{3/2}\sqrt{\mathcal E_{\mathrm{tail}}M_{U,\mathrm{tail}}}.
\end{aligned}
\tag{15}
\]

Both tail moments tend to zero. On the head,

\[
t\sum_{\mathrm{head}}W_\beta h_\beta^3\longrightarrow0,
\tag{16}
\]

because each summand tends to zero and is dominated by the summable term \(W_\beta a_\beta h_\beta^2\). Consequently

\[
t^2\left|\sum_{\mathrm{head}}W_\beta h_\beta^2u_\beta\right|
\le t^2\sqrt{M_U\sum_{\mathrm{head}}W_\beta h_\beta^3}
=o(t^{3/2}).
\tag{17}
\]

The fixed term \(t^2H_X^2U\) has the same required smaller order. Equations (15)–(17) prove (14).

## Two Hodge applications

Hodge index on \(Y_t\), applied with the ample positive vector \(L_t\), gives

\[
0\le q_t(U,U)
\le\frac{(L_{t,Y_t}^2U_{Y_t})^2}{f(t)}.
\tag{18}
\]

Using (3) and (14), the right side is \(o(t)\). Divide (11) by \(t\). Its tail term tends to zero, since

\[
0\le\frac1t\sum_{\mathrm{tail}}W_\beta a_\beta u_\beta^2
\le\sum_{\mathrm{tail}}W_\beta h_\beta u_\beta^2\longrightarrow0.
\tag{19}
\]

The head tends to the full moment in (12). This proves the equality (5).

Let \(G=\overline{\operatorname{Mov}}(X)\cap\operatorname{rad}B_D\). For \(U,V\in G\), apply (5) to \(U,V,U+V\) and polarize:

\[
H_XUV=\sum_{J_D}W_\beta h_\beta(U\beta)(V\beta).
\tag{20}
\]

The series converges by (12) and Cauchy–Schwarz. Equation (20) extends bilinearly to \(S=\operatorname{span}_{\mathbb R}G\), and therefore

\[
H_XR^2=\sum_{J_D}W_\beta h_\beta(R\beta)^2\ge0
\qquad(R\in S).
\tag{21}
\]

The fixed-source ample form \(H_X(-,-)\) has signature \((1,\rho-1)\). A subspace on which such a form is positive semidefinite has dimension at most one. Since \(0\ne D\in G\), the span is exactly \(\mathbb RD\). Pointedness of the movable cone gives (4).

The two Hodge applications have different roles. The moving ample form yields the decay \(q_t(U,U)=o(t)\); the fixed ample form turns the resulting Gram identity into the dimension-one conclusion.

## The full face and arbitrary divisorial reduction

Under finite birational group, the preceding radical-face theorem proved

\[
F:=\overline{\operatorname{Eff}}(X)\cap\operatorname{rad}B_D
=G+\sum_{i=1}^k\mathbb R_{\ge0}[E_i],
\tag{22}
\]

where the \(E_i\) are independent prime classes and their span meets the closed movable cone only at zero. Substituting (4) proves (6), including independence of all its generators.

Along the established crepant program, small modifications identify the relevant cones. At a divisorial step, the quotient form descends and every target movable class has a source movable lift, by the bounded-coefficient argument in [the reduction note](general-radical-face-attainment.md#movable-lift). A radical target class has a radical lift because the exceptional class is radical. Hence the current radical movable cone is always the image of the preceding one.

The image of \(D\) remains nonzero at every step. Therefore that image cone is always the single ray generated by the current transform of \(D\), and the movable lift of each point on the ray is unique. This proves multi-prime uniqueness without asserting that an irrational subspace misses a higher-dimensional rational exceptional span: there is no higher-dimensional movable-face span left to analyze.

After the finite divisorial directions have all been removed, (22) gives exactly (7). The canonical target may remain singular. The descended form and cone statements here are those transported by the already constructed program, not a newly assigned wall geometry.

## Zero slope through a common smooth resolution

Let

\[
\begin{array}{ccc}
&W&\\
p\swarrow&&\searrow q\\
X&&T
\end{array}
\tag{23}
\]

be a common smooth resolution of the entire program. Choose \(p\) as a composition of blowups of smooth centers resolving the rational map. Put

\[
M=P_\sigma(q^*D_T),\qquad N=N_\sigma(q^*D_T).
\tag{24}
\]

The negative part \(N\) is \(q\)-exceptional because \(D_T\) is closed movable; asymptotic divisorial multiplicities at nonexceptional primes agree with those downstairs. The positive part \(M\) is closed movable. These are the movable-transform properties in [Lehmann, Definition 1.4 and Proposition 2.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf), applied on a resolution; the generic-point multiplicity statement also applies to a normal target.

The class \(p_*q^*D_T\) differs from \(D\) only by a real combination of the contracted prime classes \(E_i\), so it lies in \(F\). Pushing forward (24) writes it as the sum of two pseudoeffective classes. Since \(F\) is a face, \(p_*M\in F\); it is also closed movable. Equation (4) therefore gives \(p_*M=cD\).

The program is a birational contraction and extracts no prime divisors. Consequently every \(p\)-exceptional divisor is also \(q\)-exceptional, and pushforward to \(T\) factors through the source numerical quotient. As \(q_*N=0\), one has \(q_*M=D_T\). Since the source image of \(D\) is the nonzero class \(D_T\), it follows that

\[
p_*M=D.
\tag{25}
\]

Moreover,

\[
p^*D-M\text{ is an effective }p\text{-exceptional real divisor}.
\tag{26}
\]

This is the movable form of negativity, and can be seen along the chosen sequence of smooth blowups. At one blowup, write the movable class upstairs as the pullback of its movable pushforward plus \(bE\). Its degree on the general line of an exceptional fiber is nonnegative, while \(E\) has negative degree there, so \(b\le0\). Iterate and pull back the resulting effective exceptional differences. The same argument applies to closed movable classes by approximation.

The source finite-energy expansion gives \(\langle D^2\rangle=0\). Vanishing of a positive product persists under birational pullback; see [Lehmann, Corollary 4.19](https://arxiv.org/pdf/1103.0440#page=19). Thus

\[
\langle(p^*D)^2\rangle=0.
\tag{27}
\]

Monotonicity of positive products and (26) give \(0\le\langle M^2\rangle\le\langle(p^*D)^2\rangle=0\). Removing the negative part preserves the boundary positive product, by [Lehmann, Proposition 4.13](https://arxiv.org/pdf/1103.0440#page=16). Hence

\[
\langle(q^*D_T)^2\rangle=\langle M^2\rangle=0.
\tag{28}
\]

For ample \(A\) on \(T\), \(q^*A\) is big and nef on \(W\). The boundary positive product is the limit along any big perturbing class, by [Boucksom–Favre–Jonsson, Definition 2.10](https://arxiv.org/pdf/math/0608260#page=14). Their [Theorem A](https://arxiv.org/pdf/math/0608260#page=2) therefore gives, for \(g(t)=\operatorname{vol}_W(q^*D_T+tq^*A)\),

\[
g'(t)=3\langle(q^*D_T+tq^*A)^2\rangle\cdot q^*A\longrightarrow0.
\tag{29}
\]

Birational invariance identifies \(g(t)\) with the target volume in (8). The contact remains nonbig, so \(g(0)=0\). Integrating (29) proves (8).

This argument works across the complete reduction without requiring intermediate singular models to have a smooth wall expansion. It uses the boundary positive product and its derivative formula directly; no equality between different numerical-dimension definitions or prescribed power of \(t\) is used.

## Remaining endpoint

The residual canonical geometry has now been narrowed from an arbitrary movable noneffective face to one irrational exposed movable ray. Its lift is unique, and it retains zero first volume slope after any number of the controlled divisorial contractions. The result also shows that the original radical pseudoeffective face is generated by that ray together with finitely many independent exceptional primes.

There is still no proof that the target ray is nef on a marked model, rational, or actually effective. Equation (8) does not provide an \(O(t^2)\) estimate on the target, and \(B_T\) has not been identified with its volume Hessian. A canonical-target selection theorem requiring a nef class therefore still needs an attainment step before it can be applied to \(D_T\). The original implication from a nonattained zero Chern infimum to zero first volume slope also remains outside this theorem's hypotheses.
