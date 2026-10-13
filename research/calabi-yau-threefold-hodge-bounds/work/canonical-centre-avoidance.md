# Small flop avoiding a canonical centre

Date: 2026-10-14. Status: new deduction, pending independent review.

## Result

Let \(Z\) be a smooth projective Calabi–Yau threefold. Suppose

\[
h:Z\longrightarrow Y
\]

contracts precisely a collection of pairwise disjoint normal del Pezzo primes \(E_1,\ldots,E_p\), each with one-dimensional ambient numerical curve space, to distinct points \(P_1,\ldots,P_p\). Assume \(h\) is an isomorphism outside these primes and that \(Y\) is projective, normal, \(\mathbf Q\)-factorial and canonical, with \(K_Y\sim0\). The contraction construction in [small-ray-star-reduction.md](small-ray-star-reduction.md#contraction) gives these properties and

\[
\rho(Y)=\rho(Z)-p.
\]

Let \(q:Y\to W\) be an actual projective primitive small contraction to a normal projective variety, and suppose

\[
\operatorname{Exc}(q)\cap\{P_1,\ldots,P_p\}=\varnothing. \tag{1}
\]

**Theorem.** The curves of \(q\) lift to one actual projective small extremal contraction \(g:Z\to V\). Its flop \(Z\dashrightarrow Z^+\) is an isomorphism near all the \(E_i\). The transformed primes admit a simultaneous contraction \(h^+:Z^+\to Y^+\), and there is a commuting diagram

\[
\begin{array}{ccc}
Z&\dashrightarrow&Z^+\\
\big\downarrow h&&\big\downarrow h^+\\
Y&\dashrightarrow&Y^+\\
&\searrow q\quad\swarrow q^+&\\[-6pt]
&W&
\end{array}
\]

in which the lower birational map is the projective flop of \(q\). Here \(Z^+\) is smooth, \(Y^+\) is \(\mathbf Q\)-factorial and canonical with \(K_{Y^+}\sim0\), and

\[
\rho(Y^+)=\rho(Y)=\rho(Z^+)-p.
\]

The lower flop is an isomorphism near the marked points and preserves their local canonical singularities. This theorem concerns one divisorial contraction \(h\) and one actual small contraction \(q\) on its target.

## Lift

Choose a nonzero curve class \(e_i\) on \(E_i\). Adjunction and the del Pezzo property give

\[
E_i e_i<0,\qquad E_j e_i=0\quad(j\ne i).
\]

The classes \(e_i\) are therefore independent. The descent argument for \(h\) gives the direct decomposition

\[
N^1(Z)=h^*N^1(Y)\oplus\bigoplus_{i=1}^p\mathbf R[E_i]. \tag{2}
\]

Indeed, the pullback summand has codimension \(p\), and the displayed diagonal intersection matrix proves that the exceptional divisor classes complement it.

Every curve \(C\) contracted by \(q\) avoids the \(P_i\), so its strict transform \(\widetilde C\) is disjoint from the \(E_i\). It satisfies

\[
E_i\widetilde C=0,\qquad
(h^*B)\widetilde C=BC
\quad\text{for }B\in N^1(Y).
\]

Since \(q\) is primitive, all its curve classes are positive multiples of one ray. Equation (2) shows that all their lifts are positive multiples of one nonzero ray \(\widetilde S\subset N_1(Z)\). It also shows that \(\widetilde S\) is independent of the \(e_i\).

Set \(f=q\circ h\), choose an ample Cartier divisor \(A_W\), and put \(L=f^*A_W\). This is nef and big. The curves contracted by \(f\) are precisely the curves in the \(E_i\) together with the lifts of the \(q\)-exceptional curves. Consequently its exposed relative face is

\[
F=L^\perp\cap\overline{\operatorname{NE}}(Z)
=\operatorname{cone}(e_1,\ldots,e_p,\widetilde S). \tag{3}
\]

In particular, \(F\) is simplicial of dimension \(p+1\). The face assertion here takes place at a big nef class: local rational polyhedrality and the contraction theorem identify its generators with the numerical classes of contracted curves. No global polyhedrality assumption is required. The relevant statement is [Prendergast-Smith, Theorem 3.1, pp. 6–7](https://arxiv.org/pdf/1008.4467#page=6), applied to the smooth klt Calabi–Yau pair \((Z,0)\).

For sufficiently small positive rational \(\epsilon\), consider

\[
M=L-\epsilon\sum_{i=1}^p E_i.
\]

It is positive on every \(e_i\) and zero on \(\widetilde S\). Local rational polyhedrality near \(L\) now makes \(M\) nef: the inequalities active at \(L\) are exactly those supplied by \(F\), and all the remaining inequalities in this local finite description remain strict after a sufficiently small perturbation. The same argument gives

\[
M^\perp\cap\overline{\operatorname{NE}}(Z)=\widetilde S.
\]

Bigness is open, so \(M\) remains big. The basepoint-free theorem applied to a Cartier multiple of \(M\) produces a projective birational contraction \(g:Z\to V\) whose exceptional locus consists precisely of the lifted \(q\)-exceptional curves. Thus \(g\) is small and primitive. The morphism \(f\) factors through \(g\), giving a projective morphism \(r:V\to W\).

## Flop

Flop \(g\), writing

\[
Z\xrightarrow{g}V\xleftarrow{g^+}Z^+.
\]

The existence, projectivity and smoothness of the flopped Calabi–Yau threefold are recalled in [Wilson, §2, p. 3](https://arxiv.org/pdf/alg-geom/9707008#page=3). Because the small exceptional locus is disjoint from every \(E_i\), this flop is an isomorphism on an open neighbourhood of their union.

Let \(E_i^+\) be the corresponding primes on \(Z^+\). They are still pairwise disjoint normal del Pezzo surfaces. Their ambient restriction images still have dimension one: strict transform identifies the divisor spaces of the smooth threefolds, and their restrictions agree under the isomorphism near these surfaces. The same contraction construction therefore gives

\[
h^+:Z^+\longrightarrow Y^+
\]

with \(Y^+\) projective, normal, \(\mathbf Q\)-factorial and canonical, \(K_{Y^+}\sim0\), and relative Picard number \(p\).

The morphism \(r\circ g^+:Z^+\to W\) is constant on each \(E_i^+\), so it factors through \(h^+\), giving \(q^+:Y^+\to W\). Over a neighbourhood of the small exceptional image in \(W\), both \(h\) and \(h^+\) are isomorphisms, so this factorization is exactly the original smooth flop diagram. Over a neighbourhood of the images of the \(P_i\), the two diagrams agree: condition (1) and connectedness of the fibres of \(q\) imply that these images are distinct and are outside the small exceptional image. Everywhere else all the displayed birational maps are isomorphisms.

It follows that \(q^+\) is small. It is projective because both \(Y^+\) and \(W\) are projective, and it is primitive because

\[
\rho(Y^+/W)=\rho(Y^+)-\rho(W)=\rho(Y)-\rho(W)=1.
\]

For the relative ample sign, choose a \(q\)-ample Cartier divisor on \(Y\). Its pullback is \(g\)-ample and trivial on every \(E_i\); after the flop its transform is still trivial on every \(E_i^+\), so it descends through \(h^+\). Its sign on the flopped ray is negative, making the descended divisor \(q^+\)-antiample. This identifies the lower birational map as the flop of \(q\). The preserved surface neighbourhoods show that the marked canonical singularities are unchanged.

## Divisor transport

Suppose a nef numerical class \(D_Y\) on \(Y\) is trivial on the ray of \(q\), and set \(D_Z=h^*D_Y\). Then \(D_Z\) is trivial on \(\widetilde S\) and on each \(E_i\). A flop of a \(D_Z\)-trivial ray preserves nefness of its transform \(D_Z^+\) and preserves the cubic. The unchanged surface neighbourhoods give \(D_Z^+|_{E_i^+}\equiv0\), so the contraction descent argument gives a unique nef numerical class \(D_{Y^+}\) with

\[
D_Z^+=(h^+)^*D_{Y^+},\qquad
D_{Y^+}^3=D_Y^3.
\]

The same flop correction and pullback calculation preserve the rank of the Hessian form \(q_D(A,B)=DAB\). This follows from the [birational rank formula](chern-null-hessian-transport.md#birational-rank-formula): each vertical morphism has precisely \(p\) exceptional primes on which the pulled-back divisor is trivial, and the upper flop is trivial for that divisor. Thus both the Picard number and Hessian nullity on the reduced canonical model remain unchanged through this step.

## Iteration

Starting with \(h_0:Z_0\to Y_0\) as above, the theorem can be repeated along a sequence of primitive small contractions of the successive \(Y_k\), provided that at every step the contraction is an actual projective contraction on the current model and its exceptional locus avoids the current marked centres. It produces smooth \(Z_k\), contractions \(h_k:Z_k\to Y_k\) with the same \(p\) disjoint exceptional primes, and

\[
\rho(Y_k)=\rho(Z_k)-p=\rho(Y_0).
\]

The smooth models serve as compatible resolutions throughout; the iteration itself takes place on the canonical models of the reduced Picard number. No terminalization is inserted into that sequence. If every small step is trivial for the transported nef class, the divisor and Hessian conclusions also iterate.

The two hypotheses on each current small contraction are substantive. Disjoint exceptional loci of two small contractions on one starting model do not guarantee that one remains extremal after flopping the other. The four-curve circuit in [small-face-factorization-obstruction.md](small-face-factorization-obstruction.md#curve-relation) already exhibits this failure. The present theorem uses the exposed simplicial face (3) associated with \(h\) and one given \(q\); it does not assert general commutation of disjoint small flops, automatic avoidance of the marked centres, or termination of the conditional sequence.
