# Appendix A. Existence of the translating solution

This appendix and [Appendix B](tails.md) supply the profile used in [the proof](proof.md). All error bounds below are deliberately rounded outwards.

## A1. The half-step problem

Use (1) as an ODE on two real sequences $x_j(t),y_j(t)$ over $\mathbb Z$, with $u_j=y_jx_{j+1}-x_jy_{j+1}$. Its signs describe motion to the left. At zero take $x$ even, $y$ odd, $y_0=0$. Parametrize by $x_i$ for $i\ge0$, $z_i=y_{-i}-Y$ for $i\ge1$, and $Y$. Let $\omega_j=2^{\max(0,|j|-4)}$. The input norm is the maximum of $\sup\omega_i|x_i|,\sup\omega_i|z_i|,16|Y|$. During evolution write $y_j=\sigma_jY+\eta_j$ with $\sigma_j=-\operatorname{sgn}(j)$ and $Y'=0$. Use the same weighted supremum norm on the full sequences $x,\eta$ and $16|Y|$. These are Banach spaces. The initial embedding is isometric.

The shooting map $\mathcal F$ has the following rows, using time $1/2$ except for the last row.

$$
r_i^x=x_i-x_{-1-i}\ (i\ge0),\qquad
r_i^y=y_i+y_{-1-i}\ (i\ge1),\qquad
r^0=\sum_j x_j(0)^2-1 .
$$

Use the maximum of the two weighted suprema and $|r^0|$. The constant tails cancel in the $y$ rows. The omitted $i=0$ equation for $y$ follows at a zero with $x_0(1/2)>0$. Indeed $\sum x_j y_j$ is initially zero and conserved by the common skew generator, and all other pairs cancel. Likewise $\sum x_j^2$ is conserved. The weighted decay makes these sums and the cancellations absolutely convergent.

Reflection in space about site zero, sign change of $y$, and reversal of time preserve (1). So does reflection about the midpoint of sites $-1,0$ with the same sign change and reversal about $t=1/2$. Thus the two symmetries at a zero extend the solution to all times, with $x_j(t+1)=x_{j+1}(t)$ and likewise for $y$. Equivalently $x_j(t)=x(j+t)$ and $y_j(t)=y(j+t)$. The reflected solutions glue smoothly by uniqueness of the ODE. The first symmetry gives the required parity. At the end of the calculation the lower bound on $x_0$ is checked directly on the half-step, independently of the midpoint reflection.

## A2. The finite calculation

Set $K=8$. The decimal list in [seed.txt](seed.txt) specifies, in order,

$$
x_0,\ldots,x_7,\quad y_{-1},\ldots,y_{-8},\quad Y .
$$

Complete the seed by $x_i=0$ for $i\ge K$ and $z_i=0$ for $i>K$. In the finite reference ODE keep $x_{\pm K}=0$ fixed and integrate $x$ inside and $y$ through both boundaries. Terms beyond the box vanish. The finite map has rows $r_i^x$ for $0\le i<K$, $r_i^y$ for $1\le i\le K$ (last one $y_K+Y$), and $r^0$. It uses the displayed raw coordinates.

[verify.py](verify.py) uses Python-FLINT real balls. The routine **step** generates polynomials on a normalized step $s\in[0,1]$ by repeated integration of the truncated vector field. No convergence estimate for this generation procedure is used. For a step of duration $\tau$, **bounds** recomputes the full polynomial $P'-\tau F_{\rm fin}(P)$ without truncation and sums absolute values of coefficients in each component. It also checks the jumps between pieces, including the difference from the given initial data. Taking a midpoint to start the next step is therefore allowed. All inequalities are checked with balls. Only the printed diagnostics convert some bounds to ordinary floating point.

The checks at the seed with five steps of degree 94 give the following estimates.

* Each jump, normalized defect and final finite shooting residual of the polynomials is below $10^{-95}$ in unweighted maximum norm.
* Throughout the pieces $\omega_j|x_j|,|y_j|<0.95$, and $|x_{\pm7}|<10^{-65}$. Also $0.63<Y<0.64$.
* The finite shooting derivative at the seed has inverse of unweighted maximum row-sum norm below 12, as justified next.

