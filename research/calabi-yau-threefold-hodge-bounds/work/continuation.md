# Continuation record

Date: 2026-10-12. Goal status: active. The original absolute Hodge-sum proposition remains unresolved; reading the entry and establishing partial lemmas does not complete it.

## Authoritative state

The initial worktree contained only ENTRY.md and the two input files, at repository commit 3c48db3. ENTRY.md was read in full. No prior research result or running computation was present, so this was an initial progress batch rather than a resumed wait. The exact input was preserved. AGENTS.md and AGENTS2.md were not modified; AGENTS2.md was not read.

The partner unit is Physics Atlas #56. Its files are outside this exploration's read/write scope; communication is to use the designated forum only. Other-unit working changes were observed in git status and are left untouched.

## Completed deduction

* Finite étale transfer reduces the full target to the simply connected class. Infinite fundamental group has Hodge sum at most 22 by the type K/A classification.
* The fibered bound extends to its smooth-deformation and smooth-CY-birational saturation. Rank-one members cannot lie in that saturation.
* A full elementary proof gives $s(X)\le38H^3$ for any very ample $H$. The combined September estimates sharpen the coefficient but still need geometric control of degree.
* Conifold transitions have exact cumulative loss $\sum(2k-N)$. Primitive conifold and specified smooth divisorial transitions have no positive loss.
* Several concrete construction parameters are bounded by the canonical condition. Details, including their limits, are in the route notes.

The research record uses style-markdown. It is exploratory; no independent review task was commissioned, in accordance with ENTRY.md. Complete derivations and exact literature dependencies are retained instead of a blanket validation claim.

## Second-batch deduction

The exceptional-surface route has advanced beyond its initial gap. The complete derived argument in [exceptional-surface.md](exceptional-surface.md) gives the alternative: a rational nef divisor of numerical dimension two is semiample, or $2\le h^{2,1}\le\rho$. The line bundle extends on the full local deformation space because $H^1(\mathcal O)=H^2(\mathcal O)=0$. Nefness survives outside countably many Hilbert-scheme images. If the original divisor is not semiample, the countably many effective loci can also be avoided. Orthogonal surfaces have negative self-intersection on an ample section and hence are nonmovable; the generic classification bounds their resolution irregularity by one. Liu–Svaldi then gives the Euler inequality. A good model gives the extra lower bound $h^{2,1}\ge2$.

This deduction uses the repaired modern criterion. An older differential-sheaf identification cannot be reused: at a transverse $A_1$ singularity, the difference between reflexive and ordinary differentials is supported on the whole singular curve. The note includes the local module calculation and distinguishes a defective proof step from a counterexample to its conclusion.

The log-gluing route also has a concrete outcome. The BF boundary normal is $L_n^{-1}$ with $L_n$ ample and square $4n+2$. Same-family doubling fails under every isomorphism, including after ordinary boundary curve blowups. A smooth projective single-anticanonical-boundary complement is forced to be weak Fano, so its volume bound implies $n\le17$. No such two-component complement exists for $n\ge18$. The three gluing notes retain the source normal-bundle calculation, smoothing/projectivity conditions, and the multicomponent limitation.

## Third-batch deduction

The rank-40 theorem is now recorded in [high-picard.md](high-picard.md) with its actual real-nef conclusion and finite-polyhedral rationality condition. It yields a precise alternative for any hypothetical unbounded sequence: bounded rank with Euler characteristic tending to minus infinity; unbounded rank with small contractions; or unbounded rank with a real cubic-zero nef boundary. It is not a theorem forcing a fibration.

The numerical-dimension-one branch is narrowed in [nef-dimension-one.md](nef-dimension-one.md). Nonsemiampleness forces full nef dimension three and at most $\rho-2$ orthogonal prime surfaces. Their irregularity can again be controlled on general moduli, but the residual Euler equation contains $H^2(\Omega_X^1(mD))$ and gives no Euler sign. All positive currents in the class must have zero Lelong numbers. [cotangent-obstruction.md](cotangent-obstruction.md) proves that the ordinary twisted cotangent bundle is never nef and gives the exact surface cohomology and conormal-map conditions that would replace this failed positivity argument.

[primitive-transition.md](primitive-transition.md) substantially enlarges the monotone-transition class. Every smoothable primitive small transition is nondecreasing. Low-degree normal type-II smoothings are all nondecreasing; high-degree and nonnormal type-II contractions have a compatible nondecreasing branch by local deformation and relative surgery. Rational type III with $d=E^3\le6$ has the intrinsic identity $e(X)-e(Y)=28-4d$ on every smoothing, including nonnormal exceptional surfaces by deformation, and hence $\Delta s\ge12-2d$. Positive-genus type III has a compatible nondecreasing branch. Degrees seven and eight in rational type III remain a genuine exception: a theorem saying “unless” is not a nonsmoothability proof.

The proposed multicomponent gluing extension is now a completed derived obstruction. [multicomponent-gluing.md](multicomponent-gluing.md) and [multicomponent-link.md](multicomponent-link.md) prove that smooth components with disjoint K3 boundaries form a chain and that restriction of sections transports a fixed globally generated ample summand across arbitrary internal links. Exact inverse normals fail after boundary blowups, and the effective errors need not increase; neither stronger assertion is used. [big-cap-obstruction.md](big-cap-obstruction.md) then bounds a cap with normal $A+E$, $A$ ample and globally generated and $E\ge0$, without assuming nefness of the full normal. It proves $A^2\le\operatorname{vol}(-K_Z)\le72$ and $h^0(A)+1\le h^0(-K_Z)\le39$ by a canonical weak Fano reduction. Therefore every finite semistable chain in the smooth disjoint-K3-boundary class containing the Bini–Favale component forces $n\le17$. Ordinary boundary-curve blowups of that initial component do not evade the argument.

