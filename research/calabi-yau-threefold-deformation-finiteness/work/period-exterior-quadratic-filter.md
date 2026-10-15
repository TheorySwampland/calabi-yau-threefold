# A quadratic filter for the transported conifold

Date: 2026-10-16. This new arithmetic observation requires the parameter \(p\) in the norm-one complementary form \(w+pr\) of the [away-carrier reduction](period-exterior-away-carrier.md) to be even. It concerns the actual exterior braid orbit, rather than arbitrary primitive integral vectors with the same local conjugacy type.

Write a vector in the fixed symplectic basis as \((x,y,z,t)\), and reduce modulo two. The quadratic refinement

\[
q(x,y,z,t)=xz+yt+x+z+t\in\mathbf F_2
\tag{1}
\]

has polar form equal to the reduction of the symplectic form. For any vector \(v\), the transvection formula gives

\[
q(\tau_v s)-q(s)=\omega(v,s)\bigl(q(v)+1\bigr).
\tag{2}
\]

Thus a nonzero transvection preserves \(q\) precisely when \(q(v)=1\).

Use the actual exterior vectors

\[
\begin{aligned}
a&=(1,n+3,8,n+3),&
c&=(1,1-n,2,1-n),\\
e&=(2,1-2n,1,1-2n),&
r&=(0,0,1,0),\\
w&=(0,1,3,0),&
d&=(0,0,0,1).
\end{aligned}
\tag{3}
\]

Every vector in (3) has \(q=1\), for both parities of \(n\). Hence \(K=\tau_w\tau_d\tau_r^{-1}\), the four conifolds, and their inverse product \(T'_n\) all preserve \(q\). The whole exterior monodromy image preserves (1).

A braid transports each conifold vector by a word in that image. To restore the transported \(K\)-marking to the displayed matrix, choose the inverse of its conjugating word; this also preserves \(q\). Finally, the normal-form changes by powers of \(A=\tau_w\tau_d\) preserve \(q\). Therefore the vector in the simultaneous complementary normal form necessarily satisfies

\[
q(v)=1.
\tag{4}
\]

For four illustrative vectors, the values are

| Candidate | \(q(v)\) |
| --- | ---: |
| \(r\) | \(1\) |
| \(w\) | \(1\) |
| \(w+r\) | \(0\) |
| \(w-d+2r\) | \(1\) |

In general, \(q(w+pr)=1+p\), so the entire odd-\(p\) norm-one family is absent from this braid orbit. This argument does not use a convention for the orientation of the node, and does not exclude even \(p\) by itself.

The [new finite-field certificate](period-exterior-quadratic-filter.py) exhausts all sixteen vectors, verifies the quadratic transvection identity, and checks the actual generators for both parameter parities. It does not rerun the previous normal-form certificate.

```sh
uv run --no-project python research/calabi-yau-threefold-deformation-finiteness/work/period-exterior-quadratic-filter.py
```
