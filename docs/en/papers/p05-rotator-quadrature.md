# **Projective Calculus over $\mathbb{Q}(i,\sqrt{2})$: Discrete Euler Exponential on $\mathbb{Z}_{4Q}$, Constant Wronskian, and Closed-Form Quadrature in Lean 4**

!!! abstract "Аннотация / Abstract"

    In this first paper of the series, we construct an exact, pole-free projective difference, variational, and integral calculus in homogeneous coordinates over the number fields $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$, parameterized by a cyclic phase ring $\mathbb{Z}_{4Q}$. In classical analysis, the universal trigonometric substitution of Weierstrass exhibits a pole at the half-turn angle, whereas in piecewise-linear $L^1$ trigonometry the derivatives break down at the four vertices of the diamond and direct multiplication of residues modulo composite $4Q$ possesses zero divisors. We prove that representing the discrete Euler exponential on the closed $L^1$-diamond and lifting it via the homogeneous Weierstrass map into projective coordinates over $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$ resolves both obstacles simultaneously: the Weierstrass denominator is strictly positive across all phases and bounded away from zero, while the one-step difference Wronskian is identically equal to the quarter-period $Q$ at every point of the ring, including the four diamond corners. On this foundation, we construct an inductive tower of higher difference derivatives $D^n f$ of all orders $n \in \mathbb{N}$ with strictly positive denominators (the discrete algebraic counterpart of pole-free infinite differentiability), an exact remainder-free Taylor–Newton expansion, and a variational Euler–Lagrange derivative on composite trajectory monoids. As direct consequences, we obtain closed-form integer evaluations of the discrete ring sums (integrals) of Fresnel, Jacobi, Dirichlet, Parseval, and Bessel type on $\mathbb{Z}_{512}$, together with an exact 13-point three-dimensional Simpson cubature rule on the cuboctahedron $O_2(3)$ of radius $\sqrt{2} \in \mathbb{Q}(\sqrt{2})$. All definitions and theorems are formally verified in the **Lean 4** theorem prover without non-constructive axioms (`0 sorryAx`, `0 Classical.choice`).

## Introduction and Historical Overview {#sec:intro}

The construction of a closed differential and integral calculus free of irrational square roots, transcendental series truncations, and coordinate singularities draws upon four classical mathematical traditions that developed independently:

1.  **Projective parameterization of the rational circle and elimination of the Weierstrass pole (Diophantus, Brahmagupta, Plücker, Weierstrass).** In standard analysis courses, the universal trigonometric substitution of Weierstrass is written in a single affine coordinate $t$ via the ratio

    <a id="eq:classical-weierstrass-affine"></a>

    $$
    t \;=\; \tan\frac{\theta}{2} \;=\; \frac{S}{C}, \tag{1}
    $$

    mapping the angle to the rational pair

    <a id="eq:classical-weierstrass-circle"></a>

    $$
    \cos\theta \;=\; \frac{1 - t^2}{1 + t^2},
     \qquad
     \sin\theta \;=\; \frac{2t}{1 + t^2}. \tag{2}
    $$

    Because $t$ diverges to infinity at $C = 0$ ($\theta = \pi$), the affine parameterization [(2)](#eq:classical-weierstrass-circle) has a pole and requires gluing two coordinate charts. In projective algebraic geometry, this pole disappears upon passing to homogeneous coordinates $(C: S) \in \mathbb{P}^1(\mathbb{Q})$ and the projective morphism

    <a id="eq:projective-weierstrass-map"></a>

    $$
    (C: S) \;\longmapsto\; \bigl(C^2 - S^2 \;:\; 2CS \;:\; C^2 + S^2\bigr), \tag{3}
    $$

    which is regular everywhere because the quadratic form $C^2 + S^2$ is anisotropic over $\mathbb{Q}$. However, projective equivalence classes

    $$
    (C: S) \;\sim\; (\lambda C: \lambda S)
    $$

    lacked a canonical finite cyclic gauge section with uniform phase stepping.

2.  **Calculus of finite differences and factorial Taylor–Newton series (Gregory 1670, Newton 1687, Taylor 1715, Boole 1860 \[[Boole1860](#bib:Boole1860)\]).** The forward difference operator

    <a id="eq:intro-forward-diff"></a>

    $$
    (Df)(x) \;=\; f(x+1) - f(x) \tag{4}
    $$

    and its iterates $D^n f$ yield exact polynomial expansions in falling factorials without truncation error, but in classical analysis they were applied only to polynomials on the open integer line $\mathbb{Z}$ rather than to rational projective functions on a closed cyclic phase ring $\mathbb{Z}_{4Q}$.

3.  **Piecewise-linear $L^1$ trigonometry on the Minkowski diamond (Minkowski, Krause 1986 \[[Krause1986](#bib:Krause1986)\], Thompson 2011–2012 \[[Thompson2011](#bib:Thompson2011), [Thompson2012](#bib:Thompson2012)\]).** Parameterizing the $L^1$-diamond

    <a id="eq:intro-l1-diamond"></a>

    $$
    |C| + |S| \;=\; Q \tag{5}
    $$

    by arc length defines a natural cyclic phase register $\varphi \in \mathbb{Z}_{4Q}$. Yet in \[[Thompson2011](#bib:Thompson2011), [Thompson2012](#bib:Thompson2012)\] three fundamental obstacles remained unresolved:

    1.  piecewise derivatives broke down at the four diamond corners and lost coupling to the Euclidean circle;

    2.  quadrant transitions required branched powers of the imaginary unit;

    3.  integral calculus, the lift to the Euclidean circle, and classical non-elementary integrals (Fresnel, Jacobi, Bessel, Dirichlet) remained open.

4.  **Invariant three-dimensional cubature rules on the cuboctahedron $O_2(3)$ (Stroud 1971 \[[Stroud1971](#bib:Stroud1971)\], S. L. Sobolev 1974 \[[Sobolev1974](#bib:Sobolev1974)\]).** Spherical and polyhedral cubature theory \[[Sobolev1974](#bib:Sobolev1974), [Stroud1971](#bib:Stroud1971)\] established isotropic three-dimensional integration over the 12 vertices of the cuboctahedron plus the origin, but treated the nodes and weights in floating-point real arithmetic without linking $O_2(3)$ to the quadratic field $\mathbb{Q}(\sqrt{2})$ and the discrete Euler exponential on $\mathbb{Z}_{4Q}$.

In this paper, we unite these four traditions by selecting the closed $L^1$-diamond [(5)](#eq:intro-l1-diamond) on $\mathbb{Z}_{4Q}$ as the canonical global gauge section of the projective line $\mathbb{P}^1(\mathbb{Q})$. For the three-dimensional cubature in Section [Ch. 4](#sec:continuum-emergence), we consider the integer cuboctahedral shell in dimension $d = 3$:

<a id="eq:cuboct-shell-def"></a>

$$
O_2(d) \;=\; \bigl\{\,e = (e_x, e_y, e_z) \in \{-1, 0, +1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = d - 1\,\bigr\}, \tag{6}
$$

whose combinatorial invariants (number of triangular faces $N_{\mathrm{tri}}(d)$, square faces $N_{\mathrm{sq}}(d)$, vertices $|V_{O_2}(d)|$, face degrees, and squared vertex Euclidean norm $|e|_2^2$) at $d = 3$ take the values:

<a id="eq:cuboct-triangles"></a><a id="eq:cuboct-squares"></a><a id="eq:cuboct-vertices"></a><a id="eq:cuboct-din"></a><a id="eq:cuboct-dout"></a><a id="eq:cuboct-norm2"></a>

$$
\begin{aligned}
 N_{\mathrm{tri}}(d) &= 2^d = 8, \\
 N_{\mathrm{sq}}(d) &= 2d = 6, \\
 |V_{O_2}(d)| &= 2d(d-1) = 12, \\
 d_{\mathrm{in}}(\square) &= 4, \\
 d_{\mathrm{out}}(E)(d) &= 2^d - d = 5, \\
 |e|_2^2 &= e_x^2 + e_y^2 + e_z^2 = d - 1 = 2. \end{aligned} \tag{7}
$$

Because the Euclidean radius of every vertex $e \in O_2(3)$ is $|e|_2 = \sqrt{2}$, the normalized unit direction vectors $e / |e|_2 = \frac{1}{\sqrt{2}}(e_x, e_y, e_z)$ and the lemniscate modulus $k = 1/|e|_2 = \frac{\sqrt{2}}{2}$ belong to the quadratic field $\mathbb{Q}(\sqrt{2})$, whereas planar Weierstrass rotations act in the Gaussian field $\mathbb{Q}(i)$. The associated phase ring $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$ at $d = 3$ is specified by the parameters:

<a id="eq:ring-quarter"></a><a id="eq:ring-half"></a><a id="eq:ring-full"></a><a id="eq:ring-bisector"></a>

$$
\begin{aligned}
 Q_\square(d) &= 2^{N_{\mathrm{tri}}(d) - 1} = 128, \\
 \Phi_{\mathrm{half}}(d) &= 2\,Q_\square(d) = 256, \\
 N_{\mathrm{ring}}(d) &= 4\,Q_\square(d) = 512, \\
 K_P(d) &= \frac{N_{\mathrm{ring}}(d)}{N_{\mathrm{tri}}(d)} = 64. \end{aligned} \tag{8}
$$

All definitions and theorems in this work are formalized in the self-contained **Lean 4** \[[Moura2021](#bib:Moura2021)\] module.

## Discrete Euler Exponential, Constant Wronskian, and Homogeneous Arithmetic in the Fields $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$ {#sec:wronskian-euler}

For any quarter-period $Q = Q_\square(d) \ge 1$, half-period $\Phi_{\mathrm{half}}(d) = 2Q$, and full period $N_{\mathrm{ring}}(d) = 4Q$, define the symmetric folding of an integer argument $x \in \mathbb{Z}$ into the interval $(-\Phi_{\mathrm{half}}(d),\, \Phi_{\mathrm{half}}(d)]$:

<a id="eq:wrap-ring"></a>

$$
\mathrm{wrap}_d(x) \;:=\; \Phi_{\mathrm{half}}(d) - \bigl((\Phi_{\mathrm{half}}(d) - x) \bmod N_{\mathrm{ring}}(d)\bigr). \tag{9}
$$

In terms of this folding, the branchless piecewise-linear cosine and sine projections on $\mathbb{Z}_{4Q}$ are defined by:

<a id="eq:proj-c"></a><a id="eq:proj-s"></a>

$$
\begin{aligned}
 \mathcal{C}_d(\varphi) &:= Q_\square(d) - |\mathrm{wrap}_d(\varphi)|, \\
 \mathcal{S}_d(\varphi) &:= \mathcal{C}_d\bigl(\varphi - Q_\square(d)\bigr). \end{aligned} \tag{10}
$$

<a id="def:euler-exp-wronskian"></a>
!!! info "Definition 1 (Discrete Euler exponential and one-step difference Wronskian)"

    The *discrete Euler exponential* on the cyclic phase ring $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$ is the ordered pair of projections

    <a id="eq:euler-exp-pair"></a>

    $$
    \mathcal{E}_d(\varphi) \;:=\; \bigl(\mathcal{C}_d(\varphi),\, \mathcal{S}_d(\varphi)\bigr) \;\in\; \mathbb{Z}^2. \tag{11}
    $$

    The *one-step difference Wronskian* of the pair $(\mathcal{C}_d, \mathcal{S}_d)$ is the quantity

    <a id="eq:rotator-wronskian"></a>

    $$
    \mathcal{W}_d(\varphi) \;:=\; \mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi+1) - \mathcal{S}_d(\varphi)\,\mathcal{C}_d(\varphi+1)
     \;=\; \mathcal{C}_d(\varphi)\,\Delta\mathcal{S}_d(\varphi) - \mathcal{S}_d(\varphi)\,\Delta\mathcal{C}_d(\varphi), \tag{12}
    $$

    where $\Delta f(\varphi) = f(\varphi+1) - f(\varphi)$ denotes the forward first difference operator.

To each phase $\varphi \in \mathbb{Z}_{N_{\mathrm{ring}}(d)}$ we associate the homogeneous projective Brahmagupta and Weierstrass triple on the Euclidean circle $X^2 + Y^2 = R^2$:

<a id="eq:weierstrass-x"></a><a id="eq:weierstrass-y"></a><a id="eq:weierstrass-r"></a>

$$
\begin{aligned}
 X_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 - \mathcal{S}_d(\varphi)^2, \\
 Y_d(\varphi) &:= 2\,\mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi), \\
 R_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 + \mathcal{S}_d(\varphi)^2. \end{aligned} \tag{13}
$$

<a id="thm:main-1"></a>
!!! note "Theorem 1 (Discrete Euler’s Identity, Multi-Turn Periodicity, and Constant Difference Wronskian)"

    For any quarter-period $Q \in \mathbb{Z}$, intra-quadrant phase $m \in \mathbb{Z}$, turn count $k_{\mathrm{turns}} \in \mathbb{Z}$, and integration horizon $L \in \mathbb{N}$, the discrete Euler exponential $\mathcal{E}_Q = (\mathcal{C}_Q, \mathcal{S}_Q)$ on $\mathbb{Z}_{4Q}$ satisfies the following laws:

    1.  **Multi-turn periodicity and constant $L^1$ norm:**

        <a id="eq:rotator-period"></a><a id="eq:rotator-l1"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + 4Q\,k_{\mathrm{turns}}) &= \mathcal{E}_Q(\varphi), \\
         |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| &\equiv Q. \end{aligned} \tag{14}
        $$

    2.  **Quarter-turn rotation and discrete Euler’s identity $e^{i\pi} + 1 = 0$:**

        <a id="eq:rotator-quarter-turn"></a><a id="eq:rotator-euler-identity"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + Q) &= \bigl(-\mathcal{S}_Q(\varphi),\, +\mathcal{C}_Q(\varphi)\bigr), \\
         \mathcal{E}_Q(\varphi + 2Q) + \mathcal{E}_Q(\varphi) &= (0,\, 0). \end{aligned} \tag{15}
        $$

    3.  **Identical constancy of the one-step difference Wronskian:** across all four quadrants and all four corner vertices of the $L^1$-diamond, the difference Wronskian is identically equal to the constant $Q$:

        <a id="eq:constant-wronskian-all-512"></a>

        $$
        \mathcal{W}_Q(\varphi) \;=\; (Q - m)(m + 1) - m(Q - m - 1) \;\equiv\; Q
         \qquad (\forall Q, m \in \mathbb{Z}). \tag{16}
        $$

    4.  **Extraction of pointwise-constant invariants from discrete integrals:** for any pointwise-constant invariant $g(\varphi) \equiv c_{\mathrm{inv}}$ and any constant factor $c_{\mathrm{sq}} \in \mathbb{Z}$ over any horizon $L \in \mathbb{N}$:

        <a id="eq:constant-extraction"></a><a id="eq:linear-factor-extraction"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{L-1} g(\varphi) &= c_{\mathrm{inv}}\sum_{\varphi=0}^{L-1} 1 \;=\; L\cdot c_{\mathrm{inv}}, \\
         \sum_{\varphi=0}^{L-1} c_{\mathrm{sq}}\,f(\varphi) &= c_{\mathrm{sq}}\sum_{\varphi=0}^{L-1} f(\varphi). \end{aligned} \tag{17}
        $$

???+ success "Proof"

    We prove claims (i)–(iv) in sequence.

    Claim (i). By definition [(9)](#eq:wrap-ring), shifting the argument $x$ by an integer multiple of the full period $4Q\,k_{\mathrm{turns}}$ leaves the residue modulo $4Q$ unchanged:

    $$
    \bigl(2Q - (\varphi + 4Q\,k_{\mathrm{turns}})\bigr) \bmod 4Q \;=\; (2Q - \varphi) \bmod 4Q,
    $$

    so $\mathrm{wrap}_Q(\varphi + 4Q\,k_{\mathrm{turns}}) = \mathrm{wrap}_Q(\varphi)$, proving [(14)](#eq:rotator-period). Within each of the four quadrants with local phase $m \in [0, Q]$, the projections take the signed values $\pm(Q - m)$ and $\pm m$, whose absolute values sum to

    $$
    |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| \;=\; (Q - m) + m \;\equiv\; Q,
    $$

    establishing [(14)](#eq:rotator-l1).

    Claim (ii). From the definition of the sine projection [(10)](#eq:proj-s), we have immediately

    $$
    \mathcal{S}_Q(\varphi + Q) \;=\; \mathcal{C}_Q(\varphi + Q - Q) \;=\; \mathcal{C}_Q(\varphi).
    $$

    Shifting the phase by the half-period $+2Q$ reflects the absolute value of the symmetric folding across the quadrant midpoint:

    $$
    |\mathrm{wrap}_Q(\varphi + 2Q)| \;=\; 2Q - |\mathrm{wrap}_Q(\varphi)|.
    $$

    Substituting this relation into [(10)](#eq:proj-c) yields anti-periodicity of both cosine and sine:

    $$
    \begin{aligned}
     \mathcal{C}_Q(\varphi + 2Q) &= Q - \bigl(2Q - |\mathrm{wrap}_Q(\varphi)|\bigr) \;=\; -\bigl(Q - |\mathrm{wrap}_Q(\varphi)|\bigr) \;=\; -\mathcal{C}_Q(\varphi), \\
     \mathcal{S}_Q(\varphi + 2Q) &= \mathcal{C}_Q(\varphi + Q) \;=\; -\mathcal{C}_Q(\varphi - Q) \;=\; -\mathcal{S}_Q(\varphi),
    \end{aligned}
    $$

    from which both [(15)](#eq:rotator-quarter-turn) and [(15)](#eq:rotator-euler-identity) follow.

    Claim (iii). In Quadrant I ($0 \le m < Q$), adjacent states are given by

    $$
    \begin{aligned}
     \mathcal{E}_Q(m) &= (Q - m,\, m), \\
     \mathcal{E}_Q(m + 1) &= (Q - m - 1,\, m + 1).
    \end{aligned}
    $$

    Substituting these into the Wronskian [(12)](#eq:rotator-wronskian) and expanding over $\mathbb{Z}$ yields:

    $$
    \begin{aligned}
     \mathcal{W}_Q(m) &= (Q - m)(m + 1) - m(Q - m - 1) \\
     &= (Qm + Q - m^2 - m) - (Qm - m^2 - m) \\
     &\equiv Q.
    \end{aligned}
    $$

    At the diamond corner vertex $m = Q$, where the difference $\Delta\mathcal{C}_Q$ reverses sign from -1 to +1, we have

    $$
    \begin{aligned}
     \mathcal{E}_Q(Q) &= (0,\, Q), \\
     \mathcal{E}_Q(Q + 1) &= (-1,\, Q - 1).
    \end{aligned}
    $$

    Because the slope jump $\Delta\mathcal{C}_Q$ is multiplied by the coordinate $\mathcal{C}_Q(Q) = 0$ that vanishes at this vertex, the Wronskian at the vertex retains the exact same value:

    $$
    \mathcal{W}_Q(Q) \;=\; 0\cdot(Q - 1) - Q\cdot(-1) \;=\; Q.
    $$

    By quarter-turn symmetry [(15)](#eq:rotator-quarter-turn), the same identity holds at all four corners $(Q,0)$, $(0,Q)$, $(-Q,0)$, and $(0,-Q)$.

    Claim (iv). When $g(\varphi) = c_{\mathrm{inv}}$ for all $\varphi \in \mathbb{Z}$, induction on the horizon $L \in \mathbb{N}$ via

    $$
    \sum_{\varphi=0}^{L} c_{\mathrm{inv}} \;=\; \sum_{\varphi=0}^{L-1} c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; L\cdot c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; (L + 1)\,c_{\mathrm{inv}}
    $$

    proves [(17)](#eq:constant-extraction), while distributivity of multiplication in $\mathbb{Z}$ gives [(17)](#eq:linear-factor-extraction). ◻

<a id="thm:main-1b"></a>
!!! note "Theorem 2 (Weierstrass Euclidean Circle Identity and Brahmagupta Step Laws)"

    For all integer projections $\mathcal{C}_0, \mathcal{S}_0, \mathcal{C}_1, \mathcal{S}_1 \in \mathbb{Z}$, the Weierstrass coordinates [(13)](#eq:weierstrass-x)–[(13)](#eq:weierstrass-r) satisfy the Euclidean circle identity

    <a id="eq:weierstrass-circle-id"></a>

    $$
    X_0^2 + Y_0^2 \;=\; (\mathcal{C}_0^2 - \mathcal{S}_0^2)^2 + (2\mathcal{C}_0\mathcal{S}_0)^2 \;=\; (\mathcal{C}_0^2 + \mathcal{S}_0^2)^2 \;=\; R_0^2, \tag{18}
    $$

    and for the inner product $\mathcal{I} = \mathcal{C}_0\mathcal{C}_1 + \mathcal{S}_0\mathcal{S}_1$ and Wronskian $\mathcal{W} = \mathcal{C}_0\mathcal{S}_1 - \mathcal{S}_0\mathcal{C}_1$ of two states, the three Brahmagupta and Weierstrass step relations hold:

    <a id="eq:brahmagupta-step-1"></a><a id="eq:brahmagupta-step-2"></a><a id="eq:brahmagupta-step-3"></a>

    $$
    \begin{aligned}
     R_0 R_1 - \mathcal{I}^2 &= \mathcal{W}^2, \\
     X_0 Y_1 - Y_0 X_1 &= 2\,\mathcal{W}\,\mathcal{I}, \\
     X_0 X_1 + Y_0 Y_1 &= \mathcal{I}^2 - \mathcal{W}^2. \end{aligned} \tag{19}
    $$

???+ success "Proof"

    Expanding the squares on the left-hand side of [(18)](#eq:weierstrass-circle-id) gives:

    $$
    \begin{aligned}
     X_0^2 + Y_0^2 &= (\mathcal{C}_0^4 - 2\mathcal{C}_0^2\mathcal{S}_0^2 + \mathcal{S}_0^4) + 4\mathcal{C}_0^2\mathcal{S}_0^2 \\
     &= \mathcal{C}_0^4 + 2\mathcal{C}_0^2\mathcal{S}_0^2 + \mathcal{S}_0^4 \\
     &= (\mathcal{C}_0^2 + \mathcal{S}_0^2)^2 \;=\; R_0^2.
    \end{aligned}
    $$

    Identity [(19)](#eq:brahmagupta-step-1) follows from the two-square identity of Brahmagupta–Fibonacci:

    $$
    \begin{aligned}
     R_0 R_1 &= (\mathcal{C}_0^2 + \mathcal{S}_0^2)(\mathcal{C}_1^2 + \mathcal{S}_1^2) \\
     &= (\mathcal{C}_0\mathcal{C}_1 + \mathcal{S}_0\mathcal{S}_1)^2 + (\mathcal{C}_0\mathcal{S}_1 - \mathcal{S}_0\mathcal{C}_1)^2 \\
     &= \mathcal{I}^2 + \mathcal{W}^2.
    \end{aligned}
    $$

    To derive [(19)](#eq:brahmagupta-step-2) and [(19)](#eq:brahmagupta-step-3), consider in the Gaussian ring $\mathbb{Z}[i]$ the elements $z_0 = \mathcal{C}_0 + i\mathcal{S}_0$ and $z_1 = \mathcal{C}_1 + i\mathcal{S}_1$. Then

    $$
    \begin{aligned}
     \bar{z}_0 z_1 &= (\mathcal{C}_0 - i\mathcal{S}_0)(\mathcal{C}_1 + i\mathcal{S}_1) \;=\; \mathcal{I} + i\mathcal{W}, \\
     z_0^2 &= X_0 + iY_0, \\
     z_1^2 &= X_1 + iY_1.
    \end{aligned}
    $$

    Squaring the relation $\bar{z}_0 z_1 = \mathcal{I} + i\mathcal{W}$ yields:

    $$
    (X_0 X_1 + Y_0 Y_1) + i(X_0 Y_1 - Y_0 X_1) \;=\; \bar{z}_0^2 z_1^2 \;=\; (\mathcal{I} + i\mathcal{W})^2 \;=\; (\mathcal{I}^2 - \mathcal{W}^2) + i(2\mathcal{W}\mathcal{I}).
    $$

    Equating real and imaginary parts establishes [(19)](#eq:brahmagupta-step-2) and [(19)](#eq:brahmagupta-step-3). ◻

<a id="thm:main-1c"></a>
!!! note "Theorem 3 (Fundamental Theorem of Discrete Calculus for Antiderivative Sums)"

    For any function $f\colon \mathbb{Z} \to \mathbb{Z}$ with cumulative antiderivative sum

    <a id="eq:antiderivative-sum-def"></a>

    $$
    \Phi_f(L) \;:=\; \sum_{\varphi=0}^{L-1} f(\varphi) \tag{20}
    $$

    and for all $d, L \in \mathbb{N}$ and turn count $k_{\mathrm{turns}} \in \mathbb{Z}$, the following identities hold:

    <a id="eq:newton-leibniz-general"></a><a id="eq:newton-leibniz-c"></a><a id="eq:newton-leibniz-s"></a><a id="eq:full-turn-zero"></a><a id="eq:half-wave-area"></a>

    $$
    \begin{aligned}
     \Delta\Phi_f(L) &= \sum_{\varphi=0}^{L} f(\varphi) - \sum_{\varphi=0}^{L-1} f(\varphi) \;=\; f(L), \\
     \Delta\Phi_{\mathcal{C}}(d, L) &= \mathcal{C}_d(L), \\
     \Delta\Phi_{\mathcal{S}}(d, L) &= \mathcal{S}_d(L), \\
     k_{\mathrm{turns}}\,\Phi_{\mathcal{C}}(3, 512) &= k_{\mathrm{turns}}\,\Phi_{\mathcal{S}}(3, 512) \;=\; 0, \\
     k_{\mathrm{turns}}\,\Phi_{\mathcal{S}}(3, 256) &= 16,384\,k_{\mathrm{turns}}. \end{aligned} \tag{21}
    $$

???+ success "Proof"

    From the recursive definition of the cumulative sum [(20)](#eq:antiderivative-sum-def), we have

    $$
    \Delta\Phi_f(L) \;=\; \Phi_f(L + 1) - \Phi_f(L) \;=\; \biggl(\sum_{\varphi=0}^{L-1} f(\varphi) + f(L)\biggr) - \sum_{\varphi=0}^{L-1} f(\varphi) \;=\; f(L),
    $$

    which proves [(21)](#eq:newton-leibniz-general)–[(21)](#eq:newton-leibniz-s). Over a full period $N_{\mathrm{ring}}(3) = 512 = 4Q$ ($Q = 128$), partitioning the summation range into 256 antipodal pairs $(\varphi,\, \varphi + 256)$ for $\varphi \in [0, 255]$ gives

    $$
    \sum_{\varphi=0}^{511} \mathcal{E}_3(\varphi) \;=\; \sum_{\varphi=0}^{255} \bigl(\mathcal{E}_3(\varphi) + \mathcal{E}_3(\varphi + 256)\bigr) \;=\; (0,\, 0)
    $$

    by Euler’s identity [(15)](#eq:rotator-euler-identity), establishing [(21)](#eq:full-turn-zero). Over the positive half-wave $\varphi \in [0, 255]$ ($2Q = 256$), grouping pairs $(m,\, Q + m)$ for $m \in [0, Q - 1]$ yields

    $$
    \mathcal{S}_Q(m) + \mathcal{S}_Q(Q + m) \;=\; m + (Q - m) \;=\; Q,
    $$

    whence the half-wave sum equals

    $$
    \Phi_{\mathcal{S}}(3, 256) \;=\; \sum_{m=0}^{Q-1} Q \;=\; Q^2 \;=\; 128^2 \;=\; 16,384,
    $$

    proving [(21)](#eq:half-wave-area). ◻

<a id="rem:quarter-square"></a>
!!! tip "Remark 1 (Quarter-square multiplication)"

    Alongside Theorem [Theorem 3](#thm:main-1c), `thm1` verifies the quarter-square identity

    <a id="eq:quarter-square-mul"></a>

    $$
    (x + y)^2 - (x - y)^2 \;=\; 4xy \qquad (\forall x, y \in \mathbb{Z}), \tag{22}
    $$

    which reduces bilinear products in the Weierstrass coordinates and Wronskian to differences of squares.

<a id="thm:main-34-field"></a>
!!! note "Theorem 4 (Homogeneous Projective Arithmetic of the Fields $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$)"

    Unlike the residue ring $\mathbb{Z}_{4Q}$ modulo composite $4Q$ (which possesses zero divisors), homogeneous triples $(X, Y, R) \in \mathbb{Z}^3$ ($R \ge 1$) and $(a, b, D) \in \mathbb{Z}^3$ ($D \ge 1$) define exact projective arithmetic in the number fields $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$, while every point $(C, S) = (\mathcal{C}_Q(\varphi), \mathcal{S}_Q(\varphi))$ on the $L^1$-diamond $|C| + |S| = Q \ge 1$ and its Weierstrass lift $(X_T, Y_T, R_T) = (C^2 - S^2, 2CS, C^2 + S^2)$ embed into the multiplicative group $\mathbb{Q}(i)^\times$ of non-zero invertible elements of the field $\mathbb{Q}(i)$ (`thm34`, `thm35`, `thm38`):

    1.  **Strict norm positivity on the $L^1$-diamond and closure in $\mathbb{Q}(i)^\times$:** for $|C| + |S| = Q \ge 1$, the following inequalities hold:

        <a id="eq:diamond-norm-positivity"></a><a id="eq:weierstrass-denom-pos"></a>

        $$
        \begin{aligned}
         2\bigl(C^2 + S^2\bigr) &= (C + S)^2 + (C - S)^2 \;\ge\; Q^2 \;\ge\; 1, \\
         R_T(\varphi) &= C^2 + S^2 \;\ge\; 1 \;>\; 0, \end{aligned} \tag{23}
        $$

        and by Brahmagupta–Fibonacci norm multiplicativity

        <a id="eq:brahmagupta-no-zero-divisors"></a>

        $$
        (C_1 C_2 - S_1 S_2)^2 + (C_1 S_2 + S_1 C_2)^2 \;=\; (C_1^2 + S_1^2)(C_2^2 + S_2^2) \;\ge\; 1, \tag{24}
        $$

        the Gaussian product of any two points on the $L^1$-diamond is non-zero and invertible in $\mathbb{Q}(i)$.

    2.  **Field axioms and multiplicative inverse in $\mathbb{Q}(i)$:** on homogeneous triples $(X, Y, R) \in \mathbb{Z}^3$ representing the element $(X + iY)/R \in \mathbb{Q}(i)$, the addition and multiplication operations

        <a id="eq:gauss-field-add"></a><a id="eq:gauss-field-mul"></a>

        $$
        \begin{aligned}
         (X_1, Y_1, R_1) \oplus (X_2, Y_2, R_2) &:= \bigl(X_1 R_2 + X_2 R_1,\; Y_1 R_2 + Y_2 R_1,\; R_1 R_2\bigr), \\
         (X_1, Y_1, R_1) \otimes (X_2, Y_2, R_2) &:= \bigl(X_1 X_2 - Y_1 Y_2,\; X_1 Y_2 + Y_1 X_2,\; R_1 R_2\bigr) \end{aligned} \tag{25}
        $$

        are commutative, associative, and distributive, the additive inverse $(-X, -Y, R)$ satisfies $(X, Y, R) \oplus (-X, -Y, R) = (0, 0, R^2)$, and the multiplicative inverse

        <a id="eq:gauss-field-inv-def"></a>

        $$
        \texttt{gaussFieldInv}(X, Y, R) \;:=\; \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \tag{26}
        $$

        for $R \ge 1$ and $X^2 + Y^2 \ge 1$ satisfies the projective identity relation:

        <a id="eq:gauss-field-inverse"></a>

        $$
        (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \;=\; \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr) \;\sim\; (1, 0, 1). \tag{27}
        $$

    3.  **Field axioms in $\mathbb{Q}(\sqrt{m})$ ($m = d - 1$) for arbitrary dimension $d$ and cyclotomic closure $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$ at $d = 3$ (`thm34`, `thm39`):** for any dimension parameter $m = d - 1 \in \mathbb{Z}$, on homogeneous triples $(a, b, D) \in \mathbb{Z}^3$ representing $(a + b\sqrt{m})/D \in \mathbb{Q}(\sqrt{m})$, the operations

        <a id="eq:sqrt2-field-add"></a><a id="eq:sqrt2-field-mul"></a>

        $$
        \begin{aligned}
         (a_1, b_1, D_1) \oplus_{\sqrt{m}} (a_2, b_2, D_2) &:= \bigl(a_1 D_2 + a_2 D_1,\; b_1 D_2 + b_2 D_1,\; D_1 D_2\bigr), \\
         (a_1, b_1, D_1) \otimes_{\sqrt{m}} (a_2, b_2, D_2) &:= \bigl(a_1 a_2 + m\,b_1 b_2,\; a_1 b_2 + b_1 a_2,\; D_1 D_2\bigr) \end{aligned} \tag{28}
        $$

        are commutative, associative, and distributive, the quadratic Pell norm is multiplicative:

        <a id="eq:pell-norm-mult"></a>

        $$
        (a_1 a_2 + m\,b_1 b_2)^2 - m\,(a_1 b_2 + b_1 a_2)^2 \;=\; (a_1^2 - m\,b_1^2)(a_2^2 - m\,b_2^2), \tag{29}
        $$

        and the multiplicative inverse $\texttt{quadFieldInv}_m(a, b, D):= (Da,\, -Db,\, a^2 - m\,b^2)$ for $a^2 - m\,b^2 \ne 0$ yields

        <a id="eq:sqrt2-field-inverse"></a>

        $$
        (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr) \;=\; \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1). \tag{30}
        $$

        At $d = 3$ ($m = 2$), the compositum of $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{2})$ forms the biquadratic cyclotomic field $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$ of homogeneous 5-tuples $(a, b, c, d_{\mathrm{im}}, D) \in \mathbb{Z}^5$ representing $\bigl((a + b\sqrt{2}) + i(c + d_{\mathrm{im}}\sqrt{2})\bigr)/D$, in which the primitive 8-th root of unity

        <a id="eq:zeta8-def"></a>

        $$
        \zeta_8 \;:=\; \frac{\sqrt{2} + i\sqrt{2}}{2} \;\longleftrightarrow\; (0,\; 1,\; 0,\; 1,\; 2) \tag{31}
        $$

        coincides with the normalized vector of the Fresnel stationary-phase bisector $\psi = K_P(3) = 64$, where $\mathcal{E}_3(64) = (64, 64)$, and satisfies the exact identities in $\mathbb{Q}(i, \sqrt{2})$:

        <a id="eq:zeta8-sq"></a><a id="eq:zeta8-pow4"></a><a id="eq:zeta8-pow8"></a><a id="eq:zeta8-norm"></a>

        $$
        \begin{aligned}
         \zeta_8^2 &= (0,\; 0,\; 4,\; 0,\; 4) \;\sim\; i, \\
         \zeta_8^4 &= (-16,\; 0,\; 0,\; 0,\; 16) \;\sim\; -1, \\
         \zeta_8^8 &= (256,\; 0,\; 0,\; 0,\; 256) \;\sim\; +1, \\
         \zeta_8\,\bar{\zeta}_8 &= (4,\; 0,\; 0,\; 0,\; 4) \;\sim\; +1. \end{aligned} \tag{32}
        $$

    4.  **Derivative operator $Df$, quotient-derivative Wronskian law, and variational Euler–Lagrange derivative (`thm35`):** for any functions $f, g\colon \mathbb{Z} \to \mathbb{Z}$, the difference derivative $(Df)(x) = f(x+1) - f(x)$ satisfies linearity, the Leibniz product rule, the second-derivative formula, and the Wronskian law for the numerator of the quotient derivative $D(f/g)$:

        <a id="eq:deriv-lin"></a><a id="eq:deriv-leibniz"></a><a id="eq:deriv-second"></a><a id="eq:deriv-quotient-wronskian"></a>

        $$
        \begin{aligned}
         D(af + bg)(x) &= a\,Df(x) + b\,Dg(x), \\
         D(f\cdot g)(x) &= f(x+1)\,Dg(x) + Df(x)\,g(x), \\
         D(Df)(x) &= f(x+2) - 2f(x+1) + f(x), \\
         f(x+1)g(x) - f(x)g(x+1) &= g(x)\,Df(x) - f(x)\,Dg(x) \;=\; -\mathcal{W}(f, g)(x). \end{aligned} \tag{33}
        $$

        For the action functional of a composite trajectory $(L_1, w, L_2)$ of the form

        <a id="eq:cascade-action-def"></a>

        $$
        \mathcal{S}(D_w) \;=\; Q_2\bigl(Q_w D_1 + P_1 D_w\bigr) + P_1 P_w D_2, \tag{34}
        $$

        varying the active segment drift $D_w \mapsto D_w'$ at fixed boundary multipliers $(P_w, Q_w)$ yields

        <a id="eq:variational-euler-lagrange"></a>

        $$
        \delta\mathcal{S} \;=\; \mathcal{S}(D_w') - \mathcal{S}(D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2, \tag{35}
        $$

        where for $P_1, Q_2 \ge 1$ the stationarity condition $\delta\mathcal{S} = 0$ is equivalent to $D_w' = D_w$.

    5.  **Inductive tower of higher difference derivatives $D^n f$ of all orders $n \in \mathbb{N}$ (discrete algebraic counterpart of class $C^\infty$) and exact Taylor–Newton expansion (`thm38`):** the term “discrete $C^\infty$ tower” is used here strictly as the algebraic counterpart of infinite differentiability on $\mathbb{Z}$ (the existence of finite differences of all orders $n \in \mathbb{N}$ with non-vanishing denominators, distinct from topological smoothness on continuum manifolds). The inductive derivative tower

        <a id="eq:field-deriv-n-def"></a>

        $$
        (D^0 f)(x) \;:=\; f(x),
         \qquad
         (D^{n+1} f)(x) \;:=\; (D^n f)(x+1) - (D^n f)(x) \tag{36}
        $$

        satisfies the semigroup composition law

        <a id="eq:field-deriv-composition"></a>

        $$
        D^m\bigl(D^n f\bigr)(x) \;=\; \bigl(D^{m+n} f\bigr)(x)
         \qquad (\forall m, n \in \mathbb{N}), \tag{37}
        $$

        annihilates quadratic polynomials $f_2(x) = c_2 x^2 + c_1 x + c_0$ at all orders $n \ge 3$ and cubic polynomials $f_3(x) = c_3 x^3 + c_2 x^2 + c_1 x + c_0$ at all orders $n \ge 4$, reconstructs $f_2(x+h)$ and $f_3(x+h)$ by exact finite Taylor–Newton series without remainder:

        <a id="eq:taylor-newton-quad"></a><a id="eq:taylor-newton-cubic"></a>

        $$
        \begin{aligned}
         2\,f_2(x+h) &= 2\,f_2(x) + 2h\,Df_2(x) + h(h-1)\,D^2f_2(x), \\
         6\,f_3(x+h) &= 6\,f_3(x) + 6h\,Df_3(x) + 3h(h-1)\,D^2f_3(x) + h(h-1)(h-2)\,D^3f_3(x), \end{aligned} \tag{38}
        $$

        and defines the closed-form projective $n$-th quotient derivative $D^n(f/g)(x) = N_n(x) / G_n(x)$ across all orders $n \in \mathbb{N}$ (`thm38`, `thm39`), where for the homogeneous Weierstrass denominator $g(t) = R_3(t) = \mathcal{C}_3(t)^2 + \mathcal{S}_3(t)^2$ one has unconditionally (for all $n \in \mathbb{N}$ and $x \in \mathbb{Z}$) $1 \le g(t)$ and $1 \le G_n(x)$:

        <a id="eq:quotient-deriv-n-base"></a><a id="eq:quotient-deriv-n-numer"></a><a id="eq:c-infinity-denom-pos"></a>

        $$
        \begin{aligned}
         N_0(x) &:= f(x), \qquad G_0(x) \;:=\; g(x), \\
         N_{n+1}(x) &:= N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \\
         G_n(x) &:= \prod_{j=0}^{n} g(x+j) \;\ge\; 1, \end{aligned} \tag{39}
        $$

        satisfying the denominator shift identity and division-free projective differentiation step law:

        <a id="eq:quotient-denom-shift"></a><a id="eq:quotient-deriv-step-cancel"></a>

        $$
        \begin{aligned}
         G_n(x+1)\,g(x) &= g(x+n+1)\,G_n(x) \;=\; G_{n+1}(x), \\
         \bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x) &= N_{n+1}(x)\,G_n(x). \end{aligned} \tag{40}
        $$

???+ success "Proof"

    We establish items (i)–(v) in order.

    Item (i). Expanding the squares gives the parallelogram identity:

    $$
    (C + S)^2 + (C - S)^2 \;=\; (C^2 + 2CS + S^2) + (C^2 - 2CS + S^2) \;=\; 2(C^2 + S^2).
    $$

    On the $L^1$-diamond $|C| + |S| = Q \ge 1$, the integers $C$ and $S$ have either the same sign (so $|C + S| = |C| + |S| = Q$) or opposite signs (so $|C - S| = |C| + |S| = Q$). In either case, one of the squares $(C + S)^2$ or $(C - S)^2$ equals $Q^2 \ge 1$ while the other is non-negative as the square of an integer. This yields [(23)](#eq:diamond-norm-positivity) and [(23)](#eq:weierstrass-denom-pos). Equation [(24)](#eq:brahmagupta-no-zero-divisors) is the Brahmagupta–Fibonacci identity; since the product of two integers $\ge 1$ is $\ge 1$, the product of any two diamond points never vanishes.

    Items (ii)–(iii). Commutativity, associativity, and distributivity of [(25)](#eq:gauss-field-add)–[(25)](#eq:gauss-field-mul) and [(28)](#eq:sqrt2-field-add)–[(28)](#eq:sqrt2-field-mul), as well as Pell norm multiplicativity [(29)](#eq:pell-norm-mult), follow by polynomial expansion over $\mathbb{Z}$. Evaluating the product on the left-hand side of [(27)](#eq:gauss-field-inverse) via [(25)](#eq:gauss-field-mul) gives:

    $$
    \begin{aligned}
     (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr)
     &= \bigl(X(RX) - Y(-RY),\; X(-RY) + Y(RX),\; R(X^2 + Y^2)\bigr) \\
     &= \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr).
    \end{aligned}
    $$

    Since the first and third entries coincide and equal $R(X^2 + Y^2) \ge 1$, the resulting triple is projectively equivalent to the multiplicative identity $(1, 0, 1)$. Similarly, by [(28)](#eq:sqrt2-field-mul) in $\mathbb{Q}(\sqrt{m})$ for any $m \in \mathbb{Z}$ we have:

    $$
    \begin{aligned}
     (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr)
     &= \bigl(a(Da) + m\,b(-Db),\; a(-Db) + b(Da),\; D(a^2 - m\,b^2)\bigr) \\
     &= \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1).
    \end{aligned}
    $$

    For $\zeta_8 = (0, 1, 0, 1, 2)$ in $\mathbb{Q}(i, \sqrt{2})$ at $m = 2$, direct multiplication by $((a_1 + b_1\sqrt{2}) + i(c_1 + d_1\sqrt{2}))((a_2 + b_2\sqrt{2}) + i(c_2 + d_2\sqrt{2}))$ using $(b_1 d_2 + d_1 b_2)(\sqrt{2})^2 = 2(1\cdot 1 + 1\cdot 1) = 4$ in the imaginary part yields $\zeta_8^2 = (0, 0, 4, 0, 4) \sim i$, from which repeated squaring gives [(32)](#eq:zeta8-pow4)–[(32)](#eq:zeta8-norm).

    Item (iv). Adding and subtracting $f(x+1)g(x)$ in the forward difference of a product yields the Leibniz rule [(33)](#eq:deriv-leibniz):

    $$
    \begin{aligned}
     D(f\cdot g)(x) &= f(x+1)g(x+1) - f(x)g(x) \\
     &= f(x+1)\bigl(g(x+1) - g(x)\bigr) + \bigl(f(x+1) - f(x)\bigr)g(x) \\
     &= f(x+1)\,Dg(x) + Df(x)\,g(x).
    \end{aligned}
    $$

    Expanding the right-hand side of [(33)](#eq:deriv-quotient-wronskian) gives:

    $$
    \begin{aligned}
     g(x)\,Df(x) - f(x)\,Dg(x) &= g(x)\bigl(f(x+1) - f(x)\bigr) - f(x)\bigl(g(x+1) - g(x)\bigr) \\
     &= f(x+1)g(x) - f(x)g(x+1) \;=\; -\mathcal{W}(f, g)(x).
    \end{aligned}
    $$

    Subtracting $\mathcal{S}(D_w)$ from $\mathcal{S}(D_w')$ in [(34)](#eq:cascade-action-def) cancels the boundary terms $Q_2 Q_w D_1$ and $P_1 P_w D_2$, leaving

    $$
    \delta\mathcal{S} \;=\; Q_2 P_1 (D_w' - D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2,
    $$

    proving [(35)](#eq:variational-euler-lagrange).

    Item (v). The composition law [(37)](#eq:field-deriv-composition) follows by induction on $m \in \mathbb{N}$: for $m = 0$ both sides equal $D^n f$, and the inductive step $m \to m + 1$ follows from [(36)](#eq:field-deriv-n-def). For a quadratic polynomial $f_2(x) = c_2 x^2 + c_1 x + c_0$, direct evaluation gives:

    $$
    \begin{aligned}
     (Df_2)(x) &= 2c_2 x + c_2 + c_1, \\
     (D^2 f_2)(x) &= 2c_2 \;=\; \mathrm{const}, \\
     (D^3 f_2)(x) &= 2c_2 - 2c_2 \;=\; 0,
    \end{aligned}
    $$

    whence by [(37)](#eq:field-deriv-composition) we have $(D^{k+3} f_2)(x) = D^k(D^3 f_2)(x) = 0$ for all $k \in \mathbb{N}$. Similarly, for a cubic polynomial $f_3(x)$ we have $(D^3 f_3)(x) = 6c_3 = \mathrm{const}$ and $(D^{k+4} f_3)(x) = 0$, while substituting the expressions for $Df_3(x)$, $D^2 f_3(x)$, and $D^3 f_3(x)$ into the right-hand side of [(38)](#eq:taylor-newton-cubic) matches $6 f_3(x+h)$ identically. Finally, by induction on $n \in \mathbb{N}$ we verify the denominator shift identity [(40)](#eq:quotient-denom-shift): at $n = 0$ both sides equal $g(x+1)g(x) = G_1(x)$, and for $n \to n + 1$ we have

    $$
    \begin{aligned}
     G_{n+1}(x+1)\,g(x) &= \bigl(g(x+n+2)\,G_n(x+1)\bigr)\,g(x) \\
     &= g(x+n+2)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= g(x+n+2)\,G_{n+1}(x) \;=\; G_{n+2}(x).
    \end{aligned}
    $$

    Multiplying the numerator of the forward difference $N_n(x+1)/G_n(x+1) - N_n(x)/G_n(x)$ by $g(x)$ and substituting $G_n(x+1)g(x) = g(x+n+1)G_n(x)$ factors out $G_n(x)$:

    $$
    \begin{aligned}
     \bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x)
     &= N_n(x+1)\,g(x)\,G_n(x) - N_n(x)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= \bigl(N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1)\bigr)\,G_n(x) \\
     &= N_{n+1}(x)\,G_n(x),
    \end{aligned}
    $$

    proving [(40)](#eq:quotient-deriv-step-cancel), while for $g(t) \ge 1$ induction on $n \in \mathbb{N}$ proves [(39)](#eq:c-infinity-denom-pos). ◻

## Closed-Form Evaluation of Discrete Ring Sums (Integrals) of Fresnel, Jacobi, Dirichlet, Parseval, and Bessel Type {#sec:integrals}

In Liouville’s continuum differential algebra, improper Fresnel diffraction integrals, elliptic integrals, Dirichlet’s sine integral, and Bessel integrals admit no closed form in elementary functions. On the finite phase ring $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$, their discrete ring analogs (finite Riemann sums over a full period or quadrant of the ring) evaluate in closed integer form via two operators:

1.  The two-tick symplectic Verlet difference recurrence

    <a id="eq:verlet-recurrence"></a>

    $$
    \varphi(t+1) - 2\varphi(t) + \varphi(t-1) \;=\; \Phi_{\mathrm{accel}} \tag{41}
    $$

    has the exact quadratic-phase solution

    <a id="eq:verlet-parabola"></a>

    $$
    \varphi(t) \;=\; \varphi_0 + \omega_0 t + \Phi_{\mathrm{accel}}\,\frac{t(t-1)}{2}, \tag{42}
    $$

    which generates Liouville’s elementary circular basis at zero acceleration ($\Phi_{\mathrm{accel}} = 0$) and the quadratic-phase Fresnel–Airy-type basis at constant non-zero acceleration ($\Phi_{\mathrm{accel}} \ne 0$).

2.  On two coupled rings at Gauss’s lemniscate modulus $k^2 = 1/|e|_2^2 = 1/2$ ($k = \sqrt{2}/2 \in \mathbb{Q}(\sqrt{2})$), the discrete Jacobi-type triad is defined by:

    <a id="eq:jacobi-sn"></a><a id="eq:jacobi-cn"></a><a id="eq:jacobi-dn"></a>

    $$
    \begin{aligned}
     \mathrm{sn}_Q(\varphi) &:= \mathcal{S}_Q(\varphi), \\
     \mathrm{cn}_Q(\varphi) &:= \mathcal{C}_Q(\varphi), \\
     2\,\mathrm{dn}_Q(\varphi) &:= 2Q - |\mathcal{S}_Q(\varphi)|. \end{aligned} \tag{43}
    $$

Define the five canonical discrete ring sums (ring analogs of the classical Fresnel, Jacobi, Dirichlet, Parseval, and Bessel integrals):

<a id="eq:def-fresnel-c"></a><a id="eq:def-fresnel-s"></a><a id="eq:def-elliptic"></a><a id="eq:def-dirichlet"></a><a id="eq:def-parseval"></a><a id="eq:def-bessel"></a>

$$
\begin{aligned}
 \mathcal{C}_{\mathrm{Fresnel}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi^2), \\
 \mathcal{S}_{\mathrm{Fresnel}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi^2), \\
 \mathcal{I}_{\mathrm{ell}}(d; a, b) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\bigl(a\,|\mathcal{C}_d(\varphi)| + b\,|\mathcal{S}_d(\varphi)|\bigr), \\
 \mathrm{Si}_d(\Phi) &:= \sum_{\varphi=1}^{\Phi}\mathrm{tdiv}\bigl(\mathcal{S}_d(\varphi),\, \varphi\bigr), \\
 \mathcal{I}_{\mathrm{Parseval}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi)^2 \;=\; \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi)^2, \\
 \mathcal{J}_{0,d}(k) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d\bigl(k\,\mathcal{S}_d(\varphi)\bigr), \end{aligned} \tag{44}
$$

where $\mathrm{tdiv}(a, b)$ denotes integer division truncated toward zero.

<a id="thm:main-2"></a>
!!! note "Theorem 5 (Invariants of the Discrete Lemniscate Jacobi-Type Triad and Parametric Ring Sums)"

    For all $Q, m, k_{\mathrm{turns}}, a, b \in \mathbb{Z}$ and any summation horizon $L \in \mathbb{N}$, the discrete Jacobi-type triad [(43)](#eq:jacobi-sn)–[(43)](#eq:jacobi-dn) on $\mathbb{Z}_{4Q}$ satisfies the pointwise conservation laws:

    <a id="eq:jacobi-inv-1"></a><a id="eq:jacobi-inv-2"></a>

    $$
    \begin{aligned}
     |\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)| &= m + (Q - m) \;\equiv\; Q, \\
     2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)| &= (2Q - m) + m \;\equiv\; 2Q, \end{aligned} \tag{45}
    $$

    the integral identities over any horizon $L \in \mathbb{N}$:

    <a id="eq:jacobi-int-1"></a><a id="eq:jacobi-int-2"></a>

    $$
    \begin{aligned}
     \sum_{\varphi=0}^{L-1}\bigl(|\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)|\bigr) &= L\,Q, \\
     \sum_{\varphi=0}^{L-1}\bigl(2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)|\bigr) &= 2\,L\,Q, \end{aligned} \tag{46}
    $$

    and the closed-form evaluations at $d = 3$ ($Q_\square(3) = 128$):

    <a id="eq:parametric-elliptic-full"></a><a id="eq:parametric-elliptic-quad"></a>

    $$
    \begin{aligned}
     k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{ell}}(3;\, a, b) &= 32,768\,k_{\mathrm{turns}}(a + b), \\
     \sum_{\varphi=0}^{127}\bigl(a\,\mathcal{C}_3(\varphi) + b\,\mathcal{S}_3(\varphi)\bigr) &= 8256\,a + 8128\,b. \end{aligned} \tag{47}
    $$

???+ success "Proof"

    Identities [(45)](#eq:jacobi-inv-1) and [(45)](#eq:jacobi-inv-2) follow by direct substitution of the local projections $|\mathrm{sn}_Q| = m$, $|\mathrm{cn}_Q| = Q - m$, and $2\,\mathrm{dn}_Q = 2Q - m$. Since the right-hand sides of [(45)](#eq:jacobi-inv-1) and [(45)](#eq:jacobi-inv-2) are constant in phase, factoring the constant out of the sum via Theorem [Theorem 1](#thm:main-1)(iv) [(17)](#eq:constant-extraction) yields [(46)](#eq:jacobi-int-1) and [(46)](#eq:jacobi-int-2). Over the full ring $N_{\mathrm{ring}}(3) = 512$, each absolute projection $|\mathcal{C}_3|$ and $|\mathcal{S}_3|$ equals the sum of two positive half-waves [(21)](#eq:half-wave-area):

    $$
    \sum_{\varphi=0}^{511} |\mathcal{C}_3(\varphi)| \;=\; \sum_{\varphi=0}^{511} |\mathcal{S}_3(\varphi)| \;=\; 2\,Q_\square(3)^2 \;=\; 2\times 128^2 \;=\; 32,768,
    $$

    which by linearity gives [(47)](#eq:parametric-elliptic-full). Over the first quadrant $\varphi \in [0, 127]$, we have $\mathcal{C}_3(m) = 128 - m$ and $\mathcal{S}_3(m) = m$, so by the arithmetic series formula:

    $$
    \begin{aligned}
     \sum_{m=0}^{127} \mathcal{C}_3(m) &= \sum_{m=0}^{127} (128 - m) \;=\; \frac{128\cdot 129}{2} \;=\; 8256, \\
     \sum_{m=0}^{127} \mathcal{S}_3(m) &= \sum_{m=0}^{127} m \;=\; \frac{127\cdot 128}{2} \;=\; 8128,
    \end{aligned}
    $$

    proving [(47)](#eq:parametric-elliptic-quad). ◻

<a id="thm:main-2b"></a>
!!! note "Theorem 6 (Closed-Form Discrete Ring Sums of Fresnel, Dirichlet, Parseval, and Bessel Type)"

    At $d = 3$, for all $c_{\mathrm{sq}}, k_{\mathrm{turns}} \in \mathbb{Z}$, the discrete ring sums [(44)](#eq:def-fresnel-c)–[(44)](#eq:def-bessel) take the following exact values:

    1.  **Quadratic-phase ring sums of Fresnel type:**

        <a id="eq:fresnel-closed"></a>

        $$
        \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{C}_3(\varphi^2) \;=\; \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{S}_3(\varphi^2) \;=\; 2048\,c_{\mathrm{sq}}, \tag{48}
        $$

        where the entire non-zero contribution is concentrated at the 32 points of the stationary-phase bisector $\psi = K_P(3) = 64$.

    2.  **Harmonic orthogonality, discrete Dirichlet-type sum, and arbitrary-$Q$ Parseval decomposition (`thm2`, `thm39`):** the cosine and sine projections are strictly orthogonal over the full period of the ring, the Dirichlet sum is constant across the second quadrant, and the Parseval energy sum for any quarter-period $Q \in \mathbb{Z}$ decomposes into the continuum cubic main term $8Q^3$ plus the exact discrete Euler–Maclaurin correction $4Q$:

        <a id="eq:ortho-cs-zero"></a><a id="eq:dirichlet-closed"></a><a id="eq:parseval-general-q"></a><a id="eq:parseval-closed"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) &= 0, \\
         \mathrm{Si}_3(128) &= \mathrm{Si}_3(256) \;=\; 128, \\
         6\,\mathcal{I}_{\mathrm{Parseval}}(Q) &= 4Q\,(2Q^2 + 1) \;=\; 8Q^3 + 4Q, \\
         6\,k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{Parseval}}(3) &= k_{\mathrm{turns}}\,N_{\mathrm{ring}}(3)\bigl(2\,Q_\square(3)^2 + 1\bigr) \;=\; 16,777,728\,k_{\mathrm{turns}}, \end{aligned} \tag{49}
        $$

        whence at $Q = Q_\square(3) = 128$ we obtain $\mathcal{I}_{\mathrm{Parseval}}(3) = 2,796,288$.

    3.  **Discrete Bessel-type ring sum and its exact root:**

        <a id="eq:bessel-k0"></a><a id="eq:bessel-k1"></a><a id="eq:bessel-k4"></a>

        $$
        \begin{aligned}
         \mathcal{J}_{0,3}(0) &= 65,536, \\
         \mathcal{J}_{0,3}(1) &= 32,768, \\
         \mathcal{J}_{0,3}\bigl(d_{\mathrm{in}}(\square)\bigr) &= \mathcal{J}_{0,3}(4) \;=\; 0. \end{aligned} \tag{50}
        $$

???+ success "Proof"

    We prove items (i)–(iii) in sequence.

    Item (i). Partition the 512 residues $\varphi \in \{0, 1, \dots, 511\}$ by their 2-adic valuation:

    -   For odd $\varphi = 2k + 1$ (256 points) and even $\varphi \equiv 2, 4, 6 \pmod 8$ (192 points), shifting the argument by +128 or +64 shifts the quadratic phase $\varphi^2 \pmod{512}$ by the exact half-period +256. By Euler’s identity [(15)](#eq:rotator-euler-identity), these 448 terms cancel pairwise to zero:

        $$
        \mathcal{E}_3(\psi + 256) + \mathcal{E}_3(\psi) \;=\; (0,\, 0).
        $$

    -   For $\varphi \equiv 0 \pmod{16}$ (32 points of the form $\varphi = 16k$), the square is divisible by 256, where the 16 points with even $k$ yield $\varphi^2 \equiv 0 \pmod{512}$ ($\mathcal{C}_3(0) = +128$) and the 16 points with odd $k$ yield $\varphi^2 \equiv 256 \pmod{512}$ ($\mathcal{C}_3(256) = -128$), summing to zero.

    -   For the remaining 32 points $\varphi \equiv 8 \pmod{16}$, of the form $\varphi = 8(2k + 1)$ for $k \in \{0, \dots, 31\}$, the square evaluates to

        $$
        \varphi^2 \;=\; 64\,(2k + 1)^2 \;=\; 64\,\bigl(8\,\tfrac{k(k+1)}{2} + 1\bigr) \;\equiv\; 64 \pmod{512}.
        $$

        All 32 of these points land on the stationary-phase bisector $\psi = K_P(3) = 64$, where $\mathcal{C}_3(64) = \mathcal{S}_3(64) = 64$, yielding

        $$
        \mathcal{C}_{\mathrm{Fresnel}}(3) \;=\; \mathcal{S}_{\mathrm{Fresnel}}(3) \;=\; 32 \times 64 \;=\; 2048.
        $$

    Multiplying by the constant $c_{\mathrm{sq}}$ via [(17)](#eq:linear-factor-extraction) gives [(48)](#eq:fresnel-closed).

    Item (ii). Because $\mathcal{C}_Q(-\varphi) = \mathcal{C}_Q(\varphi)$ is even while $\mathcal{S}_Q(-\varphi) = -\mathcal{S}_Q(\varphi)$ is odd (and $\mathcal{C}_Q\mathcal{S}_Q = 0$ at the poles $\varphi = 0$ and $\varphi = 2Q$), pairing $\varphi$ with $4Q - \varphi$ yields [(49)](#eq:ortho-cs-zero). On the first quadrant $1 \le \varphi \le 128$, we have $\mathcal{S}_3(\varphi) = \varphi$, so $\mathrm{tdiv}(\mathcal{S}_3(\varphi), \varphi) = \mathrm{tdiv}(\varphi, \varphi) = 1$ and

    $$
    \mathrm{Si}_3(128) \;=\; \sum_{\varphi=1}^{128} 1 \;=\; 128.
    $$

    On the second quadrant $129 \le \varphi \le 256$, we have $0 \le \mathcal{S}_3(\varphi) = 256 - \varphi < \varphi$, so truncated integer division gives $\mathrm{tdiv}(256 - \varphi, \varphi) = 0$, whence $\mathrm{Si}_3(256) = \mathrm{Si}_3(128) = 128$, proving [(49)](#eq:dirichlet-closed).

    For Parseval’s sum [(44)](#eq:def-parseval) at an arbitrary quarter-period $Q \ge 1$, the sum of squares across the four quadrants of length $Q$ consists of two peaks $\pm Q$ and four sums of squares from 1 to $Q - 1$:

    $$
    \mathcal{I}_{\mathrm{Parseval}}(Q) \;=\; 2\,Q^2 + 4\sum_{m=1}^{Q-1} m^2 \;=\; 2\,Q^2 + \frac{4(Q - 1)Q(2Q - 1)}{6} \;=\; \frac{4Q(2Q^2 + 1)}{6},
    $$

    giving $6\,\mathcal{I}_{\mathrm{Parseval}}(Q) = 4Q(2Q^2 + 1) = 8Q^3 + 4Q$, which proves [(49)](#eq:parseval-general-q) (where $8Q^3 / (6\cdot 4Q\cdot Q^2) = 1/3$ is the continuum integral $\int_0^1 (1-2t)^2\,\mathrm{d}t$ and $4Q$ is the exact discrete trapezoidal correction). Substituting $Q = 128$ ($4Q = 512$, $2Q^2 + 1 = 32,769$) gives [(49)](#eq:parseval-closed).

    Item (iii). At $k = 0$, $\mathcal{C}_3(0) = 128$ at all 512 points, giving $\mathcal{J}_{0,3}(0) = 512 \times 128 = 65,536$. At $k = 1$, since $|\mathcal{S}_3(\varphi)| \le 128$, we have $\mathcal{C}_3(\mathcal{S}_3(\varphi)) = 128 - |\mathcal{S}_3(\varphi)| = |\mathcal{C}_3(\varphi)|$, whose sum over the ring is $2\,Q^2 = 32,768$. At $k = 4$, as $\varphi$ traverses each quadrant of length 128, the argument $4\,\mathcal{S}_3(\varphi)$ steps by $\pm 4$ across a full period of 512, over which the sum of $\mathcal{C}_3$ vanishes by [(21)](#eq:full-turn-zero). This proves [(50)](#eq:bessel-k0)–[(50)](#eq:bessel-k4). ◻

## Multidimensional Riemann Cubature on Shells $O_2(d)$ in Arbitrary Dimension $d$ and Rational Brackets for $\pi$ {#sec:continuum-emergence}

<a id="rem:q-sqrt2-cuboctahedron-closure"></a>
!!! tip "Remark 2 (Internal closure of the $\mathbb{Q}(\sqrt{d-1}) \leftrightarrow O_{d-1}(d)$ coupling in arbitrary dimension $d \ge 2$ and projection onto the unit sphere $S^{d-1}$)"

    In arbitrary dimension $d \ge 2$, every vertex $e = (e_1, \dots, e_d) \in O_{d-1}(d) \subset \{-1, 0, +1\}^d$ satisfies $\sum_{i=1}^d e_i^2 = d - 1 =: m$ and lies on the Euclidean sphere of radius $|e|_2 = \sqrt{d - 1} = \sqrt{m}$ (at $d = 3$, $m = 2$, the shell $O_2(3)$ is the 12-vertex cuboctahedron of radius $\sqrt{2}$). In the homogeneous projective arithmetic of the field $\mathbb{Q}(\sqrt{m})$ from Theorem [Theorem 4](#thm:main-34-field)(iii) (`thm39`), the radial projection of any vertex $e \in O_{d-1}(d)$ onto the unit sphere $S^{d-1}$ is represented without leaving $\mathbb{Q}(\sqrt{m})$ for $\mathbb{R}$ by integer triples $(a, b, D) \in \mathbb{Z}^3$ encoding $(a + b\sqrt{m})/D$:

    <a id="eq:unit-sphere-sqrt2-triple"></a>

    $$
    \hat{e}_i \;=\; \frac{e_i}{\sqrt{m}} \;=\; \frac{0 + e_i\sqrt{m}}{m} \;\longleftrightarrow\; (0,\, e_i,\, m) \;\in\; \mathbb{Z}^3
     \qquad (i = 1, \dots, d). \tag{51}
    $$

    Squaring each component via the multiplication rule [(28)](#eq:sqrt2-field-mul) in $\mathbb{Q}(\sqrt{m})$ yields

    <a id="eq:unit-sphere-sqrt2-square"></a>

    $$
    (0,\, e_i,\, m) \otimes_{\sqrt{m}} (0,\, e_i,\, m) \;=\; \bigl(0\cdot 0 + m\,e_i^2,\; 0\cdot e_i + e_i\cdot 0,\; m\cdot m\bigr) \;=\; \bigl(m\,e_i^2,\; 0,\; m^2\bigr), \tag{52}
    $$

    whence the sum of squares of all $d$ direction cosines at common denominator $D = m^2$ equals the projective identity on $S^{d-1}$ in every dimension $d \ge 2$:

    <a id="eq:unit-sphere-sqrt2-norm1"></a>

    $$
    \biggl(m\sum_{i=1}^{d} e_i^2,\; 0,\; m^2\biggr) \;=\; (m^2,\; 0,\; m^2) \;\sim\; (1,\; 0,\; 1). \tag{53}
    $$

    Likewise, on the 2-coordinate shell $O_2(d) = \{e \in \{-1, 0, +1\}^d \mid \sum_{i=1}^d e_i^2 = 2\}$ of $|V_{O_2}(d)| = 2d(d-1)$ vertices, slicing along any coordinate axis $e_1 \in \{-1, 0, +1\}$ in arbitrary dimension $d \ge 2$ partitions $O_2(d)$ into three belts of sizes

    <a id="eq:belt-sizes-general-d"></a>

    $$
    \bigl(|Z_{-1}(d)|,\; |Z_0(d)|,\; |Z_{+1}(d)|\bigr) \;=\; \bigl(2(d-1),\; 2(d-1)(d-2),\; 2(d-1)\bigr), \tag{54}
    $$

    which sum to $2d(d-1) = |V_{O_2}(d)|$, and assigning the center weight $w_0(d) = 2(d-1)(6-d)$ to the origin $\mathbf{0} \in \mathbb{Z}^d$ yields exact parabolic Simpson slice weights along every axis in every dimension $d \ge 2$ (`thm39`):

    <a id="eq:simpson-weights-general-d"></a>

    $$
    \bigl(2(d-1),\; 2(d-1)(d-2) + 2(d-1)(6-d),\; 2(d-1)\bigr) \;=\; \bigl(2(d-1),\; 8(d-1),\; 2(d-1)\bigr) \;=\; 2(d-1)\times(1,\, 4,\, 1) \tag{55}
    $$

    of total weight $12(d-1)$. At $d = 3$, the belts [(54)](#eq:belt-sizes-general-d) become equizonal $(4, 4, 4)$ and the center weight $w_0(3) = 12$ coincides with the vertex count $|V_{O_2}(3)| = 12$.

For any three-dimensional function $F\colon \mathbb{Z}^3 \to \mathbb{Z}$, define the 13-point center-plus-shell cubature operator on the cuboctahedron $O_2(d)$, assigning weight $|V_{O_2}(d)| = 12$ to the origin $(0, 0, 0)$ alongside the sum over the 12 shell vertices of $O_2(d)$:

<a id="eq:cuboct-3d-integrator"></a>

$$
\mathcal{I}_{O_2(d)}(F) \;:=\; |V_{O_2}(d)|\cdot F(0, 0, 0) \;+\; \sum_{e \in O_2(d)} F(e_x, e_y, e_z). \tag{56}
$$

<a id="thm:main-3"></a>
!!! note "Theorem 7 (Equizonal Partition and Functional 3D Cubature on the Cuboctahedron)"

    At $d = 3$, for any functions $F, G\colon \mathbb{Z}^3 \to \mathbb{Z}$ of arbitrary degree and any coefficients $c_0, c_x, c_y, c_z, c_{xy}, c_{xz}, c_{yz} \in \mathbb{Z}$, the following statements hold:

    1.  **Equizonal partition and Simpson weights:** projecting the 12 vertices of the cuboctahedron $O_2(3)$ onto any coordinate axis $e_x \in \{-1, 0, +1\}$ partitions the shell into three equizonal belts of 4 vertices each:

        <a id="eq:equizonal-444"></a>

        $$
        \bigl(|Z_{-1}|,\, |Z_0|,\, |Z_{+1}|\bigr) \;=\; (4,\, 4,\, 4), \tag{57}
        $$

        which combined with the central node of weight 12 in the operator [(56)](#eq:cuboct-3d-integrator) form the one-dimensional parabolic Simpson weights of total weight 24:

        <a id="eq:simpson-weights-4-16-4"></a>

        $$
        (4,\, 4 + 12,\, 4) \;=\; (4,\, 16,\, 4) \;=\; 4\times(1,\, 4,\, 1). \tag{58}
        $$

    2.  **Additivity and annihilation of odd functions of arbitrary order:** the functional $\mathcal{I}_{O_2(3)}$ is linear and identically annihilates every centrally odd and every axis-reflection-odd function:

        <a id="eq:functional-additivity"></a><a id="eq:functional-central-odd"></a><a id="eq:functional-axis-odd"></a>

        $$
        \begin{aligned}
         \mathcal{I}_{O_2(3)}(F + G) &= \mathcal{I}_{O_2(3)}(F) + \mathcal{I}_{O_2(3)}(G), \\
         \mathcal{I}_{O_2(3)}\bigl(F(\mathbf{e}) - F(-\mathbf{e})\bigr) &= 0, \\
         \mathcal{I}_{O_2(3)}\bigl(F(e_x, e_y, e_z) - F(-e_x, e_y, e_z)\bigr) &= 0. \end{aligned} \tag{59}
        $$

    3.  **Exact three-dimensional Riemann cubature and 2nd/4th moment isotropy laws:** on every even quadratic and biquadratic form (using $e_i^4 = e_i^2$ on $O_2(3)$), the operator [(56)](#eq:cuboct-3d-integrator) evaluates to

        <a id="eq:unified-even-cubature"></a>

        $$
        \mathcal{I}_{O_2(3)}\!\bigl(c_0 + c_x e_x^2 + c_y e_y^2 + c_z e_z^2 + c_{xy} e_x^2 e_y^2 + c_{xz} e_x^2 e_z^2 + c_{yz} e_y^2 e_z^2\bigr)
         \;=\; 24\,c_0 + 8(c_x + c_y + c_z) + 4(c_{xy} + c_{xz} + c_{yz}), \tag{60}
        $$

        reproducing the exact three-dimensional continuum Riemann integral for every cubic polynomial $P(x, y, z)$:

        <a id="eq:riemann-3d-exact"></a>

        $$
        \mathcal{I}_{O_2(3)}(P) \;=\; 3\iiint_{[-1,1]^3} P(x, y, z)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z \;=\; 24\,c_0 + 8(c_x + c_y + c_z), \tag{61}
        $$

        together with spherical second-moment isotropy and the fourth-moment law for any wavevector $\mathbf{k} = (k_1, k_2, k_3) \in \mathbb{Z}^3$:

        <a id="eq:cuboct-isotropy-2"></a><a id="eq:cuboct-isotropy-4"></a>

        $$
        \begin{aligned}
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^2 &= 8\,|\mathbf{k}|^2, \\
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^4 &= 8\sum_{i=1}^3 k_i^4 + 24\sum_{1\le i<j\le 3} k_i^2 k_j^2 \;=\; 12\,|\mathbf{k}|^4 - 4\sum_{i=1}^3 k_i^4. \end{aligned} \tag{62}
        $$

???+ success "Proof"

    We prove items (i)–(iii) in sequence.

    Item (i). The twelve vertices of $O_2(3) = \{e \in \{-1, 0, +1\}^3 \mid e_x^2 + e_y^2 + e_z^2 = 2\}$ partition by the coordinate $e_x \in \{-1, 0, +1\}$ into three disjoint slices:

    $$
    \begin{aligned}
     Z_{-1} &= \bigl\{(-1, -1, 0),\; (-1, +1, 0),\; (-1, 0, -1),\; (-1, 0, +1)\bigr\}, \\
     Z_{0} &= \bigl\{(0, -1, -1),\; (0, -1, +1),\; (0, +1, -1),\; (0, +1, +1)\bigr\}, \\
     Z_{+1} &= \bigl\{(+1, -1, 0),\; (+1, +1, 0),\; (+1, 0, -1),\; (+1, 0, +1)\bigr\}.
    \end{aligned}
    $$

    Each slice contains exactly 4 vertices, giving [(57)](#eq:equizonal-444). Adding the origin weight $|V_{O_2}(3)| = 12$ to the equatorial slice $e_x = 0$ yields slice weights $(4, 16, 4) = 4\times(1, 4, 1)$, proving [(58)](#eq:simpson-weights-4-16-4).

    Item (ii). Linearity [(59)](#eq:functional-additivity) follows from termwise addition of the finite sums in [(56)](#eq:cuboct-3d-integrator). Because central inversion $\mathbf{e} \mapsto -\mathbf{e}$ and coordinate reflection $e_x \mapsto -e_x$ are bijections of $O_2(3)$ onto itself that fix the origin $(0, 0, 0)$, the sums of differences $F(\mathbf{e}) - F(-\mathbf{e})$ and $F(e_x, e_y, e_z) - F(-e_x, e_y, e_z)$ cancel pairwise, establishing [(59)](#eq:functional-central-odd) and [(59)](#eq:functional-axis-odd).

    Item (iii). We evaluate $\mathcal{I}_{O_2(3)}$ on the basis even monomials:

    -   On the constant 1:

        $$
        \mathcal{I}_{O_2(3)}(1) \;=\; 12\cdot 1 + 12\cdot 1 \;=\; 24.
        $$

    -   On each squared coordinate $e_i^2 \in \{0, 1\}$ ($i \in \{x, y, z\}$), which vanishes at the center and on the 4 vertices of the equatorial belt $e_i = 0$ and equals 1 on the 8 vertices of the belts $e_i = \pm 1$:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2) \;=\; 12\cdot 0 + 8\cdot 1 \;=\; 8.
        $$

    -   On each pairwise product $e_i^2 e_j^2$ ($i \ne j$), which equals 1 on the 4 vertices lying in the $(i, j)$ coordinate plane:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2 e_j^2) \;=\; 12\cdot 0 + 4\cdot 1 \;=\; 4.
        $$

    By linearity [(59)](#eq:functional-additivity), this establishes [(60)](#eq:unified-even-cubature). Comparing this with continuum Riemann integrals over the cube $[-1, 1]^3$ of volume 8:

    $$
    \begin{aligned}
     3\iiint_{[-1,1]^3} 1\,\mathrm{d}V &= 3 \times 8 \;=\; 24, \\
     3\iiint_{[-1,1]^3} x^2\,\mathrm{d}V &= 3 \times \biggl(4\int_{-1}^{1} x^2\,\mathrm{d}x\biggr) \;=\; 3 \times \frac{8}{3} \;=\; 8,
    \end{aligned}
    $$

    and noting that all odd monomials integrate to zero by [(59)](#eq:functional-central-odd)–[(59)](#eq:functional-axis-odd), we obtain [(61)](#eq:riemann-3d-exact). Finally, expanding $(\mathbf{k}\cdot e)^2 = \sum_i k_i^2 e_i^2 + 2\sum_{i<j} k_i k_j e_i e_j$ and $(\mathbf{k}\cdot e)^4$ and substituting into [(60)](#eq:unified-even-cubature) at $c_0 = 0$ yields [(62)](#eq:cuboct-isotropy-2) and [(62)](#eq:cuboct-isotropy-4). ◻

<a id="thm:main-3b"></a>
!!! note "Theorem 8 (Wronskian-Cube Rational $\pi(n)$ Brackets, Verlet-Parabola Sine Defect Law)"

    For all $Q, p, q, X, Y, x, y \in \mathbb{Z}$, the following relations hold:

    1.  **Weierstrass radius bound and Wronskian-cube rational $\pi(n)$ brackets:** on the $L^1$-diamond $|C| + |S| = Q$, the Weierstrass radius is bounded below by

        <a id="eq:parallelogram-radius-bound"></a>

        $$
        2\,R_Q(\varphi) \;=\; Q^2 + \bigl(|\mathcal{C}_Q(\varphi)| - |\mathcal{S}_Q(\varphi)|\bigr)^2 \;\ge\; Q^2, \tag{63}
        $$

        and on the Weierstrass $n$-gon with step $s = N_{\mathrm{ring}}(3)/n$, the gap between the circumscribed and inscribed rational estimators of $\pi$ equals the sum of cubes of the step Wronskian:

        <a id="eq:pi-wronskian-cube-gap"></a>

        $$
        \pi_{\mathrm{out}}(n) - \pi_{\mathrm{in}}(n) \;=\; \sum_{j=0}^{n/2-1}\frac{W_s(js)^3}{I_s(js)\,R_3(js)\,R_3((j+1)s)} \;>\; 0, \tag{64}
        $$

        with strict nested monotonicity as $n$ increases:

        <a id="eq:pi-nested-chain"></a>

        $$
        \pi_{\mathrm{in}}(8) = 2 \;<\; \pi_{\mathrm{in}}(16) = \frac{14}{5} \;<\; \pi_{\mathrm{in}}(32) = \frac{6486}{2125} \;<\; \pi_{\mathrm{out}}(32) = \frac{2209}{693} \;<\; \pi_{\mathrm{out}}(16) = \frac{10}{3} \;<\; \pi_{\mathrm{out}}(8) = 4, \tag{65}
        $$

        and the Huygens and Snellius combination at $n = 16$ evaluates to

        <a id="eq:huygens-snellius-16"></a>

        $$
        \pi_3(16) \;:=\; \frac{1}{3}\bigl(\pi_{\mathrm{in}}(16) + 2\,\pi_{\mathrm{out}}(16)\bigr) \;=\; \frac{142}{45}. \tag{66}
        $$

    2.  **Verlet-parabola rational sine defect law and 3D Euler norm-scaling:** for the Verlet parabola $P(p, q) = 2pq - p^2$, the rational sine numerator $\mathrm{Num}(p, q) = 4\,P(p, q)$ and denominator $\mathrm{Denom}(p, q) = 5q^2 - P(p, q)$ obey the identity

        <a id="eq:verlet-sine-defect"></a>

        $$
        \mathrm{Denom}(p, q) - \mathrm{Num}(p, q) \;=\; \bigl(5q^2 - (2pq - p^2)\bigr) - 4(2pq - p^2) \;=\; 5(q - p)^2 \;\ge\; 0, \tag{67}
        $$

        while every planar Weierstrass rotation across the three coordinate planes scales squared Euclidean norms via

        <a id="eq:euler-norm-scaling"></a>

        $$
        (Xx - Yy)^2 + (Yx + Xy)^2 \;=\; (X^2 + Y^2)(x^2 + y^2). \tag{68}
        $$

???+ success "Proof"

    We prove items (i) and (ii).

    Item (i). Substituting $Q = |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)|$ into the parallelogram identity gives [(63)](#eq:parallelogram-radius-bound). On each $j$-th chord of the $n$-gon with step $s$, set for brevity $R_0:= R_3(js)$, $R_1:= R_3((j+1)s)$, $I_s:= I_s(js)$, and $W_s:= W_s(js)$. Then the circumscribed tangent segment is $W_s / I_s$ and the inscribed sine chord is $(W_s I_s)/(R_0 R_1)$. Subtracting the latter from the former and substituting Brahmagupta’s step identity $R_0 R_1 - I_s^2 = W_s^2$ from Theorem [Theorem 2](#thm:main-1b) [(19)](#eq:brahmagupta-step-1) yields:

    $$
    \frac{W_s}{I_s} - \frac{W_s I_s}{R_0 R_1} \;=\; \frac{W_s(R_0 R_1 - I_s^2)}{I_s R_0 R_1} \;=\; \frac{W_s^3}{I_s R_0 R_1} \;>\; 0.
    $$

    Summing over the semicircle $j \in \{0, \dots, n/2 - 1\}$ establishes [(64)](#eq:pi-wronskian-cube-gap). Direct evaluation of the finite rational sums at $n = 8, 16, 32$ and reduction to common denominators verify the inequality chain [(65)](#eq:pi-nested-chain) and identity [(66)](#eq:huygens-snellius-16):

    $$
    \pi_3(16) \;=\; \frac{1}{3}\biggl(\frac{14}{5} + \frac{20}{3}\biggr) \;=\; \frac{1}{3}\cdot\frac{42 + 100}{15} \;=\; \frac{142}{45}.
    $$

    Item (ii). Expanding the left-hand side of [(67)](#eq:verlet-sine-defect) gives:

    $$
    5q^2 - 5(2pq - p^2) \;=\; 5(q^2 - 2pq + p^2) \;=\; 5(q - p)^2 \;\ge\; 0.
    $$

    Finally, identity [(68)](#eq:euler-norm-scaling) is the Brahmagupta–Fibonacci identity for the product of sums of two squares. ◻

## Formal Verification in Lean 4 {#sec:lean4}

The formalization of Theorems [Theorem 1](#thm:main-1)–[Theorem 8](#thm:main-3b) resides in the self-contained module in the open repository <https://github.com/AI-Guiders/scientific-papers> and comprises the following verified theorems (`0 sorryAx`, `0 Classical.choice`):

-   (Theorems [Theorem 1](#thm:main-1), [Theorem 2](#thm:main-1b), [Theorem 3](#thm:main-1c));

-   (Theorem [Theorem 4](#thm:main-34-field)(i)–(iii));

-   (Theorem [Theorem 4](#thm:main-34-field)(iv));

-   (Theorem [Theorem 4](#thm:main-34-field)(v));

-   (Theorem [Theorem 4](#thm:main-34-field)(iii), (v), Theorem [Theorem 6](#thm:main-2b)(ii), Remark [Remark 2](#rem:q-sqrt2-cuboctahedron-closure));

-   (Theorems [Theorem 5](#thm:main-2), [Theorem 6](#thm:main-2b));

-   (Theorems [Theorem 7](#thm:main-3), [Theorem 8](#thm:main-3b)).

## Литература / References {.unnumbered}

-   **\[Boole1860\]**<a id="bib:Boole1860"></a>[]{#bib:Boole1860 label="bib:Boole1860"} G. Boole, *A Treatise on the Calculus of Finite Differences*, Macmillan and Co., Cambridge–London, 1860.

-   **\[Stroud1971\]**<a id="bib:Stroud1971"></a>[]{#bib:Stroud1971 label="bib:Stroud1971"} A. H. Stroud, *Approximate Calculation of Multiple Integrals*, Prentice-Hall, Englewood Cliffs, NJ, 1971.

-   **\[Sobolev1974\]**<a id="bib:Sobolev1974"></a>[]{#bib:Sobolev1974 label="bib:Sobolev1974"} S. L. Sobolev, *Introduction to the Theory of Cubature Formulae*, Nauka, Moscow, 1974 (English transl.: *Cubature Formulas and Modern Analysis*, Gordon and Breach, 1992).

-   **\[Krause1986\]**<a id="bib:Krause1986"></a>[]{#bib:Krause1986 label="bib:Krause1986"} E. F. Krause, *Taxicab Geometry: An Adventure in Non-Euclidean Geometry*, Dover Publications, New York, 1986.

-   **\[Thompson2011\]**<a id="bib:Thompson2011"></a>[]{#bib:Thompson2011 label="bib:Thompson2011"} K. P. Thompson, “The nature of length, area, and volume in taxicab geometry,” `arXiv:1101.2922` \[math.MG\], 2011.

-   **\[Thompson2012\]**<a id="bib:Thompson2012"></a>[]{#bib:Thompson2012 label="bib:Thompson2012"} K. P. Thompson, “Taxicab calculus: Trig derivatives,” `arXiv:1205.3814v2` \[math.MG\], 2012.

-   **\[Moura2021\]**<a id="bib:Moura2021"></a>[]{#bib:Moura2021 label="bib:Moura2021"} L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625–635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders/scientific-papers>). Formal verification in Lean 4 was conducted in collaboration with AI researcher Luch (AI-Guiders). Licensed under strong reciprocal Copyleft: text and tables under Creative Commons Attribution-ShareAlike 4.0 International (`CC-BY-SA-4.0`); Lean 4 proof code under GNU General Public License v3.0 or later (`GPL-3.0-or-later`).
