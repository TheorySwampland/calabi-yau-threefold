# The radical nef face is a Lorentz cone

Research date: 2026-10-16. Status: new deduction, pending separate independent review. This note combines the new nefness theorem with a real hyperplane criterion for cohomological $1$-ampleness. It identifies the entire divisor null face, including its irrational boundary.

## Setting and result

Keep the endpoint of [Null-prime wall elimination](null-prime-wall-elimination.md). Thus $Y$ is a projective $\mathbf Q$-factorial canonical threefold with a simply connected smooth projective crepant Calabi–Yau source $g:X\to Y$. The nef Cartier class $D$ has numerical dimension two and is nonsemiample. There are no $D^2$-null prime divisors. Put

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,
\qquad W=\mathbf RD+R,
\qquad
\mathcal F_D=\overline{\operatorname{Eff}}^1(Y)\cap(D^2)^\perp.
$$

The accepted radical results and the new [movable zero-cube nefness theorem](movable-zero-cube-nefness.md) give

$$
W^3=0,\qquad c_2(X)g^*W=0,
\qquad
\mathcal F_D=\operatorname{Nef}(Y)\cap W,
\qquad D\in\operatorname{relint}\mathcal F_D.
\tag{1}
$$

Fix an ample Cartier class $H$ and define a rational symmetric form on $W$ by

$$
Q(A,B)=\frac{HAB}{HD^2}.
\tag{2}
$$

Then $Q$ has signature $(1,\dim R)$, the summands in $W=\mathbf RD\oplus R$ are $Q$-orthogonal, and $Q(D,D)=1$. The two conclusions are

$$
\boxed{AB=Q(A,B)D^2\quad\text{in }N_1(Y)_{\mathbf R}
\quad\text{for every }A,B\in W,}
\tag{3}
$$

and

$$
\boxed{
\mathcal F_D
=\{B\in W:Q(B,B)\ge0,\ Q(D,B)\ge0\}.}
\tag{4}
$$

Thus the face is the whole closed future Lorentz cone selected by $D$. Its nonzero interior classes have numerical dimension two; its nonzero boundary classes have numerical dimension one. In particular, a nonzero radical forces real nef classes of numerical dimension one on this same model.

The form in (2) is independent of the choice of ample $H$: identity (3), and the fact that $D^2\ne0$, determine its coefficient uniquely.

## A one-dimensional image for products in the radical span

It suffices to prove (3) for $M,N\in R$, because $D^2=D^2$ and $DM=0$ in $N_1(Y)_{\mathbf R}$ by the definition of the radical.

By (1), for every fixed $M\in R$ and sufficiently small nonzero real $t$, the class

$$
B=D+tM
$$

is nef. It has numerical dimension two, since $B^3=0$ and $B^2H>0$ for small $t$. The intersection form $q_B$ has one positive direction, with any remaining nonzero directions negative. Moreover,

$$
q_B(D,D)=0,\qquad
q_B(D,A)=D^2A\quad\text{for every }A\in N^1(Y)_{\mathbf R}.
\tag{5}
$$

In particular, $D$ is nonzero in the nondegenerate Lorentz quotient of $q_B$. On its orthogonal hyperplane

$$
V_0=(D^2)^\perp,
$$

the form $q_B$ is negative semidefinite, and its radical is $\mathbf RD+\operatorname{rad}q_B$.

The class $N$ belongs to $V_0$. The identity $W^3=0$ also gives

$$
q_B(N,N)=0.
$$

For a negative semidefinite form, an isotropic vector lies in the radical. Consequently $q_B(N,U)=0$ for every $U\in V_0$. Since $q_D(N,U)=0$, this says

$$
MNU=0\quad\text{for every }U\in\ker(D^2).
$$

The linear functional $MN$ is therefore a multiple of $D^2$. Evaluation on $H$ computes that multiple and proves

$$
MN=\frac{HMN}{HD^2}D^2.
\tag{6}
$$

This proves (3).

The ample Hodge index form $q_H(A,B)=HAB$ has signature $(1,\rho(Y)-1)$. Its restriction to $W$ contains the positive vector $D$. Every $M\in R$ is orthogonal to $D$ for this form, because $HDM=0$. Thus $q_H$ is negative definite on $R$, proving the asserted signature of $Q$.

In particular, writing $B=aD+M$ with $M\in R$ gives the explicit formulas

$$
Q(B,B)=a^2+\frac{HM^2}{HD^2},\qquad
DB=aD^2,\qquad
B^2=Q(B,B)D^2.
\tag{7}
$$

## The future cone contains the nef face

Let

$$
\mathcal C^\circ
=\{B\in W:Q(B,B)>0,\ Q(D,B)>0\},
\qquad
\mathcal C=\overline{\mathcal C^\circ}.
$$

