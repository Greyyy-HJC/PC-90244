# Appendix B. The two inequalities in the infinite tails

Use (1) of [the main proof](proof.md), the notation and the final table of [Appendix A](verification.md). Put $a=-3.5$. In this appendix the argument is $v$ unless specified otherwise. All constants with terminating decimals are exact rational bounds.

## B1. Positivity and a scalar equation

For $v\le a$, rewrite (1) as

$$
x'+(x_+y_++x_-y_-)x=y(x_+^2+x_-^2).
$$

The coefficient of $x$ is absolutely integrable on this half-line and $x(-\infty)=0$. The positive integrating factor and $y>0$ show $x\ge0$. If $x(v)=0$, then $x(s+1)=0$ for all $s\le v$ by the integral formula. Repetition contradicts $x(a)>0$. The profile is therefore positive, also on the other side by reflection.

On $(-\infty,a+1]$ both neighbors and their $y$ values are positive, and the integral of the damping coefficient from $-\infty$ to $a+1$ is less than $0.2$. Indeed use $\int_{-\infty}^{a}x<3\cdot10^{-7}$ and the next two unit-cell bounds $0.002,0.14$ from A4, with $|y|<1$. Hence $M(t)=\sup_{s\le t} x(s)\le e^{0.2}x(t)$ there. For $v\le a$ the integral formula also gives

$$
M(v)\le1.28\int_{-\infty}^{v+1}x(s)^2\,ds
\le1.28\left(3\cdot10^{-7} M(v)+M(v+1)^2\right).
$$

It follows that $x\le2 x_+^2$. In particular the tail ratio tends to zero. Put $\rho=x/x_+$ and $z=x_-/x_+=\rho_-\rho$. Then

$$
 x'=f x_+^2,\qquad f=y(1+z^2)-\rho(y_++z y_-).
$$

Here $0<\rho<0.004$, $0<\rho_-<4\cdot10^{-7}$, so $0.62<f<0.7$. We will also use $|f'/f|<0.1$. For explicit bounds, (1) gives $|y'|<0.002$, $|y_+'|<0.2$, $|x_+'|<0.02$ by the same table. Thus $|\rho'|\le0.7x_++2|x_+'|<0.042$, $|z'|<0.00017$. Substitution in the displayed expression gives $|f'|<0.04$. These bounds also give $u=x_+(y-\rho y_+)>0$. Reflection and A4 give positivity of $u$ everywhere.

## B2. Controlling a relative derivative as the amplitude vanishes

We prove, throughout $v\le a$,

$$
D=x'/x>6,\quad |D'|\le D^2/4,\quad
1.7D_+\le D\le2.3D_+ . \tag{B1}
$$

The key is to keep the actual positive function $f$ fixed. For a trial $X$ on $(-\infty,a]$, extend by the known $x$ on $[a,a+1]$. Write $m=x(a)$, $d=D(a)$, and

$$
I(v)=\int_{-\infty}^{v} f(s)X(s+1)^2\,ds,\quad
J=I(a),\quad
\mathcal T X=p(I),\qquad
p(r)=r+(m-J)(2r/J-r^2/J^2).
$$

The correction gives $p(J)=m$ and $p'(J)=1$, so the value and first derivative agree with the prescribed extension. The actual $x$ is fixed by $\mathcal T$.

Start with $X(v)=m\exp(d(v-a))$ on the left. Use $\|X\|_*=\sup_{v\le a} e^{(a-v)/2}|X(v)|$. By A4 and its geometric bound outside the box, $\|x\|_*<4\cdot10^{-7}$, and the initial trial has norm below $2\cdot10^{-7}$. Whenever $\|X\|_*\le10^{-6}$,

$$
\|I-x\|_*\le 0.7\cdot 2\cdot10^{-6}e^{1/2}\|X-x\|_*\le 3\cdot10^{-6}\|X-x\|_* .
$$

Indeed the integrands agree for $s+1>a$, and on the rest the two factors of $X^2-x^2$ supply the weight $e^{s+1-a}$. Integrating up to $\min(v,a-1)$ and multiplying by $e^{(a-v)/2}$ gives the factor at most $e^{1/2}$. This implies $|m-J|<4.2\cdot10^{-12}$, $|(m-J)/J|<0.00005$ and $\|I\|_*<5\cdot10^{-7}$. Since $0\le I\le J$, the correction has norm at most $2|m-J|\|I\|_*/J$. Consequently $\|\mathcal T X-x\|_*<10^{-3}\|X-x\|_*$ whenever the difference is nonzero. The iterates remain in the ball and converge to $x$.