In unweighted maximum norm on $|x|,|y|\le1$, each component has at most four cubic monomials, so the first and second vector-field derivatives have norms at most 12 and 24. On a half-step, the first flow derivative is bounded by $e^6$ and the second by $2e^6(e^6-1)$ by integrating the variational equations. The finite shooting Hessian has norm below $10^6$ after allowing the two terminal entries per row and the initial quadratic normalization. The raw initial embedding has norm one.

For **check_jacobian**, a second calculation uses four steps of degree 38 at the seed and each positive coordinate increment $\epsilon=10^{-15}$. All these paths have peak below $0.95$ and jumps and defects below $10^{-37}$. The unweighted path error is at most $8e^6 10^{-37}$ by Gronwall, including the initial jump. The unit bound used here holds by a first-exit argument, also along the parameter segments by the flow derivative bound. In particular, the shooting output error per run is below $10^{-32}$. The forward-difference error per derivative entry is at most

$$
10^6\epsilon/2+2\cdot10^{-32}/\epsilon <10^{-8}.
$$

The code inflates every entry by $10^{-8}$ before ball matrix inversion and the row-sum test. This proves the third check. The five-step paths similarly differ from the exact finite reference by less than $10^{-90}$.

## A3. Passing to the full lattice

Here are bounds in the weighted spaces, on the region $\omega_j|x_j|\le1$ and $|y_j|\le1$. The full field is polynomial and locally Lipschitz there. Its first and second derivative norms are bounded by 30 and 200. To see the first bound, for each differentiated factor use $\omega_j/\omega_{j+i}\le2$ for $|i|\le1$. A $y$ variation also has a constant part of size at most $1/16$, whose weight is absorbed by a remaining $x$ factor with weighted cost at most 2 at the output site. Thus each of at most 12 terms costs at most $2+2/16$. For a second derivative each of at most 24 terms has an $x$ factor or $x$ variation to carry the weight, costing at most $2(17/16)^2$. The field itself maps to the space by the same argument.

Extend the exact finite reference by zero $x$ and constant $y=\sigma Y$ beyond the box. Its only full-field defects are in $x_{\pm8}'$ and have weighted magnitude below $10^{-125}$, since each is bounded by $16|y_{\pm8}|x_{\pm7}^2$. The full trajectory at the seed differs from this reference by less than $10^{-118}$, using $e^{15}<4\cdot10^6$. The shooting norm of the seed residual is below $10^{-87}$. On the input ball of radius $10^{-52}$ the same first-exit estimate keeps the trajectories inside the stated region. There the flow derivatives are bounded by $e^{15}$ and $(200/30)e^{15}(e^{15}-1)$, respectively. Hence $\|D^2\mathcal F\|<10^{15}$, since terminal row norms are at most 2 and the normalization Hessian norm is at most $2\sum_j\omega_j^{-2}<24$.

For clarity, we construct a boundedly invertible approximation $A$ to $D\mathcal F$ at the seed. Linearize along the extended finite reference and replace the equations for the **variations** of $x_j$ by zero time derivative for $|j|\ge K$. Keep the other linearized equations and the exact normalization derivative. This deletes rows of size below $10^{-60}$ since every derivative of an $x$ equation retains an $x$ factor and those rows see at most $2\cdot10^{-65}$ in amplitude. The change of base trajectory contributes at most $200\cdot10^{-118}$. Variation of constants, with both propagators bounded by $e^{15}$, gives

$$
\|D\mathcal F(\text{seed})-A\|<10^{-44}.
$$

Use core inputs $x_0,\ldots,x_7,z_1,\ldots,z_8,Y$ and the corresponding finite rows, with all other inputs and rows in the tail. The matrix is block upper triangular.