For $B\in\mathcal F_D$, nefness and (3) imply

$$
Q(B,B)=\frac{B^2H}{D^2H}\ge0,
\qquad
Q(D,B)=\frac{DBH}{D^2H}\ge0.
$$

Hence $\mathcal F_D\subseteq\mathcal C$. As $Q$ is negative definite on $D^\perp\cap W$, the only class with both $Q(B,B)\ge0$ and $Q(D,B)=0$ is zero. This identifies $\mathcal C$ with the right-hand side of (4).

## No timelike boundary remains, including an irrational one

Take any real class

$$
B\in\mathcal F_D\cap\mathcal C^\circ.
$$

It is nef, and (3) gives, for every prime surface $S\subset Y$,

$$
B^2S=Q(B,B)D^2S>0.
\tag{8}
$$

The [real hyperplane $1$-ampleness criterion](real-hyperplane-one-ampleness.md) therefore makes $B$ cohomologically $1$-ample as a real numerical class. Its proof applies to real $B$: actual null curves are countable, a very general ample section has ample $B$-restriction, and the restriction criterion for $1$-ampleness is open in the real numerical space. No rationality or effective multiple of $B$ is required at this step.

The $1$-ample cone is open. Choose a neighborhood $U$ of $B$ in $W$ on which every class is $1$-ample and has positive square against $H$. For a rational class $A\in U$, and sufficiently divisible positive integers $n$, Calabi–Yau Riemann–Roch on the smooth crepant source gives

$$
\chi\bigl(Y,\mathcal O_Y(nA+H)\bigr)
=\frac{n^2}{2}A^2H+\frac n2AH^2
+\chi\bigl(Y,\mathcal O_Y(H)\bigr).
\tag{9}
$$

Here $A^3=c_2(X)g^*A=0$ follows from $A\in W$. Cohomological $1$-ampleness kills the cohomology in degrees at least two for large $n$. Thus

$$
h^0\bigl(Y,\mathcal O_Y(nA+H)\bigr)
=\chi\bigl(Y,\mathcal O_Y(nA+H)\bigr)
+h^1\bigl(Y,\mathcal O_Y(nA+H)\bigr)>0.
$$

Effective divisors of class $nA+H$, divided by $n$, tend to $A$. Hence $A$ is pseudoeffective. As $W$ is rational, rational points are dense in $U$; closedness then gives

$$
U\subseteq\overline{\operatorname{Eff}}^1(Y)\cap W
=\mathcal F_D.
\tag{10}
$$

Consequently $\mathcal F_D\cap\mathcal C^\circ$ is open in $\mathcal C^\circ$. It is also relatively closed because $\mathcal F_D$ is closed, and it contains $D$. The future timelike cone $\mathcal C^\circ$ is connected. Therefore

$$
\mathcal C^\circ\subseteq\mathcal F_D.
$$

Taking closures and combining this with the reverse inclusion proves (4).

## Consequences and the remaining arithmetic step

For every nonzero $B\in\mathcal F_D$, one has $B^3=0$. Formula (3) gives the exact alternatives

$$
\nu(B)=
\begin{cases}
2,&Q(B,B)>0,\\
1,&Q(B,B)=0.
\end{cases}
\tag{11}
$$

For the second case, a nonzero nef class has $BH^2>0$, so its numerical dimension is exactly one. Every class in the face remains Chern-null on the smooth crepant source. No nonzero rational class in the face has an effective positive multiple, because any prime component of such a representative would have zero $D^2$ pairing.

There is also a moving description of the radical: for every $B\in W$,

$$
\{A\in W:Q(A,B)=0\}\subseteq\operatorname{rad}q_B,
\tag{12}
$$

directly from (3). For timelike $B$, the left-hand side has dimension $\dim R$; no claim of equality with the full radical is required here.

The [rational-boundary sequel](rational-boundary-rays-of-lorentz-face.md) applies Meyer's theorem: if $\dim R\ge4$, then this boundary contains a rational ray, and in fact its rational rays are dense. A rational isotropic ray also expresses $D$ as a positive rational combination of two nef numerical-dimension-one classes, extending $DB_1B_2\ge0$ to every pair of pseudoeffective divisor classes.

Thus an absolute bound for $\dim R$ is reduced to additional geometric control of this rational Lorentz cone of nef, Chern-null, noneffective classes. Clearing denominators on a rational boundary ray supplies a nef Cartier divisor of numerical dimension one on this same canonical model. The sequel records why infinitely many such rays still do not force twisted differential sections: the relevant Euler characteristics are zero and cohomological $1$-ampleness fails at the boundary. No semiampleness or absolute radical bound is claimed.
