# Targeted linear elimination for the unrestricted cubic source

Date: 2026-10-16. Status: an exact finite algorithm and membership criterion. This note supplies a way to combine the direct cubic term, forced-companion term, and actual ambient base relations without computing a full tangent basis. It does not evaluate the remaining unrestricted source.

## Input and normalization

Use the notation and Taylor normalization of [the cubic-source calculation](flag-coupled-union-cubic-source.md):

\[
\mathcal F(v)=dv+B(v,v)+C(v,v,v)+O(v^4).
\]

Write \(V\) for all homogeneous quadratic-tail coefficients, \(V_J\subset V\) for corrections preserving the straightened union, and

\[
d_J:V_J\longrightarrow\mathcal E,\qquad
d_{\mathrm{amb}}:V\longrightarrow\mathcal E,\qquad
Z=\ker d_J.
\tag{1}
\]

The accepted first- and second-order preservation results permit this normalization. One may retain the tangent vectors from ambient coordinate changes in \(Z\); quotienting by those vectors is not necessary for the elimination below. Equivalently, impose a compatible linear gauge before forming (1).

Let \(I_2\subset\operatorname{Sym}^2 Z^\vee\) be the space of ambient quadratic base equations. The accepted quadratic theorem identifies it with the quadratic equation space for the preserving problem. Let \(P\) be one of the three normalized union-target rows. The already established adjoint identity gives

\[
U_P(a)=PC(a,a,a)-\lambda^P_a B(a,a),
\qquad
\lambda^P_a d_J=2PB(a,-)|_{V_J},
\tag{2}
\]

as a class modulo \(Z^\vee I_2\). Direct and companion terms in (2) must be added before taking a projected image: their separate images can overestimate the surviving source.

All vector spaces below are finite, and all maps split by the residual character. No enumeration of irrelevant characters is required once the scalar-coefficient support of the selected forms is known.

## Compute a selected tangent image without a tangent kernel

Suppose selected scalar expressions depend on a correction \(a\) only through a linear feature map

\[
H:V_J\longrightarrow W.
\]

The required tangent input is \(W_Z=H(Z)\), not a basis of \(Z\). Its annihilator is exactly

\[
W_Z^\perp
=\{\eta\in W^\vee:H^*\eta\in\operatorname{im}d_J^*\}.
\tag{3}
\]

This follows from \((\ker d_J)^\perp=\operatorname{im}d_J^*\). Thus row-reduce \(d_J\), reduce the rows of \(H\) modulo its row space, and retain the linear dependencies among those reduced rows. Their annihilator determines \(W_Z\). In particular,

\[
\dim W_Z=
\operatorname{rank}\begin{pmatrix}d_J\\H\end{pmatrix}
-\operatorname{rank}d_J.
\tag{4}
\]

This operation computes neither a basis of the full kernel nor companion vectors. Choose coordinates \(y_1,\ldots,y_k\) on \(W_Z\), where \(k\leq\dim W\). Every selected quadratic or cubic form factoring through \(H\) can now be restricted to the tangent space by substitution into this small image.

The same device computes images of residual-row spaces. For example, the selected quadratic-obstruction image is the image of

\[
\{\mu\in\mathcal E^\vee:\mu d_{\mathrm{amb}}=0\}
\longrightarrow\operatorname{Sym}^2 W_Z^\vee,
\qquad \mu\longmapsto\mu B(a,a).
\tag{5}
\]

Apply (3) to this dual linear system to obtain its image, without computing the full left kernel of \(d_{\mathrm{amb}}\). A chosen image basis may be accompanied by one row-combination witness per basis vector.

The feature map must include every coefficient functional occurring in the selected forms. For a bilinear expression \(\mu B(a,b)\), its first-factor coefficient functionals belong in \(H\), while its second factor remains an arbitrary vector of \(V_J\). Merely retaining the detecting-head values of \(a\) is insufficient unless the bounded reduction trace proves that dependence statement.

## Gauge projection requires an actual slice

Suppose the seven detecting representatives have first been separated off, leaving the zero-detecting-head tangent space \(Z_0\). Let \(D_0\subset Z_0\) be the image of ambient derivations preserving both \(J\) and that detecting-head normalization. Then

\[
H(Z_0)/H(D_0)=0
\]

means that every visible feature can be removed by a permitted coordinate change. It does not mean \(H(a_0)=0\) for every \(a_0\in Z_0\). Substitution of zero for those features before choosing a coordinate slice would be incorrect.

Choose a linear complement

\[
H(Z_0)=H(D_0)\oplus L
\]

and a linear right inverse \(\sigma:H(D_0)\to D_0\) of \(H\). With \(\pi_D\) the projection to \(H(D_0)\), replace

\[
a_0\quad\text{by}\quad
a_0-\sigma\pi_DH(a_0).
\tag{5a}
\]