We check a derivative condition preserved by this iteration. Suppose $X>0$ and on both pieces $Q=X'/X\ge6$, $|Q'|\le Q^2/4$, with continuous $Q$ at the join. The initial trial and its extension have these properties by A4. Set $g=I'=f X_+^2$ and $R=g/I$. On either side of the possible join in $X_+$,

$$
\frac{(g/Q_+)'}g=2+\frac{f'/f}{Q_+}-\frac{Q_+'}{Q_+^2}
\in [1.73,2.27].
$$

Integrating from $-\infty$ gives $1.73Q_+\le R\le2.27Q_+$, because $g/Q_+$ is continuous and tends to zero at the left end. For $Z=p(I)$ we have $Q_Z=Z'/Z=R\,p'(I)I/p(I)$. The small bound on $|(m-J)/J|$ gives

$$
|Q_Z/R-1|<0.001,\qquad
|p''(I)g/p'(I)|<0.001R .
$$

In particular $1.7Q_+<Q_Z<2.3Q_+$ and $Q_Z>6$. Moreover

$$
\frac{Q_Z'}{Q_Z}=\frac{f'}{f}+2Q_+ +\frac{p''(I)g}{p'(I)}-Q_Z.
$$

The absolute value on the right is at most $0.1+0.3Q_++0.001(2.27Q_+)<Q_Z/4$. This proves preservation, including the first derivative match at $a$. The convergence of $X$ implies local convergence of the first derivatives of the next iterates by the integral formula, then of their second derivatives on the left by differentiation. Passing to the limit proves (B1). In particular this step does not assume a boundary value for $D$ at $-\infty$.

## B3. Increasing cut budget and its derivative

We need estimates for $e=u_-/x=y_- -\rho_-y$ and $E=e'/e$. For $v\le a$, both $e$ and $e_+$ lie in $(0.62,0.66)$, and $|E_+|<0.06$ follows from $e_+=y-\rho y_+$ and the first derivative bounds in Section B1. Differentiating $e$ using (1) gives a useful cancellation,

$$
e'=x_-(G+B),\qquad
G=(u/x)^2=e_+^2/\rho^2,\qquad
B=e^2-e_-\left(y_{-2}-\frac{x_{-2}}x y\right).
$$

Indeed $(y/x)'=-(u^2+u_-^2)/x^2$. Here $G>24000$, $|B|<2$, $|B'|<1$. The latter bounds follow directly from $x_{-2}/x=\rho_{-2}\rho_-$, $|\rho'|<0.042$, $|y'|<0.002$ and their left shifts. Thus $e'>0$ and $0<E<0.05$, using $x_-\le2x^2$ and $x_+<0.002$.

By (B1) we have $D>10$ and $G'/G=2(E_++D_+-D)$. Therefore

$$
\left|\frac{e''}{e'}-(D_-+2D_+-2D)\right|
\le 0.12+\frac{1+2(0.12+2D)}{24000-2}<0.02D.
$$

It follows that $e''/e'>(1.7+2/2.3-2-0.02)D>0.54D$ and $E'>0$. Also

$$
F=\frac{b''}{b'}=E_++D+2D_+<2.19D,\qquad b'/b>1.99D .
$$

For the latter inequality all derivatives in the sum for $b$ are positive and $b\le x^2(1+10^{-12})$ by the successive amplitude ratios. Hence $e''/e'+E+b'/b-F>0$, the first inequality of (A1).

## B4. Logarithmic convexity of the other budget

Now $H=u_+/x_+=e_{+2}x_{+2}/x_+$. For $v\le a$ set

$$
P=H'/H=E_{+2}+D_{+2}-D_+.
$$

Sections B2–B3 and A4 together give $D_+>6$, $D_+\ge1.7D_{+2}$, $|D_+'|\le D_+^2/4$, $|D_{+2}'|\le D_{+2}^2/2$, $0<E_{+2}<0.05$ and $E_{+2}'>0$. Thus $P<-0.40D_+$ and $P'>-0.43D_+^2$. On the other hand $F>3.6D_+$ by the formula above. Consequently $P'-PF>0$, the second inequality of (A1). This finishes the extension of both inequalities to the entire left half. Reflection gives all the shape properties in the main proof.
