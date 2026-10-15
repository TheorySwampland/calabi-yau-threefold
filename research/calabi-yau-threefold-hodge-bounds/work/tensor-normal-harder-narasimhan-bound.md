# Tensor normal Harder–Narasimhan bound

Status: 2026-10-16. New deduction pending separate independent review.

## Result

Let $X$ be a smooth projective threefold with $\operatorname{Pic}(X)=\mathbf Z[H]$, where $H$ is ample. Suppose

\[
G=U\otimes V
\]

is globally generated, $H^0(X,G^*)=0$, and $c_1(G)=cH$, with $1\leq c\leq4$. Then at least one of $U,V$ is $H$-slope-semistable. The other factor has at most $c$ Harder–Narasimhan quotients.

Under the same Picard-group hypothesis, a nondegenerate embedded strict Calabi–Yau threefold with tensor normal bundle has $G=N_{X/\mathbf P^N}(-1)$ satisfying these conditions with $c=4$. Moreover, the vanishing

\[
H^1(X,G^*(-H))=H^1(X,N_{X/\mathbf P^N}^*)=0
\]

survives every globally generated Euclidean tensor reduction whose two ranks differ by at least three.

These are restrictions on actual bundles and their quotient sequences. They do not bound the two ranks, establish flatness of a semistable factor, or realize the reduced bundle as a new normal bundle.

## Zero determinant quotient

We first use an elementary fact. A globally generated torsion-free sheaf $T$ whose determinant is trivial is itself trivial.

Choose $r=\operatorname{rk}T$ global sections that are independent at the generic point. Their exterior product is a nonzero section of $\det T\simeq\mathcal O_X$, so it is a nonzero constant. Express any other global section in this generic basis. Its coordinates are the quotients of the exterior products obtained by replacing one basis section, hence are global constants. The chosen $r$ sections therefore generate $T$, because all global sections do. The resulting surjection $\mathcal O_X^r\to T$ has a rank-zero subsheaf of the torsion-free source as its kernel, so it is an isomorphism.

More generally, if $T$ is a nonzero globally generated torsion-free quotient of $G$, then

\[
c_1(T)=jH,\qquad j>0.
\tag{1}
\]

Indeed, its determinant has a nonzero section, so $j\geq0$. If $j=0$, the preceding fact gives a nonzero trivial quotient of $G$, contradicting $H^0(G^*)=0$.

## Positive block budget

Write the Harder–Narasimhan quotients of the two factors as

\[
U_i,\quad \operatorname{rk}U_i=r_i,\quad c_1(U_i)=p_iH,
\qquad 1\leq i\leq\ell,
\]

and

\[
V_j,\quad \operatorname{rk}V_j=s_j,\quad c_1(V_j)=q_jH,
\qquad 1\leq j\leq m.
\]

The integers $p_i,q_j$ exist by the Picard-group hypothesis. Put $d=H^3>0$. The slopes

\[
\frac{p_1d}{r_1}>\cdots>\frac{p_\ell d}{r_\ell},
\qquad
\frac{q_1d}{s_1}>\cdots>\frac{q_md}{s_m}
\]

are strictly decreasing unless the corresponding filtration has length one.

The tensor product of the last quotients, modulo its torsion, is a globally generated torsion-free quotient of $G$. Its first Chern class is unchanged by removing torsion: the two quotients are locally free at every codimension-one point, so any tensor-product torsion has support of codimension at least two. Applying (1) gives

\[
\frac{p_\ell}{r_\ell}+\frac{q_m}{s_m}>0.
\tag{2}
\]

Every other pair has at least these two slopes. Consequently all the integers

\[
\Delta_{ij}=s_jp_i+r_iq_j
\tag{3}
\]

are strictly positive. Additivity of first Chern classes gives

\[
\sum_{i,j}\Delta_{ij}=c.
\tag{4}
\]

In particular, $\ell m\leq c\leq4$.

Suppose both factors were unstable. Then necessarily $c=4$, $\ell=m=2$, and all four entries of $\Delta$ equal one. However,

\[
\det(\Delta)
=(p_1r_2-p_2r_1)(s_1q_2-s_2q_1)<0,
\tag{5}
\]

by the strict slope inequalities. This contradicts the zero determinant of the all-ones matrix. At least one factor is therefore semistable, and (4) bounds the other filtration length by $c$.

The proof does not assert global generation of individual Harder–Narasimhan graded factors. Global generation is used only for the tensor product of the two last quotients; the positivity of every other integer in (3) then follows from the slope ordering.

## Slope width

There is a useful additional consequence for arbitrary positive $c$, without the restriction $c\leq4$. Write $a=\operatorname{rk}U$, $b=\operatorname{rk}V$, and let

\[
\alpha=\mu_{H,\min}(U),\qquad
\beta=\mu_{H,\min}(V).
\]

