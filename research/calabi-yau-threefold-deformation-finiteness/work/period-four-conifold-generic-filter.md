# A generic four-conifold branch has only an unsplit carrier

Date: 2026-10-16. Batch 33. Status: a new generic exclusion of the three-punctured carrier in the [four-conifold reduction](period-exterior-four-conifold-carrier.md), followed by exact necessary signed Hodge profiles for the remaining five-punctured carrier. The first exclusion does not use the actual family's quadratic refinement or the special \(K,T\) complement. In the actual full ten-puncture family, its quadratic refinement removes three additional boundary spectra.

## Setting and conclusion

Consider an actual stable degeneration of a branch containing four positive integral conifold transvections

\[
G=\langle\tau_{v_1},\tau_{v_2},\tau_{v_3},\tau_{v_4}\rangle,
\qquad B=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4},
\qquad Q=B^{-1}.
\tag{1}
\]

The vectors may be transported by arbitrary braid words. If they are dependent, the entire branch has zero outer energy by the fixed-vector lemma. In the independent case, the preceding reduction gives

\[
\det(B-I)=d^2,
\qquad d=|\det(v_1\ v_2\ v_3\ v_4)|\in\{1,2,3,4\},
\tag{2}
\]

and leaves only two possible positive-outer carriers, with peripheral displacement ranks \((4,1,1,1,1)\) or \((4,1,3)\). Both are absolutely irreducible and have \(H^1_{\mathrm{par}}(V)=0\).

The second possibility is excluded below. Thus any positive outer energy in this generic four-conifold branch must be carried by the unsplit five-punctured component containing \(Q\) and all four original conifolds. No assumption on the top character at \(Q\) is made.

## The internal triple node must be MUM

