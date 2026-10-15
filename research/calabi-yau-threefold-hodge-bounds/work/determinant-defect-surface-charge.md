# Charging the determinant defect to a surface Chern class

Status: complete deductions conditional on the stated surface hypotheses, pending separate independent review. This is a geometric route independent of the global Euler theorem. In the full foliation residual, unconditional fixed-Chern bounds for both nonfree corrections are already supplied by [the determinant–Ext synthesis](determinant-defect-ext-length.md); this note does not replace those bounds with an Euler-sign conclusion.

## Result

Let \(E\) be a rank-two reflexive sheaf on a smooth projective threefold \(X\), with finite nonfree locus, and put

\[
T=\mathcal E xt^1_X(E,\mathcal O_X).
\]

Let \(C\) be a pure curve cycle, with generic multiplicities \(\mu_B\), and let \(\Delta_B\) be the determinant defect on the normalization of each reduced component as in [The punctual correction in reflexive foliation incidence](reflexive-incidence-euler-correction.md). Suppose a smooth surface \(S\subset X\) contains the reduced support of the selected components of \(C\). Then

\[
\boxed{
\sum_B\mu_B\deg\Delta_B
\le \sum_{x\in S}\operatorname{mult}_x(C)\,q_x,
\qquad
\sum_xq_x=c_2(E)S-c_2\bigl((E|_S)^{**}\bigr),
}
\tag{1}
\]

where, for a local equation \(h\) of \(S\),

\[
q_x=\operatorname{length}_{\mathcal O_{X,x}}(T_x/hT_x).
\tag{2}
\]

In particular, if the extra positivity condition

\[
c_2\bigl((E|_S)^{**}\bigr)\ge0
\tag{3}
\]

holds, then the determinant defect is bounded by a second-Chern intersection. For a very ample divisor \(H\) and \(S\in|aH|\),

\[
\boxed{
\sum_B\mu_B\deg\Delta_B
\le a\,(H[C])\,c_2(E)H.
}
\tag{4}
\]

This is a conditional geometric bound. Neither existence of such a smooth surface nor (3) follows here from the residual Calabi–Yau hypotheses. The calculation identifies the additional statement needed to turn the local Ext comparison into a bound independent of \(\lambda=\operatorname{length}T\).

## The surface defect

The restriction \(E|_S\) is torsion-free. Away from the finite nonfree locus this is immediate. At a remaining point, \(E\) has depth at least two, and the local equation \(h\) is a nonzerodivisor on \(E\); thus \(E/hE\) has depth at least one. Any torsion on the surface would be supported at finitely many points, which this depth excludes.

Since \(S\) is smooth, \((E|_S)^{**}\) is locally free, and there is an exact sequence

\[
0\longrightarrow E|_S
\longrightarrow(E|_S)^{**}
\longrightarrow Q_S\longrightarrow0
\tag{5}
\]

with \(Q_S\) of finite length. At a point, take a free resolution

\[
0\longrightarrow A\longrightarrow B\longrightarrow E\longrightarrow0.
\]

Restriction remains exact because multiplication by \(h\) is injective on \(E\). Dualizing the restricted resolution gives

\[
\mathcal E xt^1_S(E|_S,\mathcal O_S)
\simeq T\otimes\mathcal O_S.
\tag{6}
\]

Dualizing (5) identifies the left side of (6) with \(\mathcal E xt^2_S(Q_S,\mathcal O_S)\). Local duality on the regular surface preserves the length of a finite-length module. Hence

\[
\operatorname{length}(Q_S)_x=q_x.
\tag{7}
\]

The second Chern class of (5), or its degree-two Chern character, gives

\[
c_2(E)S
=c_2\bigl((E|_S)^{**}\bigr)
+\operatorname{length}Q_S.
\tag{8}
\]

The left side is the ordinary resolution-defined restriction of \(c_2(E)\); no local freeness of \(E\) at \(S\) is being assumed.

## The branch comparison

Fix a normalized branch \(b\) of \(C\) through \(x\), with DVR \(D_b\). Write \(e_b\) for its multiplicity. The Smith-normal-form calculation in [Determinant defect and Ext length](determinant-defect-ext-length.md) gives

\[
\operatorname{ord}_b\Delta_B
=\operatorname{length}_{D_b}(T_x\otimes D_b).
\tag{9}
\]

Because the surface contains this branch, \(h\) acts as zero on \(D_b\). Therefore

\[
T_x\otimes D_b=(T_x/hT_x)\otimes D_b.
\]

Tensoring a composition series of the finite-length \(\mathcal O_{S,x}\)-module \(T_x/hT_x\) with \(D_b\), and using right exactness, yields

\[
\operatorname{ord}_b\Delta_B\le e_bq_x.
\tag{10}
\]

Here \(\operatorname{length}_{D_b}(k(x)\otimes D_b)=e_b\). Summing (10) with the curve multiplicities proves the first assertion of (1). For a very ample \(H\), a hyperplane through \(x\) avoiding every curve component gives

\[
\operatorname{mult}_x(C)\le H[C].
\]

Equations (1), (3), and (8) now prove (4).

## The unresolved geometric condition

For the foliation application, \(E^*\) is generically nef on \(X\), \(\det E^*\) is nef of numerical dimension one, and \(c_2(E)H\ge0\). These assertions concern general complete-intersection curves on \(X\). They do not by themselves assert generic nefness, or the needed second-Chern positivity, for the bundle \((E|_S)^{**}\) on a prescribed surface containing the singular curve.

The surface in this argument is also required to be smooth along that curve. A curve of embedding dimension three at a point cannot lie on a smooth local surface there. Thus even before (3), the proposed surface may fail to exist. The argument can instead be applied to any selected collection of branches that does lie on such a surface.

The earlier [surface nef trigger](foliation-chern-equality-splitting.md) concerns smooth ample surfaces avoiding the nonfree points. Such a surface has \(Q_S=0\), so it cannot charge the determinant defect through (8). The present restriction identity addresses surfaces through those points and exhibits exactly what a stronger restriction theorem would have to control.

No unconditional determinant-defect bound in terms of \(c_2(E)H\) is proved here.