Equation (2) says $\alpha+\beta>0$. Since $\beta\leq\mu_H(V)$,

\[
0\leq\mu_H(U)-\alpha
<\mu_H(U)+\mu_H(V)
=\frac{cd}{ab}.
\tag{6}
\]

If the first Harder–Narasimhan quotient of $U$ has rank $r\geq1$, averaging the slopes gives

\[
\mu_{H,\max}(U)-\alpha
\leq\frac ar\bigl(\mu_H(U)-\alpha\bigr)
<\frac{cd}{b}.
\tag{7}
\]

The same conclusion is immediate if $U$ is semistable. When $b\geq c$, (7) implies

\[
\mu_{H,\min}(U)>\mu_{H,\max}(U(-H)).
\]

The usual slope criterion for a homomorphism between filtered torsion-free sheaves therefore yields

\[
H^0\bigl(X,\operatorname{End}(U)(-H)\bigr)=0.
\tag{8}
\]

One can see that criterion directly by composing a nonzero homomorphism with the first nonzero induced maps on the two Harder–Narasimhan filtrations: a nonzero map between semistable quotients cannot have source slope greater than target slope.

## Normal conormal vanishing

Let now $X\subset\mathbf P^N$ be a smooth strict Calabi–Yau threefold with hyperplane class $H$. The conormal sequence is

\[
0\longrightarrow N^*
\longrightarrow\Omega^1_{\mathbf P^N}|_X
\longrightarrow\Omega^1_X
\longrightarrow0.
\]

Kodaira vanishing and Serre duality give $H^1(\mathcal O_X(-H))=H^2(\mathcal O_X(-H))=0$. The restricted Euler sequence consequently identifies

\[
H^1\bigl(X,\Omega^1_{\mathbf P^N}|_X\bigr)\simeq\mathbf C.
\]

Since $H^0(\Omega^1_X)=0$, the group $H^1(N^*)$ injects into this one-dimensional space. The following map to $H^1(\Omega^1_X)$ sends its generator to $c_1(H)\ne0$, so it is injective. Hence

\[
H^1(X,N^*)=0.
\tag{9}
\]

This vanishing does not require Picard rank one. Separately, nondegeneracy and the twisted Euler sequence give

\[
H^0\bigl(X,N^*(H)\bigr)=0:
\]

the conormal sheaf injects into $\Omega^1_{\mathbf P^N}(H)|_X$, whose global sections are the kernel of the restriction map on ambient linear forms. Adjunction gives $c_1(N(-1))=4H$.

## Euclidean propagation

Suppose $G=U\otimes V$ is globally generated with ranks $a\leq b$, $c_1(G)=4H$, $H^0(G^*)=0$, and

\[
H^1(G^*(-H))=0.
\tag{10}
\]

If $b-a\geq3$, a general global section of $G=\operatorname{Hom}(U^*,V)$ is an everywhere-injective bundle map $U^*\to V$. Indeed, its first rank-drop stratum has expected codimension $b-a+1\geq4$, and global generation gives generic transversality; it is empty on the threefold. Let $Q$ be the locally free quotient. Tensoring gives

\[
0\longrightarrow\operatorname{End}(U)
\longrightarrow G
\longrightarrow G'=U\otimes Q
\longrightarrow0.
\tag{11}
\]

This is the reduction recorded in [Tensor normal rank reduction](tensor-normal-rank-reduction.md). In particular, $G'$ is globally generated, $c_1(G')=4H$, and $H^0(G'^*)=0$.

Here $b\geq4$, so (8) applies with $c=4$. Dualizing (11), twisting by $-H$, and taking cohomology gives

\[
H^0\bigl(\operatorname{End}(U)(-H)\bigr)
\longrightarrow H^1(G'^*(-H))
\longrightarrow H^1(G^*(-H)).
\]

The two outer groups vanish, so

\[
H^1(G'^*(-H))=0.
\tag{12}
\]

After interchanging the two factors if necessary, the same argument can be repeated whenever their rank difference is at least three. Thus all admissible Euclidean steps preserve (10), as well as global generation, first Chern class, and absence of a trivial quotient. Each resulting tensor product also satisfies the Harder–Narasimhan restriction proved above.

## Remaining gap

For actual normal bundles, (9) supplies the initial vanishing (10). Its preservation is additional information about the reduced bundles, but it does not restore the normal Chern identities lost in (11). In particular, subtracting $\operatorname{End}(U)$ changes the second Chern character, and the reduction need not arise from a linear projection of the embedded threefold.

The semistable alternative also allows both factors to be stable of arbitrarily large ranks at the level of the argument. Neither a finite rank list nor a bound for the remaining higher-codimension host degree follows here. A further geometric input is still needed for the growing-minimum-rank branch.