This puts its feature vector in \(L\). Every gauge orbit meets the linear slice \(Z_0\cap H^{-1}(L)\); its residual gauge is \(D_0\cap\ker H\). If the quotient image is zero, take \(L=0\), so imposing \(H(a_0)=0\) is justified. Compute the feature image on this restricted space by appending the slice's linear equations to the matrix in (3). The derivation feature image \(H(D_0)\) itself can be computed from the ambient derivation matrix, with its normalization constraints, by another instance of (3); a full derivation or tangent kernel is unnecessary.

The chosen first-order coordinate change extends to a formal ambient change. Its action on the quadratic companion must be included. The invariant object is the combined class \(PC-\lambda B\) modulo \(Z^\vee I_2\), not either summand evaluated on unrelated gauges. Thus fix (5a), or an equivalent explicit linear section, before constructing the final source tensors. If the feature set later grows, either normalize the new features using the residual gauge \(D_0\cap\ker H\), or replace the slice and transform the whole calculation consistently. A zero projected image on one feature list cannot be used as literal vanishing on a larger list.

## Which ambient cubic terms are actual cubic relations

Consider a normalized ambient equation map with homogeneous terms

\[
q_2(a)+q_3(a)+O(a^4).
\]

A homogeneous cubic \(U\) vanishes in the ambient base modulo fourth order if and only if

\[
U\in Z^\vee I_2+
q_3^*\bigl(\ker q_2^*\bigr),
\tag{6}
\]

where \(q_i^*\) sends a constant obstruction-row combination to its degree-\(i\) polynomial.

Indeed, modulo fourth order a combination of the base equations uses constant multipliers \(\alpha_i\) and linear multipliers \(\ell_i(a)\). Its quadratic term is \(\sum_i\alpha_iq_{2,i}\), which must vanish identically because \(U\) is homogeneous cubic. Its cubic term is then

\[
\sum_i\alpha_iq_{3,i}+\sum_i\ell_iq_{2,i}.
\]

This proves both directions of (6).

It is consequently incorrect to add every individual \(q_{3,i}\) to a cubic relation space merely because one is working modulo \(I_2\). The quadratic leading terms must first cancel by a constant row combination. For example, the base equation \(x^2+y^3=0\) does not imply that the homogeneous cubic \(y^3\) vanishes modulo fourth order; its quadratic term cannot be discarded.

This distinction also matters computationally: (6) asks for the image of a kernel, but that image can be computed by the same adjoint method as (3), or by a block membership solve. One need not construct the kernel itself.

## An adjoint for every new ambient cubic relation

Define the space of residual rows

\[
\mathcal L=
\left\{\mu\in\mathcal E^\vee:
\mu d_{\mathrm{amb}}=0,
\quad \mu B(a,a)=0\text{ identically for }a\in Z\right\}.
\tag{7}
\]

These are precisely the ambient obstruction-row combinations whose quadratic leading term cancels. Characteristic zero and polarization imply

\[
2\mu B(a,z)=0\qquad(a,z\in Z).
\]

For fixed \(a\), the functional \(2\mu B(a,-)|_{V_J}\) therefore kills \(\ker d_J\). Solve the adjoint equation

\[
\lambda^\mu_a d_J=2\mu B(a,-)|_{V_J}.
\tag{8}
\]

Its solution may be chosen linearly in \(a\). Then

\[
H_3(\mu)=\mu C(a,a,a)-\lambda^\mu_aB(a,a)
\pmod{Z^\vee I_2}
\tag{9}
\]

is the genuine ambient cubic relation represented by \(\mu\).

To prove (9), let \(b\in V_J\) be any quadratic companion on the quadratic-compatible base, so \(d_Jb=-B(a,a)\) there. The cubic obstruction evaluated by \(\mu\) is

\[
\mu\bigl(C(a,a,a)+2B(a,b)\bigr)
=\mu C(a,a,a)-\lambda^\mu_aB(a,a).
\]

Changing \(b\) adds an element of \(Z\) and does not affect this expression. Changing the extension of \(\lambda^\mu_a\) adds a linear multiple of a quadratic obstruction equation. The accepted equality of the pair and ambient quadratic ideals makes that ambiguity exactly \(Z^\vee I_2\). Thus (9) is independent of every choice in the required quotient.

Equations (6)–(9) give the usable criterion

\[
\boxed{
[U_P]=0\text{ on the ambient base through degree three}
\iff
U_P\in Z^\vee I_2+H_3(\mathcal L).
}
\tag{10}
\]

Both sides of the comparison now use companion-free adjoints. No actual quadratic companion is required, even for a tangent pair that is obstructed before imposing the quadratic base ideal.

## One coupled linear certificate

The preceding calculation can be performed without separate bases of \(\mathcal L\) or \(I_2\). Fix a target character \(w\), and use finite feature coordinates \(y_i\) sufficient for all expressions in the proposed certificate. Seek unknown constant residual rows \(\mu\), rows \(\lambda_i\), and quadratic-obstruction rows \(\kappa_i\) satisfying

\[
\begin{aligned}
\mu d_{\mathrm{amb}}&=0,\\
\mu B(a,a)&=0\quad\text{on }W_Z,\\
\left(\sum_i y_i\lambda_i\right)d_J
&=2\mu B(a,-)|_{V_J},\\
\kappa_i d_{\mathrm{amb}}&=0,\\
U_P(a)&=\mu C(a,a,a)
-\left(\sum_i y_i\lambda_i\right)B(a,a)
+\sum_i y_i\kappa_iB(a,a).
\end{aligned}
\tag{11}
\]