* With zero tail inputs the core block is precisely the finite derivative in the new coordinates. Its inverse norm is below $32\cdot12=384$ because $\delta z_i=\delta y_{-i}-\delta Y$ and the largest core weight is 16.
* For the tail, write $a_i=\delta x_i(0)$ and $d_i=\delta z_i(0)$. The $x$ rows are $a_i-a_{i+1}$ for $i\ge8$. For $|j|\ge9$ all three local reference amplitudes vanish. The linearized $y$ equation has right side $y_j y_{j+1}\delta x_{j+1}-(y_{j+1}^2+y_{j-1}^2)\delta x_j+y_j y_{j-1}\delta x_{j-1}$, with the reference values of $y$ at the current time. This includes the edge next to site $8$ or $-8$, where the inner coefficient may vary in time. Thus the tail $y$ rows are $-d_i+d_{i+1}$ for $i\ge9$ plus a linear function of the tail $a$ of norm at most 6. Indeed each such expression costs at most $2+2+1/2$ in its row weight, with two sites and a half-step. In the weighted tail each difference operator has inverse norm at most 2 by summing to infinity. Solving first for $a$ and then $d$ gives tail inverse norm at most 26.
* The core dependence on tail inputs has norm below $10^7$ by $2e^{15}$ and the zero tail contribution to the normalization derivative at the seed.

Back substitution gives $\|A^{-1}\|<10^{12}$. The map $q\mapsto q-A^{-1}\mathcal F(q)$ has derivative norm at most $10^{12}(10^{-44}+10^{15}10^{-52})<1/2$ on the ball. It moves the center by less than $10^{-75}$. It therefore maps the closed ball into itself and is a contraction. Its fixed point solves the full problem.

## A4. What the shape checks enclose

The resulting half-step differs from the five polynomial pieces by less than $10^{-43}$ per physical component, by the preceding bounds. For $|j|>8$ the $x$ error is at most $10^{-43}/\omega_j$, so the omitted sum of squares is less than $10^{-78}$. The seed control norm, computed at zero, changes by less than $10^{-47}$. For instance the initial change in each determinant is bounded by $10\cdot10^{-52}/\omega_j$ by the product rule, the bound on weighted $x$, and the bound on the constant variation of $Y$. Thus **main** certifies the displayed interval for $L$.

For each piece, **check_shape** uses 512 closed subintervals covering $[0,1]$, adds the path error, and uses reflection for negative time. **test_cell** computes the first two derivatives directly from (1) and the quotient rule. Write

$$
e=u_-/x,\quad H=u_+/x_+,\quad D=x'/x,\quad E=e'/e,\quad F=b''/b'.
$$

For $-3.5\le v\le-0.5$ the checks give $x,u,e,e',H>0$, $H'<0$ and

$$
 e''+e'(e'/e+b'/b-F)>0,\qquad
 H''-H'(H'/H+F)>0 . \tag{A1}
$$

They also give $x>0$ on $[-0.5,0.5]$. In particular the omitted symmetry equation of Section A1 holds. Since $k(b)=e^2$ and $h(b)=H^2$, (A1) means precisely $(s k'(s))'>0$ and $(\log h(s))''>0$ at $s=b(v)$. The following auxiliary bounds are used in the tail proof.

| Range of $v$ | Bounds |
|---|---|
| $[-3.5,-1.5]$ | $D>2$, $\lvert D'\rvert<D^2/2$, $0<E<0.05$, $E'>0$, $x<0.14$, $0.63<y<0.87$ |
| $[-3.5,-2.5]$ | $D>6$, $\lvert D'\rvert<D^2/4$, $D>1.7D_+$, $x<0.002$, $y<0.66$ |
| $v=-3.5$ | $10^{-7}<x<2\cdot10^{-7}$, $13<D<14$ |
| $v\le-3.5$ | $\lvert x\rvert<2\cdot10^{-7}$, $0.63<y<0.64$ |
| $v\le-4.5$ | $\lvert x\rvert<10^{-14}$ |
| $v\le-5.5$ | $\lvert x\rvert<10^{-29}$ |

The last three rows use the weighted error outside the box as well as the finite tests. In particular $\int_{-\infty}^{-3.5}|x|<3\cdot10^{-7}$ by summing the unit cells and the geometric error outside the box.
