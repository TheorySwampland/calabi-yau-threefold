# Envelope continuity and the collapsing positivity margin

Date: 2026-10-14. Status: a precise reduction and a sharp obstruction to one regularization mechanism. In the one-point continuous quotient case, continuity of all smooth-obstacle envelopes would imply rigidity of every positive current in the class, including the canonical current. Any distinct bounded canonical current therefore produces a bounded discontinuous envelope with a smooth obstacle. The regularization step that repairs lost positivity by mixing with a Kähler current has an unavoidable collapsing margin.

## Setting

Assume the continuous potential quotient in [potential quotient](quotient-null-potential-quotient.md) is a point. Fix an interior null class \(D\) for which the Green linear representative is positive, and write

\[
L(D)=\theta+dd^c\psi\ge0,
\qquad \psi\in C^{0,\beta}(X),
\tag{1}
\]

where \(\theta\) is smooth. A positive sum of the selected independent Green currents supplies such a class. The argument does not assert positivity of \(L(D)\) for every class admitting a bounded positive representative.

The one-point theorem states that every continuous \(\theta\)-psh potential is \(\psi\) plus a constant. The accepted canonical potential \(\phi_D\) is bounded, but its continuity is not known. Also

\[
D^3=0,\qquad a=D^2H>0,
\tag{2}
\]

where \(h\in H\) is Kähler.

## An exact envelope reduction

For a smooth real function \(f\), define

\[
E_\theta(f)=\left(\sup\{u\in\operatorname{PSH}(X,\theta):u\le f\}\right)^*.
\tag{3}
\]

This is a bounded \(\theta\)-psh function: \(\psi-C\) is an admissible lower bound for sufficiently large \(C\), and continuity of \(f\) gives \(E_\theta(f)\le f\), including after upper semicontinuous regularization.

**Proposition.** Under (1) and the one-point quotient assumption, the following conditions are equivalent.

* Every envelope \(E_\theta(f)\) with smooth obstacle \(f\) is continuous.
* Every bounded positive current in \(D\) equals \(L(D)\).
* Every positive closed current in \(D\) equals \(L(D)\).

**Proof.** Let \(u\) be any bounded \(\theta\)-psh potential. Choose smooth functions \(f_j\downarrow u\), and put \(e_j=E_\theta(f_j)\). The elementary envelope construction gives

\[
u\le e_{j+1}\le e_j\le f_j,
\qquad e_j\downarrow u.
\tag{4}
\]

If every \(e_j\) is continuous, the one-point theorem gives \(e_j=\psi+c_j\). The limit in (4) then gives \(u=\psi+c\). This proves the first implication. Conversely, every envelope in (3) is bounded, so bounded rigidity makes it \(\psi\) plus a constant and hence continuous.

For the remaining implication, let \(u\) be an arbitrary \(\theta\)-psh function, possibly unbounded. Its truncations

\[
u_j=\max\{u,\psi-j\}
\tag{5}
\]

are bounded \(\theta\)-psh functions and decrease to \(u\). Bounded rigidity gives \(u_j=\psi+c_j\). Since \(u\not\equiv-\infty\), the decreasing constants \(c_j\) have a finite limit, and \(u=\psi+c\). The reverse implication is immediate. \(\square\)

The smooth-majorant and decreasing-envelope construction in (4) is the elementary part of [Eyssidieux–Guedj–Zeriahi, *Continuous approximation of quasiplurisubharmonic functions*, proof of Theorem 2.3](https://arxiv.org/pdf/1311.2866#page=5). It does not require the class to be big. The theorem's subsequent assertion that these envelopes are continuous assumes bigness and does not cover \(D^3=0\).

**Canonical consequence.** If \(\mathsf P_D\ne L(D)\), then every smooth decreasing majorant sequence \(f_j\downarrow\phi_D\) has discontinuous envelopes \(E_\theta(f_j)\) for all sufficiently large \(j\). Indeed, infinitely many continuous envelopes would provide a subsequence \(\psi+c_{j_k}\downarrow\phi_D\), contradicting the inequality of currents.

This gives a concrete consequence of a hypothetical failure of canonical identification. It does not prove that such a failure occurs. Conversely, proving continuity for a cofinal sequence of these particular envelopes would suffice to identify \(\mathsf P_D\). Proving continuity for every smooth obstacle would establish the stronger full rigidity proposition above.

## The sharp positivity margin

**Lemma.** Let \(t>0\), and let \(S_t\) be any closed current in \(D+tH\) satisfying

\[
S_t\ge\varepsilon h.
\tag{6}
\]

Then \(\varepsilon\le t\). The bound is attained by \(L(D)+th\).

**Proof.** The class \(D+(t-\varepsilon)H\) is pseudoeffective. Its intersection with the square of the nef class \(D\) is nonnegative. Using (2),

\[
0\le D^2\bigl(D+(t-\varepsilon)H\bigr)
=(t-\varepsilon)a.
\tag{7}
\]

Since \(a>0\), this proves the bound. Positivity of \(L(D)\) proves attainment. \(\square\)

Thus changing the auxiliary Kähler current cannot provide a fixed positive lower bound along \(D+tH\). This is a cohomological restriction, not a weakness of the particular Green reference.

For example, suppose regularizing a potential in this approaching class gives a current \(A_{t,\delta}\ge-r(\delta)h\). A convex repair with a Kähler current satisfying (6) gives only

\[
(1-s)A_{t,\delta}+sS_t
\ge\bigl(s\varepsilon-(1-s)r(\delta)\bigr)h.
\tag{8}
\]

To certify positivity using these lower bounds, one needs

\[
s\ge\frac{r(\delta)}{r(\delta)+\varepsilon}
\ge\frac{r(\delta)}{r(\delta)+t}.
\tag{9}
\]

A repair whose mixing proportion tends to zero therefore requires \(r(\delta)=o(t)\). Formula (9) concerns this specific positivity-repair argument; it does not exclude another regularization method exploiting additional geometry.

The same loss is visible in the recent [Dang–Zhang–Zhou, *Uniqueness and Stability of Monge–Ampère Potentials in Big Cohomology Classes*, proof of Theorem 1.2](https://arxiv.org/html/2609.00810v1#S4). Its modulus estimate uses a Kähler current \(\theta+dd^c\psi_0\ge\varepsilon_0\omega_X\), repairs the Kiselman regularization by dividing its curvature error by \(\varepsilon_0\), and obtains constants containing an exponential in \(1/\varepsilon_0\). For \(D+tH\) with \(\omega_X=h\), (7) forces \(\varepsilon_0\le t\); that argument consequently supplies no uniform modulus from the accepted data as \(t\downarrow0\).

## What remains missing

The Hölder Green potential gives bounded envelopes and a continuous reference for comparing them. It supplies no strict positivity in the lost complex direction. The established strong \(W^{1,2}\) convergence of the Ricci-flat potentials likewise does not prove continuity of the envelopes in (4).

The [boundary regularity obstruction](quotient-null-boundary-regularity.md) also prevents replacing the constrained canonical maximizer by the smooth \(\Gamma_2\)-admissible solution: that solution is not semipositive, and the canonical mixed-Hessian defect is nonzero. Therefore the envelope reduction, the collapsing family, and the smooth Hessian solution still do not identify \(\mathsf P_D\) with \(L(D)\). A new input must establish a suitable same-class envelope continuity statement or obtain canonical regularity without a uniform strictly positive reference.