Suppose the three-punctured carrier exists. Its internal node cuts off three conifolds and retains displacement rank three. Every component on the detached side has zero outer arrow. Its top Hodge line is flat and unitary. Multiplying its peripheral holonomy relations over the branch tree, and cancelling the internal collars, gives top character one at the external end of that three-conifold branch. This is the [small-branch holonomy argument](period-exterior-k-zero-outer.md#a-small-conifold-branch-has-trivial-top-character); it concerns the internal triple node, not \(Q\).

The root retains one original rank-one conifold and has both Higgs arrows nonzero. Its limiting representation is therefore absolutely irreducible. Bounded integral word traces identify it with an exact root restriction after a subsequence, so complete peripheral Jordan forms are retained, as in the [integral character argument](period-constant-root-pair.md#root-reduction).

The [signed positive-triple calculation](period-three-positive-node-sign.md) leaves a positive MUM node or a mixed node with a nonzero positive rank-one logarithm on its eigenvalue-one plane. The latter plane has real dimension two. The nonzero root logarithm is an anchor for the actual shrinking collar, while the detached branch has constant top line and top phase one. These are incompatible by the [anchored quasi-unipotent collar estimate](period-quasi-unipotent-collar.md#a-real-two-plane-forbids-its-own-top-phase-unless-the-logarithm-is-tiny), together with the endpoint comparison at the end of that note. The statement applies to the allowed orders two, four, and six; it does not require a new interpretation of arbitrary quasi-unipotent Chern holonomy.

Consequently the internal triple node must be MUM. Its exact triple characteristic polynomial is eventually \((X-1)^4\), because integral characteristic coefficients converge to those of the limiting node.

## An arithmetic obstruction to a MUM triple

The following is an algebraic assertion independent of Hodge theory:

> Four independent positive integral transvections cannot have both a unipotent first-three product and a quasi-unipotent total product.

Use cyclic triple pairings and fourth-vector pairings

\[
\begin{aligned}
a&=\omega(v_1,v_2),&b&=\omega(v_2,v_3),&c&=\omega(v_3,v_1),\\
x&=\omega(v_1,v_4),&y&=\omega(v_2,v_4),&z&=\omega(v_3,v_4).
\end{aligned}
\tag{3}
\]

For \(P=\tau_{v_1}\tau_{v_2}\tau_{v_3}\), the trace expansion gives

\[
\operatorname{tr}P=4-a^2-b^2-c^2+abc.
\tag{4}
\]

Unipotence therefore implies

\[
a^2+b^2+c^2=abc.
\tag{5}
\]

Reducing (5) modulo three forces \(a,b,c\equiv0\pmod3\): one, two, or three nonzero residues give respectively a nonzero sum of squares with zero product, a nonzero sum with zero product, or zero sum with nonzero product. The only possible residue triple is zero.

The symplectic Gram determinant gives

\[
d=|az+cy+bx|.
\tag{6}
\]

Thus \(3\mid d\). By (2), \(d=3\). The accepted degree-four cyclotomic square-value filter then forces

\[
\chi_B=\Phi_3^2,
\qquad\operatorname{tr}B=-2.
\tag{7}
\]

There is a parity contradiction. A second trace expansion, using (5), gives

\[
\operatorname{tr}B=4-L,
\quad
L=x^2+y^2+z^2+a xy+(ab-c)xz+b yz.
\tag{8}
\]

Modulo two, (5) becomes \(a+b+c=abc\), while (6) gives \(az+cy+bx=1\). The possible triple residues and the corresponding expression for \(L\) are

| \((a,b,c)\) | Constraint from (6) | \(L\) modulo two |
| --- | --- | --- |
| \((1,1,0)\) | \(x+z=1\) | \(x+y+z+xy+xz+yz=1\) |
| \((1,0,1)\) | \(y+z=1\) | \(x+y+z+xy+xz=1\) |
| \((0,1,1)\) | \(x+y=1\) | \(x+y+z+xz+yz=1\) |
| \((1,1,1)\) | \(x+y+z=1\) | \(x+y+z+xy+yz=1\) |

The only other solution to the triple residue equation is \((0,0,0)\), which contradicts the odd Pfaffian. Hence \(L\) is always odd, so (8) makes \(\operatorname{tr}B\) odd. This contradicts (7) and proves the algebraic assertion. It excludes the remaining MUM alternative at the internal triple node, and therefore excludes the entire \((4,1,3)\) carrier.

## Exact profile of the unsplit carrier

Now consider the remaining component with \(Q\) and four original conifolds. Let

\[
a=\operatorname{pardeg}E^{3,0}>0,
\qquad b=\operatorname{pardeg}E^{2,1},
\]

and let \(\delta_\alpha,\delta_\beta\ge0\) be the local parabolic orders of its two nonzero Higgs arrows at \(Q\). Since \(\deg K_{\log}=3\), the four conifold zeros give

\[
b-a+3\ge4+\delta_\alpha,
\qquad 3-2b\ge\delta_\beta.
\tag{9}
\]

Thus \(0<a\le1/2\) and \(1<b\le3/2\). All weights away from \(Q\) vanish. Writing its top and middle weights as \(u,v\in[0,1)\), the degree congruences force

\[
a=u,\qquad b=1+v,
\qquad 0<u\le v\le1/2,
\tag{10}
\]

and (9) becomes

\[
\delta_\alpha\le v-u,
\qquad\delta_\beta\le1-2v.
\tag{11}
\]

At a finite point, the least positive representative of the target weight minus the source weight is the lower bound for the local logarithmic order. Therefore a finite \(Q\) requires \(0<u<v<1/2\). For repeated eigenvalues, a zero upper bound in (11) requires a nonzero logarithmic residue of the corresponding arrow. This determines the nilpotent Jordan type as well as the weights.

Applying these rules to the seven polynomials in the preceding reduction gives exactly the following necessary profiles. The orientation in the last column is \(Q=B^{-1}\), with polarization \(S=-J\).

| \(\chi_Q\) | \((a,b)\) | Required local type at \(Q\) |
| --- | --- | --- |
| \(\Phi_{10}\) | \((1/10,13/10)\) | Finite, top and middle weights \((1/10,3/10)\) |
| \(\Phi_{12}\) | \((1/12,17/12)\) | Finite, weights \((1/12,5/12)\) |
| \(\Phi_6^2\) | \((1/6,7/6)\) | Nonzero type \([2,2]\), weights \((1/6,1/6)\) |
| \(\Phi_4^2\) | \((1/4,5/4)\) | Nonzero type \([2,2]\), weights \((1/4,1/4)\) |
| \(\Phi_3^2\) | \((1/3,4/3)\) | Nonzero type \([2,2]\), weights \((1/3,1/3)\) |
| \(\Phi_2^2\Phi_6\) | \((1/6,3/2)\) | Positive rank-one logarithm on the \(-1\) plane; weights \((1/6,1/2)\) |
| \(\Phi_2^4\) | \((1/2,3/2)\) | Full positive MUM logarithm after squaring; all weights \(1/2\) |

For each type \([2,2]\) row, the primitive form of the logarithm after removing the finite part must be negative definite, as required by the [CY nilpotent sign criterion](period-node-sign.md#nilpotent-criterion). The two size-two Jordan blocks occur at the conjugate nonreal eigenvalues. A finite matrix with the same repeated characteristic polynomial is excluded: it would have zero residues and would violate the zero upper bound for \(\delta_\alpha\).

For \(\Phi_2^2\Phi_6\), the zero middle-order budget forces a nonzero middle residue and hence a genuine rank-one block at \(-1\). For \(\Phi_2^4\), both budgets are zero, so both residues must be nonzero and the logarithm must have one size-four Jordan block. Its finite, rank-one, and type \([2,2]\) alternatives are all excluded.

Every row attains the local-order inequalities. Thus the outer divisor consists exactly of the four original conifolds and the indicated minimal contribution at \(Q\), and the middle divisor has only its indicated minimal contribution at \(Q\). There are no additional Higgs zeros. These statements are necessary conditions, not constructions of the corresponding integral VHS.

## Filter for the full ten-puncture family

The actual family has an additional global restriction. Its quadratic refinement is

\[
q(x,y,z,t)=xz+yt+x+z+t\in\mathbf F_2.
\tag{12}
\]

Each of the nine original conifold vectors in the [full tuple](period-new-parabolic.md#tuple) has \(q=1\), by direct substitution, for both parities of the parameter. Hence all nine transvections preserve \(q\). The original MUM matrix is their inverse product, so it also preserves \(q\). The invariant therefore applies to the entire ten-puncture monodromy group and every transported branch, not merely to the selected exterior subgroup.

The [five-isotropic-vector permutation argument](period-crossing-congruence.md) gives, for every element of this group,

\[
\chi(X)\bmod2\in
\{X^4+1,\ X^4+X^3+X+1,\ X^4+X^3+X^2+X+1\}.
\tag{13}
\]

But \(\Phi_6^2,\Phi_{12},\Phi_3^2\) all reduce to \(X^4+X^2+1\). Those three rows are absent from the full family. The only remaining possible generic four-conifold carriers are therefore unsplit, with

\[
\boxed{\chi_Q\in\{\Phi_{10},\Phi_4^2,\Phi_2^2\Phi_6,\Phi_2^4\},}
\tag{14}
\]

and with the exact profiles and signed Jordan types listed above. Their respective outer and middle energies \((a,a+b)\) are

\[
(1/10,7/5),\qquad(1/4,3/2),\qquad(1/6,5/3),\qquad(1/2,2).
\tag{15}
\]

## Scope and certificate

The triple-carrier exclusion uses only positivity, integrality, the actual attachment of its three-conifold branch, and component/collar convergence. It does not use (12), an assumed top character at the external boundary, or a special complementary component. The unsplit degree table is also generic; only the removal of three rows in (14) uses the actual full family.

No claim of adjoint rigidity is made. The standard-coefficient equality \(H^1_{\mathrm{par}}(V)=0\) supplies the preceding carrier and rank restriction; it does not imply \(H^1_{\mathrm{par}}(\operatorname{End}V)=0\). The four possibilities in (14) remain unexcluded by this note.

The new [certificate](period-four-conifold-generic-filter.py) verifies only the new trace identities, the Markov congruence modulo three, and all sixteen parity cases used above. It passes with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-four-conifold-generic-filter.py
```

No earlier certificate is rerun.

## Thirty-fourth-batch continuation

For the positive regular-MUM row, the [Seifert positivity bridge](period-four-conifold-mum-bound.md) verifies the hypotheses of Loginov–Orlov's September 2026 matrix-classification preprint. It bounds cubic content by 1152, with ten possible values and at most 43 integral symplectic conjugacy classes of node products. It does not bound ordered factorization tuples or realize every class in the actual orbit. A [constant-end collar](period-constant-end-mum-collar.md) shows that finite polarized annuli can retain divergent relative frames even when both endpoint flags become constant. The [regular-orbit endpoint estimate](period-regular-orbit-endpoint.md) applies to the exact untwisted nilpotent orbit; it is not a general annular gluing estimate.