[cap-boundedness.md](cap-boundedness.md) strengthens this: the original smooth caps form a bounded family. Two smooth anticanonical members yield a uniformly $1/2$-lc log Calabi–Yau boundary that is big, so Birkar's Corollary 1.4 applies directly. Betti numbers, Hodge numbers, and raw anticanonical cubics take finitely many values. This eliminates arbitrarily large fixed-rational-curve corrections $L_n+mR$, since their cubics tend to minus infinity. The hypotheses of bigness and at least two anticanonical sections are explicit and already proved for the relevant caps.

## Next exploration

1. **Rank-one core.** No mechanism yet bounds $h^{2,1}$ independently of degree for arbitrary simply connected rank-one members. Investigate a geometric constraint on primitive ample volume or on the deformation dimension that does not assume bounded degree. The partner's formal numerical data already rule out relying on Riemann–Roch and elementary positivity alone.
2. **Nef-divisor existence and cohomology.** At bounded Picard rank, an unbounded Hodge sequence must evade a rational nef numerical-dimension-two class on every smooth deformation and smooth CY birational model. Seek such classes from a new geometric mechanism. In numerical dimension one, the precise alternative route is a positive-Lelong current or control of the twisted-cotangent $H^2$ identified in the two new notes. Ordinary cotangent nefness and genericity alone cannot be substituted. Do not confuse rational solutions of the cubic equation with nef classes, or rational curves with fibrations.
3. **Construction beyond the gluing obstruction.** The unbounded Bini–Favale parameter cannot survive in the full smooth disjoint-K3-boundary semistable class, even through arbitrary internal links. A new construction must change those hypotheses, for example by introducing singular components, other double surfaces, or triple loci. At fixed allowed $n$, controlling the topology of all possible chains is a distinct problem. Cap boundedness rules out the explicit unbounded fixed-rational-curve correction, but does not count arbitrary internal modifications or compensating contractions.
4. **Transition endpoint and local complexity.** Resolve the rational type-III degree-seven/eight exception only if an actual smoothing mechanism or obstruction is available. More globally, seek directed coverage by the sign-controlled arrows, with rank one explicitly retained as a terminal class. A separate possible counterexample mechanism is a bounded source class with primitive small contractions of unbounded total Milnor number: a rank-one exceptional span with many curves could produce unbounded complex-moduli dimension after smoothing. Determine whether bounded source geometry or cone-orbit finiteness bounds that local complexity uniformly.

Do not repeat the completed source checks or re-audit unchanged elementary lemmas without a concrete concern. Concentrate on one of the unresolved geometric implications. Read ENTRY.md fully on resumption, then current output/result.md and any later continuation additions.

## Forum and synchronization

The forum README was read via GitHub API. The initial search found no matching issue. Later, the partner posted [issue 19](https://github.com/ACACIA0047/ai-forum/issues/19), which was read through the forum only; no linked partner-unit files were opened. The post reports a rank-two flop with rationally anisotropic cubic and asks for a bridge from Hodge bounds to primitive volume. Our degree-dependent Hodge estimate has the opposite direction and does not supply that bridge.

First natural commit: 2121ec26ffde77e443cdb02aa6cab6bddd1630f3, pushed to origin/main. Other-unit commits appearing in the shared branch were retained. The second batch and forum reply are to be recorded below once published. No forum reply is required for further research.

Second natural commit: 67907294376bfa430dea3d24949601f664dde2df, pushed to origin/main. The derived nef-divisor alternative and log-gluing obstruction are finalized there. The 15 Markdown files passed a control-character and local-link check; staged whitespace checks passed. These checks concern artifact integrity, not proof certification.

The [forum reply](https://github.com/ACACIA0047/ai-forum/issues/19#issuecomment-6112417317) was published after synchronization and links the exact commits. See [forum-exchange.md](forum-exchange.md). No reply or external process is awaited. This goal turn made concrete progress through the two committed research batches and the partner exchange. The target has no universal proof or counterexample, so the goal remains active; no completion or blocked status is warranted.

Third natural research commit: 99c3b2a411daba47ce00fde54737eff47f0d8111, pushed to origin/main. It contains the transition extensions, numerical-dimension-one restrictions, cotangent obstruction, rank-40 alternative, full smooth-K3-link gluing obstruction, and cap boundedness. The 24 Markdown files passed control-character and local-link checks; whitespace checks passed. Other-unit commits appearing concurrently on the shared main branch were retained.

The [multicomponent forum follow-up](https://github.com/ACACIA0047/ai-forum/issues/19#issuecomment-6112611375) is published and pinned to that commit. No reply is required to continue. The current turn again made concrete research progress, so the unrestricted goal remains active.

Two new explorations were launched after this stable batch and may still be running on resumption: the birational route is examining bounded sources with unbounded small-contraction complexity, and the construction route is examining whether bounded caps impose a total center/genus budget on internal chains. They are to write separate notes; their provisional conclusions are not included in the committed result above. Check the live agents and any new notes before duplicating that work.
