# Finite frequency stratification for a ten-variable core cubic

Date: 2026-11-01. Status: new deductions and a completed transfer of the BBGW finite stratification and exponential-sum inputs, awaiting independent review. The BBGW preprint remains an ordinary source. This note supplies the inputs through its weighted cube-free estimate; the final localized asymptotic is a separate assembly.

## Result

Let \(F\in\mathbf Z[x_1,\ldots,x_{10}]\) be an actual ten-variable core cubic, after a rational coordinate choice and clearing denominators. The same argument applies to a ten-dimensional rational section containing an ample class and inheriting the core properties established in [core-null-line.md](core-null-line.md#retained-interface-and-rational-section). Put

\[
Y=\{F=0\}\subset\mathbf P^9_{\mathbf Q},\qquad
S_q(v)=\sum_{a\in(\mathbf Z/q\mathbf Z)^*}
\sum_{x\in(\mathbf Z/q\mathbf Z)^{10}}
e_q(aF(x)+v\cdot x).
\]

The geometric and arithmetic inputs used in [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, §§5–10 and Appendix A](https://arxiv.org/html/2610.08226v2) are available for \(F\), with one explicit modification: the ordinary dual rational frequencies are retained and counted by Pila's theorem. No assumption \(Y(\mathbf Q)=\varnothing\) remains in this transferred interface.

In particular, the conclusion of BBGW Proposition 10.9 holds. To state it precisely, let \(D\ge1/2\), \(L\ge1\), \(m\ge1\) integral, and \(v_0\in\mathbf R^{10}\). Let \(\mathcal V\) be any subset of the nonzero integer vectors satisfying \(|v-v_0|\le L\), and let \(w:\mathcal V\to\mathbf R_{\ge0}\). Define

\[
\Pi(a)=\sup_{\substack{v\in\mathcal V\\v\equiv a\pmod m}}w(v),
\quad T=1+L/m,
\quad \mathcal H=2+|v_0|+L+m,
\]

with an empty supremum equal to zero, and use the corresponding sum norms \(\|\Pi\|_1\) and \(\|w\|_1\). Then

\[
\begin{aligned}
&\sum_{\substack{q\sim D\text{ cube-free}\\(q,m)=1}}
\sum_{v\in\mathcal V}w(v)|S_q(v)|\\
&\qquad\ll_{F,\varepsilon}(D\mathcal H)^\varepsilon
\left(\mathcal R+
D^{13/2}T^{20/3}\|\Pi\|_1^{2/3}\|w\|_1^{1/3}\right),
\end{aligned}
\tag{1}
\]

where

\[
\mathcal R=
\min\left\{
(D^{19/2}T+D^{41/6}T^9)\|\Pi\|_1,
D^9\|w\|_1
\right\}.
\tag{2}
\]

The squarefull, cubefull, and small-prime estimates used alongside (1) in BBGW §11 also retain their stated bounds. The proof below identifies the replacement for each arithmetic-geometric use of the source's global no-rational-point assumption. It retains the source's ordinary sheaf, finite-field, and analytic estimates with their actual hypotheses.

## Input ledger

The previously proved core package supplies the following facts.

* \(Y\) is geometrically integral and nonconical, and \(\operatorname{Sing}Y(\mathbf Q)=\varnothing\).
* \(F\) is GIT semistable and Davenport-good. Its Hessian is nondegenerate at an ample class.
* \(Y\) contains no rational projective line. Rational points are Zariski dense; the Gauss map is birational, and \(r(F)=10\), where \(r(F)\) is the maximum Hessian rank on \(Y\).
* The ten-variable exceptional-hyperplane conclusions hold:
  \[
  \dim\operatorname{Sing}Y\le4,\quad
  \dim B_4\le3,\quad\dim B_5\le2,\quad B_6=\varnothing,
  \]
  \[
  B_4(\mathbf Q)\text{ is finite},\qquad B_5(\mathbf Q)=\varnothing.
  \tag{3}
  \]
* Every fixed rational codimension-two frequency space has the finite-field second moment required by BBGW Lemma 9.1, uniformly over extension fields outside a finite set of primes depending on that space.

The proofs are in [core-cubic-semistability.md](core-cubic-semistability.md), [core-null-line.md](core-null-line.md), [core-gauss-map.md](core-gauss-map.md), [core-restricted-cubic.md](core-restricted-cubic.md), and [core-binary-fiber.md](core-binary-fiber.md). In particular, the arbitrary rational restrictions needed for (3) have been treated directly; they are not being assumed to contain an ample vector.

For reference, write \(V_r=\{x:\operatorname{rank}\operatorname{Hess}F(x)\le r\}\) and \(\widehat Y=\{F=0\}\subset\mathbf A^{10}\). The semistability weight arguments in BBGW §3, together with the nonzero Hessian determinant and \(r(F)=10\), give the geometric estimates used later:

\[
\begin{gathered}
\dim\operatorname{Sing}_{\mathrm{aff}}F\le5,\qquad
V_0=V_1\cap\widehat Y=\{0\},\\
\dim V_r\le\min\{r+2,9\}\quad(1\le r\le9),\\
\dim(V_r\cap\widehat Y)\le\min\{2r-2,r+2,8\}
\quad(2\le r<8).
\end{gathered}
\tag{4}
\]

The same weights give the Hessian-incidence bound \(\dim I\le12\); alternatively this follows by stratifying \(I=\{(x,y):H(x)y=0\}\) by the ranks in (4). These are geometric dimension statements, distinct from the arithmetic goodness estimate.

## Prime-power input

The uses of \(Y(\mathbf Q)=\varnothing\) in BBGW §§5–8 pass through the following explicit properties. Their replacements leave no further rational-point exclusion to impose.

| Source statement | Required input and its replacement |
| --- | --- |
| Proposition 5.1 and Lemma 5.2 | Geometric integrality, nonconicality, \(\dim\operatorname{Sing}Y\le4\), and \(\dim(V_2\cap\widehat Y)\le2\). These are (3)–(4). Hyperplane sections remain geometrically integral, and a cone section has vertex of projective dimension at most one. |
| Lemma 5.3 | The singular-locus and hyperplane-section bounds, together with the correspondences \(S,\Gamma,W_t\). Their finite-field models agree after excluding finitely many primes. |
| Theorem 5.4 and Lemma 6.1 | Goodness gives the cited absolute-convergence input. The further rank-one exclusion is \(V_1\cap\widehat Y=\{0\}\) from (4). |
| Lemmas 6.3–6.8 | The rank-locus estimates in (4), goodness, and \(\dim I\le12\) supply the geometric inputs to the squarefull averages. Lemma 6.8 adds the arithmetic summation. |
| Lemmas 7.1–7.7 | The preceding estimates and \(\dim V_r\le\min\{r+2,9\}\) supply the Smith-form and cubefull bounds. The shifted-matrix estimate uses projective closure, not absence of rational cubic zeros. |
| Lemmas 8.1–8.4 | Smooth local zeros with the required Hessian rank are supplied as below. The algebraic identities, unit-orbit localization, and multiplicativity need no global rational-point exclusion. |

All fixed geometric conditions spread outside one finite set of primes. This includes the rank schemes, the singular-incidence correspondences, geometric integrality, and the nonconicality condition. The finite-field statements in §§5–7 are then applied exactly on this retained set; the omitted primes are treated by §8 rather than discarded from the final count.

For the local construction, choose one rational smooth point with full Hessian rank, using Zariski density and \(r(F)=10\), and clear denominators to obtain a primitive vector

\[
\xi\in\mathbf Z^{10},\qquad F(\xi)=0,\qquad
\det H(\xi)\ne0.
\tag{5}
\]

It is primitive over every \(\mathbf Z_p\), and is smooth with full Hessian rank over every \(\mathbf Q_p\). Thus the same vector may be used for all small-prime centers in §8.1. For each of the finitely many selected primes, choose its neighborhood small enough to fix the valuations of a nonzero gradient component and the determinant. This gives the required positive local densities and the unit-orbit balls used for multiplicativity. No approximation of the real boundary point by \(\xi\) is needed.

Since \(r(F)=10\), the local estimates are at least as strong as the source requires: its (8.5) has exponent \(6k\), and its Lemma 8.4 has exponent \(9k\), in place of the weaker bounds obtained there from \(r(F)\ge8\). The retained source bounds may therefore be used without alteration.

## Singular-support component

The finite-field construction in [BBGW Appendix A.1–A.2](https://arxiv.org/html/2610.08226v2#A1) does not assume that rational points are absent. It produces homogeneous integral models \(Z_i\), their dimension bounds, the trace estimates, and the containments

\[
\widehat W_i\subset Z_{i+1}\subset\widehat B_i.
\tag{6}
\]

Only the rational-closure assertion in A.3 needs modification.

Let \(\Sigma\) be the projectivized singular support used there. Its ordinary component is the conormal variety \(\Gamma=\mathcal N_Y\). Every other irreducible component over \(\mathbf Q\) has the form \(\mathcal N_{V_\alpha}\), with

\[
V_\alpha\subset\operatorname{Sing}Y.
\tag{7}
\]

Indeed, over \(Y_{\mathrm{sm}}\) the singular support is exactly the ordinary conormal bundle. A component meeting this open set must be \(\Gamma\); every other component is supported over the singular locus. Consequently \(V_\alpha(\mathbf Q)=\varnothing\). BBGW Lemma A.12 applies to these bases even when they are integral over \(\mathbf Q\) but not geometrically integral, so there is no additional Galois-descent assumption.

For a nonordinary component, the proof of Proposition A.13 therefore gives its original rational-codimension gain at every level. For the ordinary component, the generic fiber dimension is zero by the Gauss-map theorem. At every level \(i\ge2\), the proper fiber-jump estimate of Lemma A.11 gives the same gain geometrically:

\[
\dim\{\lambda:\dim\Gamma_\lambda\ge i-1\}
\le 8-i.
\tag{8}
\]

Only \(i=1\) is different. Put \(\mathcal D=\widehat{Y^*}\), the affine dual cone, and \(R_i=\overline{Z_i(\mathbf Q)}\). Then

\[
R_1=\mathcal D\cup E_1,\qquad \dim E_1\le8,
\tag{9}
\]

for a fixed closed cone \(E_1\) defined over \(\mathbf Q\). The inclusion of the whole \(\mathcal D\) follows from Zariski density of its rational points, inherited through the birational Gauss map. For the other levels,

\[
\dim R_2\le7,\quad\dim R_3\le6,\quad
\dim R_4\le5,\quad\dim R_5\le1,\quad R_6=\{0\}.
\tag{10}
\]

The last two conclusions use (3) and (6). The geometric strata satisfy the source's strengthened deep bounds

\[
\dim Z_5\le4,\qquad \dim Z_6\le3,\qquad Z_7=\{0\}.
\tag{11}
\]

Thus all original rational-closure bounds survive except the single ordinary hypersurface contribution in (9).

## Finite low-degree improvement

The result in [core-binary-fiber.md](core-binary-fiber.md) supplies BBGW Lemmas 9.1–9.2 for every fixed rational codimension-two frequency space. Consequently Proposition 9.5 applies: a low-degree cone either receives the stated improved trace bound on a suitable smooth lisse open set, or has degree above the threshold.

Only finitely many cones occur in the construction of the \(L_j\) and \(U_j\) in §10.1. For each cone to which the low-degree argument applies, choose one rational codimension-two frequency space containing it, as in Proposition 9.5. The corresponding second-moment exceptional-prime sets, model exceptions, and lissity exceptions form a finite union. Their constants depend only on this finite construction from \(F\). Uniformity over all rational spaces at once is unnecessary.

Keep the definitions of \(L_j,U_j,P_j,Q_j\) from §10, with the modified \(R_1\) in (9). In particular \(L_1\) uses only the dimension-eight, degree-one rational components of \(R_1\); the dimension-nine cone \(\mathcal D\) is not included. A component of \(E_1\) contained in \(\mathcal D\) needs no separate reassignment, because it will be covered by the ordinary dual count.

Isolate

\[
\mathcal O=
\mathcal D(\mathbf Q)\setminus
\bigl(Z_2\cup U_1\cup\{0\}\bigr).
\tag{12}
\]

Then \(\mathcal O\subset P_1\cap Q_1\). For translated congruence boxes with parameter \(T=1+L/m\), the resulting partition has the following estimates:

* \(P_1\setminus\mathcal O\) retains the original bound \(O_{F,\varepsilon}(T^{15/2+\varepsilon})\). Outside \(\mathcal D\), its top-dimensional components lie in \(E_1\), have dimension at most eight, and have their dimension-eight linear pieces removed by \(U_1\). Uniform Pila bounds, descent for components not defined over \(\mathbf Q\), and the lower-dimensional count give the assertion. The reassigned subset \(U_2\subset R_2\) has dimension at most seven.
* \(P_0\cap Q_1=U_1\) retains its \(O_F(T^8)\) count.
* All other \(P_j\) and relevant intersection counts retain their source bounds, by (10)–(11).
* The ordinary part has
  \[
  N(\mathcal O)\ll_{F,\varepsilon}T^{8+1/d+\varepsilon},
  \qquad d=\deg Y^*\ge2.
  \tag{13}
  \]

The last estimate is the uniform affine Pila bound proved in [core-dual-count.md](core-dual-count.md#uniform-affine-count). It applies after translation and congruence rescaling without a coefficient-height loss. The old counting estimate for the whole of \(Q_1\) is not asserted; only its uses on \(U_1\) and on the separately treated ordinary branch are retained.

The finite-field bounds and polynomial exceptional-prime factors used in Propositions 10.1–10.2 are unchanged. They depend on the stratum membership and the low-degree lisse-open improvement, not on the dimension of the rational closure. In particular, ordinary rational dual vectors receive the level-one local bounds, rather than being treated as absent.

## Weighted cube-free conclusion

All premises of the conditional transfer in [core-dual-count.md](core-dual-count.md#transfer-premise) have now been supplied. On the ordinary \((P_1,Q_1)\) branch, the modified small-radical calculation gives

\[
(D\mathcal H)^\varepsilon D^7T^{8+1/d}.
\]

The large-radical geometric sieve requires only the weaker counting exponent nine, so (13) suffices. With \(x=T/D^{1/3}\),

\[
D^7T^{8+1/d}
\ll D^{59/6}(x+x^9),
\]

which is exactly the envelope used in the proof of Proposition 10.9. Every other partition contribution has its original estimate. The weighted supremum argument and its alternative total-weight bound therefore prove (1)–(2).

The new ingredients establish the premise changes, not a new version of the source's sheaf or sieve theorems. The transfer retains the relative singular-support construction, finite-field weight estimates, trace-function dichotomy, geometric sieve, and modulus summations as ordinary inputs from the cited paper and its primary references.

## Downstream boundary

The four inputs explicitly combined at the start of BBGW §11 are now available for the actual core cubic: Lemmas 6.8, 7.7, 8.4, and Proposition 10.9. Their bounds, uniformity in translated boxes, and finite exceptional-prime treatment have been preserved. No further use of \(Y(\mathbf Q)=\varnothing\) remains in the requested §§5–10 or Appendix A.

The separate [localized counting theorem](core-localized-count.md) assembles these transferred inputs through §§11–12 with the chosen smooth real boundary support and positive local main term. It states the selected finite-place modulus, real weight, and power saving. The [rank consequence](core-localized-rank.md) then gives \(\rho(Z)\le9\) for accessible cores. No unrestricted deformation-finiteness theorem follows.