The last equality is an equality of homogeneous cubics after restriction to \(W_Z\). Every equation in (11) is linear in the unknown row coefficients. The apparent products involve only fixed coefficient tensors and unknown scalars. The \(\kappa_i\) terms represent arbitrary linear multiples of quadratic base equations, and (7)–(9) prove that a solution is exactly a certificate of (10), provided the selected feature and row spaces are exhaustive for the target.

A successful solution remains a valid certificate even when it uses only a subset of possible residual rows: verify the row identities against the full relevant linear maps and the polynomial identity against the exact reduction tensors. Failure of such a restricted solve is not evidence of nonvanishing. The omitted rows may supply another certificate.

An alternative implementation, when polynomial images have already been computed, uses matrices whose columns are \(q_{2,i}\), \(q_{3,i}\), and the products \(y_jq_{2,i}\). Test

\[
\begin{pmatrix}
Q_2&0\\
Q_3&M_2
\end{pmatrix}
\binom{\alpha}{\ell}
=\binom{0}{U_P}.
\tag{12}
\]

The upper block enforces quadratic cancellation. Omitting that block makes the test unsound. Formula (11) additionally eliminates the need to compute \(Q_3\) using companion vectors.

## Finite support and completeness

For target character \(w\), \(\mu\) belongs to residual weight \(w\). A feature \(y_i\) of tangent character \(\alpha\) uses an adjoint in complementary weight \(w-\alpha\); its quadratic-obstruction multiplier has that same complementary weight. Quadratic and cubic scalar monomials are retained only when their characters sum to the relevant row character.

A practical sequence is therefore:

1. Combine the bounded direct source and known forced-companion source into \(U_P\), and collect their scalar coefficient functionals.
2. Use (3) to compute only the image of those functionals on the compatible tangent space.
3. Collect the scalar inputs of each proposed ambient residual row, its quadratic form, and its required adjoint. Enlarge the feature set and repeat the image computation only when a new input actually appears.
4. Assemble (11), or (12) if its polynomial images are available, with all off-target coefficients retained as zero right-hand-side conditions.
5. Solve for an identity certificate. For a nonvanishing conclusion, finish the exact support closure described below instead of stopping after an unsuccessful restricted solve.

For any fixed polynomial membership matrix, a sparse completeness rule is elementary. Regard its row monomials and its generator columns as a bipartite incidence graph. Start from the monomials of \(U_P\); whenever a row is included, include every column incident to it, and then every row incident to those columns. Repeat to closure. Components disjoint from the right-hand side can be removed because their equations have zero right-hand side and use disjoint unknowns. The resulting connected block gives exactly the same membership answer as the full matrix.

In (12), the quadratic rows are part of this graph even though their right-hand sides are zero. They must be included when a selected cubic generator column meets them. This retains the quadratic-cancellation condition during support pruning. In a formulation using original coefficient variables rather than tangent coordinates, also retain the appropriate products of the linear tangent equations; those products can connect a visible monomial to hidden coefficient slots.

This graph rule is a certification method, not a promise that a small selected support is already exhaustive. Linear restriction to the tangent image, or elimination of a hidden variable, can create cancellations. Whenever the feature set is enlarged, recompute the affected linear image and coefficient block. The process is finite because the tail, residual, and degree-three monomial spaces are finite, but it can grow to the full relevant character block. There is no unconditional theorem here that the known seven-dimensional detecting image alone controls all unrestricted cubic relations.

## Cost and output

For a character block with \(n\) tail coefficients, \(r\) linear rows, and \(m\) selected feature rows, a dense upper bound for echelon preprocessing and feature reduction is \(O((r+m)n^2)\) field operations. Streaming the rows avoids storing a full tangent kernel. Subsequent calculations use \(k=\dim H(Z)\leq m\) feature coordinates. Their ungraded quadratic and cubic coefficient counts are at most

\[
\binom{k+1}{2},\qquad\binom{k+2}{3};
\]

the residual character restriction usually keeps only a subset. If the final coupled matrix has \(R_0\) rows and \(C_0\) unknowns, ordinary dense elimination costs at most \(O(R_0C_0\min(R_0,C_0))\) field operations; exact sparse elimination can be substantially smaller. These are field-operation bounds, not bounds on rational coefficient bit growth.

A positive result should retain the feature-image row witnesses, the adjoint rows, and the final identity (11). A negative complete membership result can retain a left-annihilator witness for (12) whose pairing with \((0,U_P)\) is nonzero. Such a witness proves that the cubic source survives in the third-order ambient base. It does not by itself produce a formal arc or an integral generic fiber: higher ambient equations can still eliminate that class on every arc.

The reduction separates three tasks that must all be handled for an unrestricted conclusion: exact source support, exact tangent feature image, and ambient cubic membership with quadratic cancellation. It permits targeted computations for each task and does not substitute selected sector checks for any of them.
