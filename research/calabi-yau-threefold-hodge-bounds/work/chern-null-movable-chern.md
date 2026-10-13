# A movable second Chern class

Date: 2026-10-14. Status: new conditional deduction, pending independent review. This note concerns smooth models and is separate from the [surface trigger for nef reduction](nef-reduction-surface-trigger.md).

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\sim0\), and let \(N\neq0\) be a nef rational Cartier divisor such that

\[
c_2(X)N=0.
\]

For every prime divisor \(B\) with \(N|_B\not\equiv0\), one has

\[
\boxed{c_2(X)B\geq0.}
\tag{1}
\]

Consequently, if no prime divisor is numerically trivial for \(N\), then

\[
\boxed{c_2(X)\in\overline{\operatorname{Mov}}_1(X)\cap N^\perp.}
\tag{2}
\]

Here \(\overline{\operatorname{Mov}}_1(X)\) is the closed cone of movable numerical curve classes. Statement (2) is a numerical closure statement; it does not supply an actual covering family of \(N\)-trivial curves.

There is no restriction on the numerical dimension of \(N\). The proof uses its nefness, rational Cartier nature and zero Chern pairing, together with the nontrivial restriction to the chosen prime. In particular it does not use \(N^2\equiv0\) or \(N^3=0\).

## Directed nef correction

Fix a prime \(B\) satisfying the hypothesis in (1), and scale \(N\) to be Cartier. The directed program used in [Chern-null surface positivity](chern-null-surface-positivity.md#directed-argument) applies with nontriviality of \(N|_B\) replacing the negative-square contradiction in its divisorial exclusion.

Here are the required details. Choose a sufficiently small rational \(\delta>0\) so that \((X,\delta B)\) is klt. An \(N\)-trivial, \(B\)-negative extremal ray has an actual projective contraction. Every curve of negative \(B\)-degree lies in \(B\), so a fibre-type contraction is impossible and a divisorial contraction would have exceptional prime \(B\). The [Chern-null restriction theorem](canonical-null-restriction.md#restriction-to-the-exceptional-prime), applied with the identity smooth resolution, would then give \(N|_B\equiv0\), a contradiction. Thus the contraction is small.

Perform its \(B\)-directed flop. Smooth threefold flops preserve smoothness and projectivity. The common pullback of \(N\) makes its transform nef. Nontriviality of its restriction to the strict transform of \(B\) is preserved: restrict the equal pullbacks to a common resolution of the two birational surface models, and use descent of numerical triviality under a proper surjective morphism. The same observation shows that the absence of all \(N\)-trivial primes, when assumed, is preserved too.

The Chern formula in the next section shows that \(c_2N=0\) persists at every such flop. Hence the divisorial exclusion remains available. Repeat while an \(N\)-trivial, \(B\)-negative ray exists. Termination for flops directed by a fixed effective divisor gives a finite sequence

\[
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_s,
\]

all smooth. Write \(N_i,B_i\) for the transforms. The smoothness and directed termination inputs are [Kollár, *Flops*, Theorems 2.4 and 3.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf).

At the last model, every \(B_s\)-negative extremal ray has positive \(N_s\)-degree. Choose \(\delta_s>0\) rational with \((X_s,\delta_sB_s)\) klt. The cone theorem supplies rational generators \(C_j\) of the negative rays with

\[
0<-\delta_s B_sC_j\leq6.
\]

Since \(N_s\) is Cartier, \(N_sC_j\geq1\). The \(B_s\)-nonnegative part of the cone is already nonnegative for both \(N_s\) and \(B_s\). Therefore

\[
N_s+tB_s\ \text{is nef whenever }0<t\leq\delta_s/6.
\tag{3}
\]

The contraction and ray-length statements are [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1(4)–(5), pp. 728–729](https://ems.press/content/serial-article-files/41145#page=2). This construction needs no simultaneous contraction of the small rays and no finite-polyhedral hypothesis.

## Chern sign under the flop

For the \(i\)-th flop let \(\eta_i\) be the positive primitive numerical class of its original contracted ray. Wilson's local deformation calculation gives nonnegative integers \(n_{i,d}\), with finite support, and

\[
c_2(X_{i+1})A_{i+1}
=c_2(X_i)A_i
+2(A_i\eta_i)\sum_{d>0}d\,n_{i,d}
\tag{4}
\]

for corresponding divisors. The precise source is [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Proposition 2.1 and equation (2.1.2), printed pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008#page=4). The coefficients count the local deformed \((-1,-1)\)-curves in classes \(d\eta_i\). The calculation is local to the smooth flop and does not require vanishing of \(H^1(\mathcal O_X)\).

For \(A_i=N_i\), the correction is zero. Thus \(c_2(X_i)N_i=0\) for every \(i\), as used above. For \(A_i=B_i\), the direction of the flop gives \(B_i\eta_i<0\), so (4) yields

\[
c_2(X_{i+1})B_{i+1}\leq c_2(X_i)B_i.
\tag{5}
\]

The plus sign in (4) is essential: it makes the Chern pairing decrease in the direction chosen by the effective prime.

[Miyaoka's Chern nonnegativity](https://doi.org/10.2969/aspm/01010449) for nef classes on the smooth \(K\)-trivial threefold \(X_s\), applied to (3), now gives

\[
0\leq c_2(X_s)(N_s+tB_s)
=t\,c_2(X_s)B_s.
\]

Combining this with (5) proves

\[
c_2(X)B\geq c_2(X_s)B_s\geq0,
\]

which is (1).

## Movable cone and scope

If there is no \(N\)-trivial prime, (1) holds for every prime divisor. Linearity and closure then give nonnegativity on the entire pseudoeffective divisor cone.

The algebraic class \(c_2(T_X)\in\operatorname{CH}^2(X)=\operatorname{CH}_1(X)\) defines a class in \(N_1(X)\). [Boucksom–Demailly–Păun–Peternell, Theorems 2.2 and 2.4, printed p. 6](https://arxiv.org/pdf/math/0405285#page=6), identify the dual of the pseudoeffective divisor cone with the closed movable-curve cone on a smooth projective variety. This proves its membership in (2), and \(c_2(X)N=0\) supplies the orthogonality.

The assertion uses the closed numerical cone. Even when \(c_2(X)\) is a nonzero rational class, membership need not provide a finite positive combination of actual covering-curve classes. Such a combination, if it existed here, would force one of its covering families to have \(N\)-degree zero, since every summand has nonnegative degree and the total degree is zero. The proof does not establish that stronger representation or a lower nef dimension.

No canonical-target version of (2) is asserted here. The per-prime statement (1) also shows precisely where the no-null-prime hypothesis enters: Chern negativity can remain supported only on primes with numerically trivial \(N\)-restriction.
