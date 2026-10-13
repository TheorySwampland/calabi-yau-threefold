# Volume bound at a fixed heavy degree

Date: 2026-10-14. Status: an exact strengthening of the scalar bound in [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md). The proof concerns the scalar expression alone, so it applies whenever the geometric argument has established that expression as a lower bound.

## Result

Fix \(r>2\). For \(0<s\le1\), let \(t=t(s)>0\) be the positive root of

\[
(r-2)t^2-2(1+s^2)t-(r+2)s^2=0.
\tag{1}
\]

Then \(t>s\), and

\[
V(s,r):=2(t+1)^2\left(\frac2s+\frac2{t-s}-1\right)
\ge \frac{4r^3}{(r-2)^2},
\tag{2}
\]

with equality if and only if \(s=1\).

## Proof

The positive root in (1) is unique and smooth for \(s>0\): its derivative with respect to \(t\), divided by two, is

\[
(r-2)t-(1+s^2)
=\sqrt{(1+s^2)^2+(r^2-4)s^2}>0.
\]

Equation (1) is equivalent to

\[
r=\frac{2(t+1)(t+s^2)}{t^2-s^2}.
\tag{3}
\]

Its right numerator is positive; hence \(t>s\). Implicit differentiation of (1), followed by substitution from (3), gives

\[
t'(s)
=\frac{s(r+2+2t)}{(r-2)t-(1+s^2)}
=\frac{2st(t+1)^2}{T},
\qquad
T=s^4+s^2t^2+4s^2t+s^2+t^2>0.
\tag{4}
\]

Differentiating the expression in (2) along this root gives the exact identity

\[
\boxed{
\frac{dV}{ds}
=-\frac{4t^2(1-s)^2(2s+1)(t+1)^2}{s^2T}.
}
\tag{5}
\]

Thus \(V\) is strictly decreasing on \((0,1)\). At \(s=1\), equation (1) gives

\[
t(1)=\frac{r+2}{r-2},
\qquad
V(1,r)=\frac{4r^3}{(r-2)^2}.
\]

This proves the inequality and its equality statement.

## Exact gap

An independent factorization gives a derivative-free certificate. Put

\[
A=t(1+s^2)+2s^2,
\qquad
Q=s^3+s^2t+3s^2+st+2t.
\]

Using (3), one obtains

\[
\boxed{
V(s,r)-\frac{4r^3}{(r-2)^2}
=\frac{2t^2(t+1)^2(1-s)^3Q}{s(t+s)A^2}.
}
\tag{6}
\]

Every factor other than \((1-s)^3\) is strictly positive in the prescribed domain. This directly proves both parts of (2).

## Projective-space consequence

In the rational-center boundary argument, \(r=J R_0\) is the anticanonical degree of the unique heavy center and \(J=-K_V\). When \(V=\mathbb P^3\), one has \(J^3=64\) and \(r\) is a positive multiple of four. The scalar estimate therefore gives

\[
64\ge\frac{4r^3}{(r-2)^2}.
\tag{7}
\]

The function on the right has derivative

\[
\frac{d}{dr}\frac{4r^3}{(r-2)^2}
=\frac{4r^2(r-6)}{(r-2)^3},
\]

so it increases for \(r\ge6\). Its value at \(r=12\) is \(1728/25>64\). Consequently only

\[
\boxed{r=4\quad\text{or}\quad r=8}
\tag{8}
\]

can occur. For \(r=4\), equality in (7) forces \(s=1\), hence \(\lambda=0\), \(t=3\), and heavy coefficient \(c_0=4\). Every light rational coefficient is zero by equation (6) of the preceding volume note. For \(r=8\), the endpoint lower bound is \(512/9\), so this scalar argument alone does not settle that case.

## Verification

The derivative proof and the exact gap were obtained independently. The identities (4), (5), and (6) were then reduced symbolically over \(\mathbb Q(s,t)\), after eliminating \(r\) by (3). The mathematical proof uses the displayed identities and positivity of their denominators; numerical sampling is not needed.
