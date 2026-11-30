# **Integer Kinematics of Two-Screw Planetary Gear Cascades on $\mathbb{Z}_{P}$, $\mathbb{Z}_{Q}$, and $\mathbb{Z}_{P - Q}$: Counter-Rotating Gear Splice, Willis Differential Balance, and Symmetric Group $S_b$ Stage-Permutation Squeeze in Lean 4**

!!! abstract "Аннотация / Abstract"

    We formulate the Collatz $3n+1$ problem as a discrete trajectory dynamics problem on the two-sorted algebraic carrier structure $\langle\mathcal{M},\mathcal{T}\rangle$ (in the model-theoretic sense of A. I. Mal'cev) over the natural modular rings $\mathbb{Z}_{2^a}$, $\mathbb{Z}_{3^b}$, and the Pillai gap ring $\mathbb{Z}_{C_{a,b}}$ ($C_{a,b} = 2^a - 3^b$). First, we establish two-arc trajectory composition and the $2\times 2$ Wronskian cycle chord law (`thm18`), the unimodular $\mathrm{SL}_2(\mathbb{Z})$ Catalan exponent-basis decomposition ($u = 2a - 3b \ge 1,\ v = 2b - a \ge 1$) with its sign-free positive cycle Wronskian sum (`thm19`), and the dual residual-drift tower (`thm20`). Second, viewing each odd step $3 n_k + 1 = 2^{\alpha_k} n_{k+1}$ as an orthogonal link of the planetary differential frame $\mathcal{F}_3$ with unique stationary root $n^* = 1$ at $2^{\alpha^*} = 4$ (`thm21`) and constructive Fermat infinite-descent reduction (`thm22`), we split the trajectory into two counter-rotating planetary gear cascades: a clockwise forward rotor in $\mathbb{Z}_{2^{a_1}}$ and a counter-clockwise backward rotor from the root $4\text{--}2\text{--}1$ in $\mathbb{Z}_{3^{b_2}}^\times$. We prove that the backward rotor has zero modulo-$3$ dead ends (`thm23`), splices coaxially with the forward rotor via a strictly positive pure-ternary Sikorsky determinant $3^{b_1+b_2}(n_{\mathrm{start}} - n_{\mathrm{mid}})$ (`thm24`), and exhibits automatic $2$-adic / $3$-adic gear-tooth meshing (`thm25`). Finally, from the single-step Wronskian excess identity (`thm26`), we derive the $3$-free pure-binary balance law and dual-drift conservation $D_{a,b} + \mathcal{E}_{a,b} \equiv (4^b - 3^b) n_0$ (`thm27`), the finite centered $(2,3)$-radix expansion and Plus--Minus rotor duality $S_+ + S_d \equiv 2^a - 3^b$ (`thm28`), and the double $\mathrm{SL}_2(\mathbb{Z})$ Bézout lock and unconditional $r_0 = 0$ descent for the odd cores $q_m = (n^{(m)} + 1)/2^{r_m + 1}$ (`thm29`, verified in `CollatzPlanetarySplice.lean` with `0 sorryAx` and `0 Classical.choice`).

## Equation of Motion on $\mathbb{Z}_{2^a}$, $\mathbb{Z}_{3^b}$, and $\mathbb{Z}_{2^a - 3^b}$ and Two-Arc Wronskian {#sec:two-arc-wronskian}

Throughout this paper, we follow A. I. Mal'cev [@Malcev1973] in defining a *carrier* (*nositel'*) as the underlying domain set of a sort in a two-sorted algebraic structure $\langle\mathcal{M},\mathcal{T}\rangle$. Over $a \ge 1$ binary steps of the compressed Collatz operator $T(x) = x/2$ ($x$ even), $T(x) = (3x+1)/2$ ($x$ odd) involving $b \in \{0,\dots,a\}$ odd steps at cumulative binary exponents $0 = s_0 < s_1 < \dots < s_{b-1} < s_b = a$ ($\alpha_k = s_{k+1} - s_k \ge 1$), the trajectory from $n_0 = n_{\mathrm{start}}$ to $n_b = n_{\mathrm{final}} = T^{(a)}(n_0)$ satisfies <a id="eq:collatz-equation-of-motion"></a>$$
2^a \cdot n_b \;-\; 3^b \cdot n_0 \;=\; D_{a,b}, \qquad
  D_{a,b} \;:=\; \sum_{k=0}^{b-1} 3^{b-1-k}\,2^{s_k}, \qquad
  3^b - 2^b \;\le\; D_{a,b} \;\le\; 2^{a-b}\bigl(3^b - 2^b\bigr). \tag{1}
$$

<a id="thm:two-arc-wronskian"></a>
!!! note "Theorem 1"

    (Two-arc trajectory composition and $2\times 2$ Wronskian chord law, `thm18`). Given two consecutive trajectory arcs $P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}} = D_1$ and $P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}} = D_2$ ($C_i = P_i - Q_i$, $C_{\mathrm{tot}} = P_1 P_2 - Q_1 Q_2 = Q_2 C_1 + P_1 C_2$, $D_{\mathrm{tot}} = Q_2 D_1 + P_1 D_2$), the composite displacement satisfies $(P_1 P_2)(n_{\mathrm{final}} - n_{\mathrm{start}}) + C_{\mathrm{tot}} n_{\mathrm{start}} \equiv D_{\mathrm{tot}}$. On any closed cycle ($n_{\mathrm{final}} = n_{\mathrm{start}}$), the chord displacement equals the $2\times 2$ Wronskian determinant: <a id="eq:cycle-wronskian-chord"></a>$$
    C_{\mathrm{tot}}\,n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2, \qquad
      C_{\mathrm{tot}}\,n_{\mathrm{mid}} = P_2 D_1 + Q_1 D_2, \qquad
      C_{\mathrm{tot}}\,\bigl(n_{\mathrm{mid}} - n_{\mathrm{start}}\bigr) \;\equiv\; C_2 D_1 - C_1 D_2. \tag{2}
    $$

<a id="thm:catalan-sl2-basis"></a>
!!! note "Theorem 2"

    (Unimodular $\mathrm{SL}_2(\mathbb{Z})$ Catalan exponent-basis and sign-free positive cycle Wronskian sum, `thm19`). The unimodular matrix $\mathcal{B}_{2,3} = \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$ ($\det\mathcal{B}_{2,3} = +1$) decomposes every exponent pair $(a,b)\in\mathbb{Z}^2$ uniquely into $u = 2a - 3b$ and $v = 2b - a$ ($2u + 3v = a,\ u + 2v = b$). For every contracting cycle ($\frac{3}{2} < \frac{a}{b} < 2$), both coordinates are strictly positive ($u \ge 1,\ v \ge 1$), factoring $2^a = 4^u\cdot 8^v$ and $3^b = 3^u\cdot 9^v$ and converting [(2)](#eq:cycle-wronskian-chord) between the $(4^u,3^u)$ and $(8^v,9^v)$ blocks into a sign-free sum of two strictly positive terms: <a id="eq:positive-wronskian-sum"></a>$$
    \bigl(2^a - 3^b\bigr)\cdot\bigl(n_{\mathrm{start}} - n_{\mathrm{mid}}\bigr) \;\equiv\; \underbrace{\bigl(9^v - 8^v\bigr)\,D_1}_{> 0} \;+\; \underbrace{\bigl(4^u - 3^u\bigr)\,D_2}_{> 0} \;>\; 0. \tag{3}
    $$

<a id="thm:dual-drift-tower"></a>
!!! note "Theorem 3"

    (Cyclic drift shift law in $\mathbb{Z}_{2^a - 3^b}$ and dual residual-drift transition, `thm20`). At any step $k$ along a trajectory of total powers $(2^a, 3^b)$ ($C_{\mathrm{tot}} = 2^a - 3^b$), the total drift polynomials of consecutive cyclic shifts $D_{\mathrm{tot}}^{(k)} = 3^{b-1} + 2^{\alpha_k} D_2^{(k)}$ and $D_{\mathrm{tot}}^{(k+1)} = 2^{a - \alpha_k} + 3 D_2^{(k)} = 3^{b-1} + 2^{\alpha_{k+1}} D_2^{(k+1)}$ satisfy <a id="eq:cyclic-drift-shift"></a>$$
    2^{\alpha_k}\,D_{\mathrm{tot}}^{(k+1)} \;-\; 3\,D_{\mathrm{tot}}^{(k)} \;\equiv\; 2^a - 3^b \;=\; C_{\mathrm{tot}}, \qquad
      2^{\alpha_{k+1}}\,D_2^{(k+1)} \;-\; 3\,D_2^{(k)} \;\equiv\; 2^{a - \alpha_k} \;-\; 3^{b-1}, \tag{4}
    $$ propagating divisibility $C_{\mathrm{tot}} \mid D_{\mathrm{tot}}^{(k)}$ invariantly across all $b$ cyclic shifts ($\gcd(6, C_{\mathrm{tot}}) = 1$) and enforcing $(2^a - 3^b) n_k \ge 3^{b-1} + 2^{\alpha_k}(3^{b-1} - 2^{b-1})$ at every cycle vertex $n_k$.

## Counter-Rotating Planetary Gear Splice in $\mathbb{Z}_{2^{a_1}} \times \mathbb{Z}_{3^{b_2}}^\times$ and Automatic Tooth Meshing {#sec:planetary-splice}

<a id="thm:planetary-stationary-point"></a>
!!! note "Theorem 4"

    (Unique planetary gear stationary root $n^* = 1$ and differential closure $3^b n_0 + D_{a,b} = 2^a$, `thm21`). Each odd Collatz step is an orthogonal link $\mathbf{r}_k \cdot \mathbf{\omega}_k = 3 n_k + 1 - 2^{\alpha_k} n_{k+1} = 0$ of the planetary differential frame $\mathcal{F}_3$ ($\mathbf{r}_k = (3, 1, 2^{\alpha_k})$, $\mathbf{\omega}_k = (n_k, 1, -n_{k+1})$). Its stationary equation $(2^{\alpha_k} - 3) n^* = 1$ ($n^* \ge 1$) has the unique positive integer solution $2^{\alpha^*} = 4$ ($\alpha^* = 2$) and $n^* = 1$, and a $b$-step cascade reaches $n_b = 1$ if and only if $3^b n_0 + D_{a,b} = 2^a$.

<a id="thm:fermat-descent-reduction"></a>
!!! note "Theorem 5"

    (Constructive Fermat infinite-descent reduction on arbitrary stages $(2^a, 3^b)$, `thm22`). Along any $a$-step trajectory $2^a n_b - 3^b n_0 = D_{a,b}$, the descent step satisfies $2^a(n_0 - n_b) \equiv (2^a - 3^b) n_0 - D_{a,b}$, so strict descent $n_b < n_0$ holds if and only if $(2^a - 3^b) n_0 > D_{a,b}$. By constructive well-founded induction on $\mathbb{N}$ (`collatz_global_convergence_from_local_descent`, `0 Classical.choice`), local descent for every $n_0 > 1$ constructively implies global convergence to $n^* = 1$ for every $n_0 \ge 1$.

<a id="thm:ternary-prefix-closure"></a>
!!! note "Theorem 6"

    (Dead-end-free ternary prefix decomposition in $\mathbb{Z}_{3^b}^\times$ and $2^{a+1}$ construction modulus, `thm23`). For any prefix of $b - 1$ gear steps $0 = s_0 < s_1 < \dots < s_{b-1}$ with prefix drift $D_{b-1}$ and final gear ratio $2^{\alpha_{b-1}}$ ($a = s_{b-1} + \alpha_{b-1}$), the total drift splits as $D_{a,b} = 2^{s_{b-1}} + 3 D_{b-1} \equiv 2^{s_{b-1}} \not\equiv 0 \pmod 3$ ($\gcd(D_{a,b}, 3^b) = 1$, zero modulo-$3$ dead ends), and stationary closure $3^b n_0 + D_{a,b} = 2^a$ is equivalent to $2^{s_{b-1}}(2^{\alpha_{b-1}} - 1) = 3(3^{b-1} n_0 + D_{b-1})$. Conversely, any two starting integers $n_0, n'_0$ sharing the same $b$-step gear vector with odd outputs $n_b = 2 k_b + 1,\ n'_b = 2 k'_b + 1$ are locked modulo $2^{a+1}$ by $3^b(n_0 - n'_0) = 2^{a+1}(k_b - k'_b)$.

<a id="thm:counter-rotating-splice"></a>
!!! note "Theorem 7"

    (Counter-rotating forward--backward planetary gear splice in $\mathbb{Z}_{2^{a_1}} \times \mathbb{Z}_{3^{b_2}}^\times$, `thm24`). Splitting a path from $n_{\mathrm{start}}$ to the root $n^* = 1$ at an intermediate meeting point $n_{\mathrm{mid}}$ into a clockwise forward rotor $2^{a_1} n_{\mathrm{mid}} = 3^{b_1} n_{\mathrm{start}} + D_1$ in $\mathbb{Z}_{2^{a_1}}$ and a counter-clockwise backward rotor $3^{b_2} n_{\mathrm{mid}} = 2^{a_2} - D_2$ in $\mathbb{Z}_{3^{b_2}}^\times$ decouples their modular conditions via <a id="eq:counter-rotating-splice"></a>$$
    3^{b_2}\bigl(3^{b_1} n_{\mathrm{start}} + D_1\bigr) \;=\; 2^{a_1}\bigl(2^{a_2} - D_2\bigr), \qquad
      n_{\mathrm{mid}} \;=\; v\,\bigl(3^{b_1} n_{\mathrm{start}} + D_1\bigr) \;-\; u\,\bigl(2^{a_2} - D_2\bigr) \tag{5}
    $$ ($2^{a_1} v - 3^{b_2} u = 1$), and replaces the sign-changing Pillai gap denominator $2^a - 3^b$ by the strictly positive pure-ternary Sikorsky determinant $3^{b_1 + b_2} > 0$: <a id="eq:pure-ternary-chord-law"></a>$$
    3^{b_1 + b_2}\,\bigl(n_{\mathrm{start}} - n_{\mathrm{mid}}\bigr) \;\equiv\; \det\begin{pmatrix} 2^{a_1} - 3^{b_1} & D_1 \\ 3^{b_2} & 2^{a_2} - D_2 \end{pmatrix} \;=\; \bigl(2^{a_1} - 3^{b_1}\bigr)\,\bigl(2^{a_2} - D_2\bigr) \;-\; 3^{b_2}\,D_1. \tag{6}
    $$

<a id="thm:gear-tooth-meshing"></a>
!!! note "Theorem 8"

    (Automatic $2$-adic / $3$-adic gear-tooth meshing and inductive step-peeling law, `thm25`). Writing the backward-rotor drift as $D_{\mathrm{tot}} = 3^{b-1} + 2^{\alpha_0} D_{\mathrm{rem}}$ ($a > \alpha_0 \ge 1$), the single $3$-adic closure equation $3^b n_0 + D_{\mathrm{tot}} = 2^a$ is identically equivalent to $3^{b-1}(3 n_0 + 1) = 2^{\alpha_0}(2^{a - \alpha_0} - D_{\mathrm{rem}})$. Since $2^{a - \alpha_0}$ is even and $D_{\mathrm{rem}} \equiv 3^{b-2} \equiv 1 \pmod 2$ is odd, the cofactor $2^{a - \alpha_0} - D_{\mathrm{rem}}$ is strictly odd, so the forward Collatz step automatically engages the exact gear ratio $\nu_2(3 n_0 + 1) = \alpha_0$ ($3 n_0 + 1 = 2^{\alpha_0} n_1$) and peels off the first link into $3^{b-1} n_1 + D_{\mathrm{rem}} = 2^{a - \alpha_0}$.

## Pure-Binary Dual-Drift Conservation, Plus--Minus Rotor Duality, and Odd-Core Dynamics {#sec:dual-drift-and-odd-cores}

<a id="thm:bernoulli-euler-drift-bound"></a>
!!! note "Theorem 9"

    (Single-step planetary Wronskian excess identity and $2^a$-free Bernoulli--Euler drift bound, `thm26`). For any affine planetary gear step $p_k n_{k+1} = q_{\mathrm{gear}} n_k + c_{\mathrm{tooth}}$ ($q_{\mathrm{gear}},c_{\mathrm{tooth}}\in\mathbb{Z}$) and any reference height $n_{\mathrm{ref}} \in \mathbb{Z}$, the step Wronskian cancels $q_{\mathrm{gear}}$ identically: $$
    (q_{\mathrm{gear}} n_{\mathrm{ref}} + c_{\mathrm{tooth}})\, n_k \;-\; p_k\, n_{\mathrm{ref}}\, n_{k+1} \;\equiv\; c_{\mathrm{tooth}}\,(n_k - n_{\mathrm{ref}}).
    $$ In particular, for $q_{\mathrm{gear}}=3,\ c_{\mathrm{tooth}}=1$, along any $b$-step non-descending arc ($n_k \ge n_0$ for $0 \le k < b$, so $2^a n_0^{b-1} n_b \le (3 n_0 + 1)^b$), the drift polynomial $D_{a,b}$ is bounded from above independently of $2^a$: <a id="eq:bernoulli-euler-drift-bound"></a>$$
    n_0^{b-1}\,D_{a,b} \;\le\; \bigl(3\,n_0 + 1\bigr)^b \;-\; \bigl(3\,n_0\bigr)^b, \qquad
      2^a\,n_0^{b-1}\,\bigl(n_0 - n_b\bigr) \;\ge\; 2^a\,n_0^b \;-\; \bigl(3\,n_0 + 1\bigr)^b. \tag{7}
    $$

<a id="thm:pure-binary-dual-drift"></a>
!!! note "Theorem 10"

    (Pure-binary $3$-free balance over $n^* = 1$, dual-drift conservation, and $F_{a,b}$ ceiling, `thm27`). Specializing Theorem [Theorem 9](#thm:bernoulli-euler-drift-bound) to the stationary root $n_{\mathrm{ref}} = n^* = 1$ ($3 n^* + 1 = 4 = 2^2$) eliminates the ternary base $3$ ($4 n_k - 2^{\alpha_k} n_{k+1} \equiv n_k - 1 \ge 0$) and telescopes over $b$ steps into $4^b n_0 - 2^a n_b = \mathcal{E}_{a,b} := \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}(n_k - 1) \ge 0$. Summing with $2^a n_b - 3^b n_0 = D_{a,b} > 0$ cancels $2^a n_b$ identically, yielding the path-independent dual-drift conservation law <a id="eq:dual-drift-conservation"></a>$$
    D_{a,b} \;+\; \mathcal{E}_{a,b} \;\equiv\; \bigl(4^b - 3^b\bigr)\cdot n_0, \qquad
      2^a\bigl(n_0 - n_b\bigr) \;\equiv\; \bigl(F_{a,b} - (4^b - 2^a)\bigr) n_0 \;-\; F_{a,b} \;+\; \Delta\mathcal{E}_{a,b}, \tag{8}
    $$ where $F_{a,b} = \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}$ and $\Delta\mathcal{E}_{a,b} = \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}(n_k - n_0)$, constraining $(F_{a,b} - (4^b - 2^a)) n_0 + \Delta\mathcal{E}_{a,b} \le F_{a,b}$ on any non-descending arc.

<a id="thm:plus-minus-rotor-duality"></a>
!!! note "Theorem 11"

    (Willis planetary carrier balance, centered coordinate for odd gear $q_{\mathrm{gear}}=2q_{\mathrm{half}}+1$, and Plus--Minus rotor duality $S_+ + S_d \equiv P_{\mathrm{tot}} - Q_{\mathrm{tot}}$, `thm28`). In the Theory of Machines and Mechanisms, Willis's kinematic equation for a planetary differential with sun gear teeth $z_1$, ring gear teeth $z_2$, and carrier angular velocity $\omega_H$ satisfies $z_1(\omega_1 - \omega_H) + z_2(\omega_2 - \omega_H) \equiv (z_1\omega_1 + z_2\omega_2) - (z_1+z_2)\omega_H$. In the centered coordinate $m_k = (n_k - 1)/2 \ge 0$ ($n_k = 2 m_k + 1$, shifting the root $n^* = 1$ to $m^* = 0$), any odd gear step $p_k n_{k+1} = q_{\mathrm{gear}} n_k + 1$ ($p_k = 2p_{\mathrm{half}},\ q_{\mathrm{gear}} = 2q_{\mathrm{half}}+1$) reduces to $p_k m_{k+1} - q_{\mathrm{gear}} m_k = (q_{\mathrm{half}}+1) - p_{\mathrm{half}}$, vanishing identically at the neutral stationary gear $p_{\mathrm{half}} = q_{\mathrm{half}}+1$ ($p_k = q_{\mathrm{gear}}+1 = 4$ at $q_{\mathrm{gear}}=3$). Defining the Minus-Rotor digit sum $S_d := Q_{\mathrm{tot}} m_0 - P_{\mathrm{tot}} m_b$ and the Plus-Rotor macro-sum $S_+ := P_{\mathrm{tot}}(m_b + 1) - Q_{\mathrm{tot}}(m_0 + 1)$ for any $P_{\mathrm{tot}},Q_{\mathrm{tot}}\in\mathbb{Z}$ ($P_{\mathrm{tot}}=2^a,\ Q_{\mathrm{tot}}=3^b$) yields the two-axle differential balance: <a id="eq:plus-minus-rotor-duality"></a>$$
    S_+ \;+\; S_d \;\equiv\; P_{\mathrm{tot}} - Q_{\mathrm{tot}}, \qquad
      S_+ \;-\; S_d \;\equiv\; D_{a,b}, \qquad
      \Delta_b \;:=\; m_0 - \frac{S_d}{3^b} \;=\; \frac{2^a}{3^b}\,m_b \;\ge\; 0, \tag{9}
    $$ trapping the backward radix sum $S_d/3^b \le m_0$ with $\Delta_b = 0 \iff m_b = 0$ ($n_b = 1$), and factoring out the initial trailing-ones power $m_0 + 1 = 2^{r_0} q_0$ ($S_+ = 2^{r_0} S_{+,\mathrm{red}}$) into $2^{a - r_0}(m_0 - m_b) \equiv (2^a - 3^b) q_0 - S_{+,\mathrm{red}}$.

<a id="thm:odd-core-dynamics"></a>
!!! note "Theorem 12"

    (Macro-stage double $\mathrm{SL}_2(\mathbb{Z})$ Bézout lock, core-free gap jump, Plus/Minus-Screw cascade engagement, and arbitrary-horizon stage-exponent telescoping, `thm29`). Across any multi-stage planetary cascade engaging $r_0 \ge 0$ step ratios from $n_0 + 1 = 2^{r_0 + 1} q_0$ ($m_0 = 2^{r_0} q_0 - 1$) and shifting via $2^{\beta_0} n_1 + 1 = 3^{r_0 + 1} q_0$ ($\beta_0 \ge 1$) to $n_1 + 1 = 2^{r_1 + 1} q_1$:

    1.  **Double $\mathrm{SL}_2(\mathbb{Z})$ Bézout lock and Plus/Minus-Screw cascade laws:** $2^{r_0 + 1} q_0 - n_0 = 1 = 3^{r_0 + 1} q_0 - 2^{\beta_0} n_1$, $2^{\beta_0} n_1 - n_0 = (3^{r_0 + 1} - 2^{r_0 + 1}) q_0$, and $2^{r_0 + 1 + \beta_0} n_1 - 3^{r_0 + 1} n_0 = 3^{r_0 + 1} - 2^{r_0 + 1}$, while on the Minus-Screw ($F_k(n_k - 1) = Q_k(n_0 - 1)$ with $F_k > Q_k > 0$) $F_k n_k - Q_k n_0 = F_k - Q_k$ yields strict contraction $n_k < n_0$;

    2.  **Core-free macro-stage gap jump:** $q_0$ cancels identically from $3^{r_0 + 1} m_0 - 2^{r_0 + 1 + \beta_0} m_1 \equiv 2^{r_0}(2^{\beta_0} + 1) - 3^{r_0 + 1}$;

    3.  **Shaft-core transition and single-stage contraction criterion:** $2^{\beta_0 + r_1 + 1} q_1 - 3^{r_0 + 1} q_0 = 2^{\beta_0} - 1$, so $(2^{\beta_0 + r_1 + 1} - 3^{r_0 + 1}) q_0 > 2^{\beta_0} - 1 \iff q_1 < q_0$ (always satisfied for $r_0 = 0,\ q_0 > 1$);

    4.  **Arbitrary-horizon $M$-stage exponent telescoping ($q_0 \mapsto q_1 \mapsto \dots \mapsto q_M$):** across any chain of $M$ macro-stages with cumulative binary exponent $A_M = \sum_{m=0}^{M-1}(\beta_m + r_{m+1} + 1)$ and cumulative ternary exponent $B_M = \sum_{m=0}^{M-1}(r_m + 1)$, all intermediate stage exponents $r_1,\dots,r_{M-1}$ cancel identically by telescoping: $$
        A_M - B_M \;\equiv\; \Bigl(\sum_{m=0}^{M-1}\beta_m\Bigr) + r_M - r_0, \qquad
            2 A_M - 3 B_M \;\equiv\; \sum_{m=0}^{M-1}\bigl(2\beta_m - 1 - r_m\bigr) + 2 r_M - 2 r_0,
        $$ and in the $\mathbb{Z}_{4Q}$ rotator logarithm coordinates ($128 A_M - 203 B_M \equiv 53(2 A_M - 3 B_M) - 22(2 B_M - A_M) \equiv 128(r_M - r_0) + \sum_{m=0}^{M-1}(128\beta_m - 75 R_m)$), where $\Delta u_m = 2\beta_m - 1 - r_m \ge +1$ at $r_m = 0$ and $\Delta u_m \ge 0$ at $r_m = 1$ for all $\beta_m \ge 1$.

<a id="thm:countable-multi-screw-cascade"></a>
!!! note "Theorem 13"

    (Arbitrary-length $M$-screw cascade monoid homomorphism, exclusion of the $2$-adic boundary fixed point $n_\infty = -1 \notin \mathbb{N}$, and global convergence under a countable family of contracting screw cascades, `thm29` & `collatz_global_convergence_from_local_descent`). For any two multi-screw cascades $\mathcal{L}_1,\mathcal{L}_2$ of arbitrary lengths (`multiScrewP`, `multiScrewQ`, `multiScrewC`, `multiScrewD` on $\mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$):

    1.  **$M$-screw monoid composition and Fermat descent criterion:** appending $\mathcal{L}_1\mathbin{++}\mathcal{L}_2$ satisfies $P_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = P_{\mathrm{tot}}(\mathcal{L}_1)P_{\mathrm{tot}}(\mathcal{L}_2)$, $Q_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = Q_{\mathrm{tot}}(\mathcal{L}_1)Q_{\mathrm{tot}}(\mathcal{L}_2)$, $D_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = Q_{\mathrm{tot}}(\mathcal{L}_2)D_{\mathrm{tot}}(\mathcal{L}_1) + P_{\mathrm{tot}}(\mathcal{L}_1)D_{\mathrm{tot}}(\mathcal{L}_2)$, and $C_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = P_{\mathrm{tot}}(\mathcal{L}_2)C_{\mathrm{tot}}(\mathcal{L}_1) + Q_{\mathrm{tot}}(\mathcal{L}_1)C_{\mathrm{tot}}(\mathcal{L}_2)$. Along any composite trajectory $P_{\mathrm{tot}}(\mathcal{L})n_{\mathrm{final}} - Q_{\mathrm{tot}}(\mathcal{L})n_0 = D_{\mathrm{tot}}(\mathcal{L})$ ($P_{\mathrm{tot}}(\mathcal{L}) > 0$), $P_{\mathrm{tot}}(\mathcal{L})(n_0 - n_{\mathrm{final}}) \equiv C_{\mathrm{tot}}(\mathcal{L})n_0 - D_{\mathrm{tot}}(\mathcal{L})$ and $C_{\mathrm{tot}}(\mathcal{L})n_0 > D_{\mathrm{tot}}(\mathcal{L}) \iff n_{\mathrm{final}} < n_0$. Every macro-screw $\mathcal{W}_{R,\beta} = (2^{R+\beta},3^R,3^R-2^R)$ in the countable family is generated in the `multiScrew` monoid by just two elementary gears---the odd Plus-tooth $\mathcal{G}_{\mathrm{odd}}=(2,3,1)$ (preserving $D_{\mathrm{tot}}=Q_{\mathrm{tot}}-P_{\mathrm{tot}}$ under $(2,3,1)::\mathcal{L}_1$) and the even Minus-tooth $\mathcal{G}_{\mathrm{even}}=(2,1,0)$ ($D_{\mathrm{tot}}((p_\beta,1,0)::\mathcal{L}_1)=p_\beta D_{\mathrm{tot}}(\mathcal{L}_1)$ and $D_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}[(p_\beta,1,0)])=D_{\mathrm{tot}}(\mathcal{L}_1)$)---and obeys the gear-block commutator law $$
        D_{\mathrm{tot}}\bigl(\mathcal{L}_1\mathbin{++}[(p_\beta,1,0),(P_R,Q_R,Q_R-P_R)]\mathbin{++}\mathcal{L}_2\bigr) - D_{\mathrm{tot}}\bigl(\mathcal{L}_1\mathbin{++}[(P_R,Q_R,Q_R-P_R),(p_\beta,1,0)]\mathbin{++}\mathcal{L}_2\bigr) \;\equiv\; P_{\mathrm{tot}}(\mathcal{L}_1)\cdot(p_\beta-1)(Q_R-P_R)\cdot Q_{\mathrm{tot}}(\mathcal{L}_2);
        $$

    2.  **Why a finite screw box leaves a boundary progression uncovered whereas the countable screw family partitions $\mathbb{N}_{\mathrm{odd}}$ ($n_\infty = -1 \notin \mathbb{N}$):** any finite family of screws bounded by binary exponent $R$ covers only $\sum_{r=1}^R 2^{-r} = 1 - 2^{-R} < 1$, leaving uncovered the boundary progression $n_0 = P_R q_0 - 1$ ($P_R = 2^R \ne 3^R = Q_R$) whose $2$-adic limit $n_\infty = \lim_{R\to\infty}(2^R - 1) = -1 \in \mathbb{Z}_2\setminus\mathbb{N}$ is the unique fixed point of the updraft screw $(P_R - Q_R)n_\infty = Q_R - P_R \iff n_\infty = -1 < 0$ (strictly excluded from $\mathbb{N}_{\ge 1}$: $\forall n_0 \ge 1,\ (P_R - Q_R)n_0 \ne Q_R - P_R$). By contrast, every odd natural number $n_0 \in \mathbb{N}_{\mathrm{odd}}$ has a finite $2$-adic valuation $r = \nu_2(n_0 + 1) \in \mathbb{N}_{\ge 1}$ ($n_0 + 1 = P_r q_0$) and is captured by the $(r,\beta)$-th member $\mathcal{W}_{r,\beta}$ of the **countable** screw partition $\mathbb{N}_{\mathrm{odd}} = \bigsqcup_{r=1}^\infty\bigsqcup_{\beta=1}^\infty \mathcal{W}_{r,\beta}$ ($\sum_{r,\beta\ge 1} 2^{-(r+\beta)} = 1$), satisfying $(P_r p_\beta)(n_0 - n_1) \equiv P_r\bigl((P_r p_\beta - Q_r)q_0 - (p_\beta - 1)\bigr)$ and $(P_r p_\beta - Q_r)q_0 > p_\beta - 1 \iff n_1 < n_0$;

    3.  **Odd-core seesaw law, closed-form solution of the $M$-step odd-core recurrence, and Dual-Core Drift Conservation $\mathcal{D}_{\mathrm{core}}^{(M)} + \mathcal{E}_{\mathrm{core}}^{(M)} \equiv (U_M - 3^{B_M})q_0$:** in the odd-core recurrence $(p_{\beta_m} P_{R_{m+1}}) q_{m+1} = Q_{R_m} q_m + (p_{\beta_m} - 1)$ ($p_{\beta_m} = 2^{\beta_m}\ge 2,\ P_{R_{m+1}} = 2^{R_{m+1}}\ge 2,\ Q_{R_m} = 3^{R_m},\ q_m\ge 1$), whenever $p_{\beta_m} P_{R_{m+1}} \ge Q_{R_m}$, we have $q_{m+1} < q_m + 2$ ($q_{m+1} \le q_m$ for odd cores), while $q_{m+1} \ge q_m + 2 \implies p_{\beta_m} P_{R_{m+1}} < Q_{R_m}$. Moreover, subtracting from the upper-envelope factor $u_m := Q_{R_m} + p_{\beta_m} - 1$ yields the non-negative single-step dual identity $u_m q_m - (p_{\beta_m} P_{R_{m+1}}) q_{m+1} \equiv (p_{\beta_m} - 1)(q_m - 1) \ge 0$ with factor balance $P_{R_m} p_{\beta_m} - u_m \equiv (P_{R_m} - 1)p_{\beta_m} - (Q_{R_m} - 1)$. Solving both recurrences across $M$ macro-stages ($2^{\widetilde{A}_M} q_M - 3^{B_M} q_0 = \mathcal{D}_{\mathrm{core}}^{(M)}$ and $U_M q_0 - 2^{\widetilde{A}_M} q_M = \mathcal{E}_{\mathrm{core}}^{(M)} \ge 0$, where $U_M := \prod_{m=0}^{M-1}(3^{R_m} + 2^{\beta_m} - 1)$ and $\widetilde{A}_M = A_M - R_0 + R_M$) eliminates $2^{\widetilde{A}_M} q_M$ and cancels $2^{R_0}$ from the Fermat descent equation: $$
        \mathcal{D}_{\mathrm{core}}^{(M)} + \mathcal{E}_{\mathrm{core}}^{(M)} \;\equiv\; \bigl(U_M - 3^{B_M}\bigr) q_0, \qquad
            2^{A_M - R_0}(n_0 - n_M) \;\equiv\; \bigl(2^{A_M} - 3^{B_M}\bigr) q_0 - \mathcal{D}_{\mathrm{core}}^{(M)} \;\equiv\; \bigl(2^{A_M} - U_M\bigr) q_0 + \mathcal{E}_{\mathrm{core}}^{(M)},
        $$ so the purely multiplicative inequality $2^{A_M} > U_M$ unconditionally forces $(2^{A_M} - 3^{B_M}) n_0 > D_{\mathrm{tot}}$ and $n_M < n_0$ for all $q_0 \ge 1$. Furthermore, for any closed cycle $n_M = n_0$ ($q_M = q_0 \ge 1,\ R_M = R_0$), $(2^{A_M} - 3^{B_M}) q_0 = \mathcal{D}_{\mathrm{core}}^{(M)} > 0$ and $(U_M - 2^{A_M}) q_0 = \mathcal{E}_{\mathrm{core}}^{(M)} \ge 0$ eliminate $q_0$ via $(U_M - 2^{A_M})\mathcal{D}_{\mathrm{core}}^{(M)} \equiv (2^{A_M} - 3^{B_M})\mathcal{E}_{\mathrm{core}}^{(M)}$ and trap the cycle exponents inside the multiplicative envelope gap $3^{B_M} < 2^{A_M} \le U_M$, with $2^{A_M} = U_M \iff \mathcal{E}_{\mathrm{core}}^{(M)} = 0$ ($q_0 = \dots = q_{M-1} = 1$, the trivial root $n_0 = 1$);

    4.  **Constructive global convergence under a countable contracting screw cover (`0 Classical.choice`):** whenever a countable family of multi-screw cascades $\mathcal{F}_{\mathrm{desc}} \subset (\mathbb{N}_{\ge 1}^2)^{<\infty}$ covers $\mathbb{N}_{>1}$ by assigning to every $n > 1$ a finite contracting screw word $\mathbf{w}(n)$ of length $k = M(n) \ge 1$ ($C_{\mathrm{tot}}(\mathbf{w}(n))n > D_{\mathrm{tot}}(\mathbf{w}(n))$ with $1 \le \mathrm{iter}\,k\,n < n$), constructive Fermat induction guarantees $\forall n \ge 1,\ \exists K,\ \mathrm{iter}\,K\,n = 1$.

<a id="thm:binary-gear-word-extremal-envelope"></a>
!!! note "Theorem 14"

    (Binary gear-word monoid extremal drift envelope $3^B - 2^B \le R_w \le 2^{A-B}(3^B - 2^B)$ and permutation-free cycle squeeze across $w \in \mathrm{List}\ \mathrm{Bool}$, `thm31_collatz_binary_gear_word_extremal_drift_envelope_and_cycle_squeeze`). Let $\mathcal{L}(w) := \texttt{collatzWordScrews}\ w$ map any binary gear word $w \in \mathrm{List}\ \mathrm{Bool}$ to the multi-screw cascade generated by $\texttt{true} \mapsto \mathcal{G}_{\mathrm{odd}}=(2,3,1)$ and $\texttt{false} \mapsto \mathcal{G}_{\mathrm{even}}=(2,1,0)$, with total binary denominator $P_w = P_{\mathrm{tot}}(\mathcal{L}(w)) = 2^A$, ternary numerator $Q_w = Q_{\mathrm{tot}}(\mathcal{L}(w)) = 3^B$, screw drift $R_w = D_{\mathrm{tot}}(\mathcal{L}(w))$, odd-step binary factor $P_{\mathrm{odd}}(w) = 2^B$ (`collatzWordPOdd`), and even-step binary factor $P_{\mathrm{even}}(w) = 2^{A-B}$ (`collatzWordPEven`). Then for every word $w \in \mathrm{List}\ \mathrm{Bool}$ and every $n_0 \in \mathbb{Z}$:

    1.  **Monoid factorization and ordering:** $\mathcal{L}(w_1\mathbin{++}w_2) = \mathcal{L}(w_1)\mathbin{++}\mathcal{L}(w_2)$, $P_{\mathrm{odd}}(w_1\mathbin{++}w_2) = P_{\mathrm{odd}}(w_1)P_{\mathrm{odd}}(w_2)$, $P_{\mathrm{even}}(w_1\mathbin{++}w_2) = P_{\mathrm{even}}(w_1)P_{\mathrm{even}}(w_2)$, $1 \le P_{\mathrm{odd}}(w) \le Q_w$, $1 \le P_{\mathrm{even}}(w)$, $P_{\mathrm{odd}}(w) P_{\mathrm{even}}(w) = P_w$, and $0 \le R_w$;

    2.  **Extremal drift envelope independent of internal gear permutation:** regardless of the order in which odd and even gears appear inside $w$, <a id="eq:binary-gear-word-extremal-bracket"></a>$$
        Q_w - P_{\mathrm{odd}}(w) \;\le\; R_w \;\le\; P_{\mathrm{even}}(w)\,\bigl(Q_w - P_{\mathrm{odd}}(w)\bigr) \;=\; P_{\mathrm{even}}(w)\,Q_w - P_w; \tag{10}
        $$

    3.  **Permutation-free cycle squeeze law:** on any closed cycle $(P_w - Q_w) n_0 = R_w$, <a id="eq:binary-gear-word-cycle-squeeze"></a>$$
        Q_w\,(n_0 + 1) \;\le\; P_w\,n_0 + P_{\mathrm{odd}}(w), \qquad
            P_w\,(n_0 + 1) \;\le\; Q_w\,\bigl(n_0 + P_{\mathrm{even}}(w)\bigr), \tag{11}
        $$ and in the centered coordinate $u(n_0) = 2 n_0 + 1$, $$
        P_w + Q_w - 2 P_{\mathrm{odd}}(w) \;\le\; (P_w - Q_w)\,(2 n_0 + 1) \;\le\; \bigl(2 P_{\mathrm{even}}(w) - 1\bigr)\,Q_w - P_w.
        $$ Whenever $w$ contains at least one odd gear ($P_{\mathrm{odd}}(w) < Q_w$) and $n_0 \ge 1$, we have $R_w \ge 1$ and $Q_w < P_w$ ($3^B < 2^A$); at $(P_w, Q_w, P_{\mathrm{odd}}(w), P_{\mathrm{even}}(w)) = (4, 3, 2, 2)$ ($A=2, B=1$), any odd cycle start ($n_0 \bmod 2 = 1$) is uniquely $n_0 = 1$.

<a id="thm:countable-core-stage-monoid"></a>
!!! note "Theorem 15"

    (Countable odd-core macro-stage monoid, dual-core drift conservation $D_{\mathrm{core}}(L) + E_{\mathrm{core}}(L) = (U_{\mathrm{core}}(L) - Q_{\mathrm{core}}(L))q_0$, and multiplicative cycle envelope gap across $L \in \mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$, `thm32_collatz_countable_core_stage_monoid_dual_drift_and_cycle_gap`). For any odd-core macro-stage lists $L,L_1,L_2 \in \mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$ with $P_L = P_{\mathrm{tot}}(L)$, $Q_L = Q_{\mathrm{tot}}(L)$, upper envelope $U_L = \texttt{coreStageU}\ L = \prod_{(P,Q,p)\in L}(Q+p-1)$, forward core drift $D_L = \texttt{coreStageD}\ L$, and trajectory $P_L q_f - Q_L q_0 = D_L$ with dual upper-envelope defect $E_L = U_L q_0 - P_L q_f$:

    1.  **Monoid homomorphism:** $U_{L_1\mathbin{++}L_2} = U_{L_1}U_{L_2}$ and $D_{L_1\mathbin{++}L_2} = Q_{L_2}D_{L_1} + P_{L_1}D_{L_2}$;

    2.  **Arbitrary-horizon dual-core drift conservation and Fermat descent:** $D_L + E_L = (U_L - Q_L)q_0$ and $P_L(q_0 - q_f) = (P_L - Q_L)q_0 - D_L = (P_L - U_L)q_0 + E_L$, so whenever $P_L \ge 1,\ q_0 \ge 1,\ E_L \ge 0,\ U_L < P_L$, we have $D_L < (P_L - Q_L)q_0$ and $q_f < q_0$;

    3.  **Arbitrary-horizon multiplicative cycle envelope gap ($q_f = q_0$):** on any closed odd-core cycle $q_f = q_0$, $(P_L - Q_L)q_0 = D_L$, $(U_L - P_L)q_0 = E_L$, and $(U_L - P_L)D_L = (P_L - Q_L)E_L$; whenever $q_0 \ge 1,\ D_L \ge 1,\ E_L \ge 0$, the cycle factors are trapped inside $Q_L < P_L \le U_L$ with $P_L = U_L \iff E_L = 0$;

    4.  **Boundary fixed-point reflection $n_\infty^{(-)}=-1 \leftrightarrow n_\infty^{(+)}=0 \leftrightarrow n^*=+1$, cycle max-to-min ratio $n_{\max} \le 2^{A-B}n_{\min}$, large-$n_0$ descent threshold, and $q_{\min}$-envelope collapse (`thm33`):** the lower edge $R_{\min}=3^B-2^B$ ($P_w=2^B < 3^B=Q_w$) has the unique fixed point $n_\infty^{(-)}=-1$, the pure-even edge ($Q_w=1 < P_w,\ R_w=0$) has the unique fixed point $n_\infty^{(+)}=0$, and reflecting $n_\infty^{(-)}=-1$ across $n_\infty^{(+)}=0$ gives $n^*=2\cdot 0 - (-1) = +1$; across any two elements $n_{\min},n_{\max}$ of a cycle sharing $(P_w,Q_w,P_{\mathrm{odd}},P_{\mathrm{even}})$, $(P_w-Q_w)(n_{\max}-n_{\min}) \le (P_{\mathrm{even}}-1)(Q_w-P_{\mathrm{odd}})$ and $n_{\max} \le P_{\mathrm{even}} n_{\min} = 2^{A-B}n_{\min}$; for any trajectory with $(P_w-Q_w)n_0 > P_{\mathrm{even}}(Q_w-P_{\mathrm{odd}})$, $n_f < n_0$; and on any core step $P q' = Q q + (p-1)$ with $q \ge q_{\min}$ ($p > 1$), $(q_{\min}Q+p-1)q - q_{\min}P q' = (p-1)(q-q_{\min}) \ge 0$ (vanishing iff $q = q_{\min}$);

    5.  **Orbital shift derivative, automatic parity propagation, bilateral $(q_{\min},q_{\max})$ extremum sandwich, and resonant gap $(2^A-3^B)$ elimination (`thm37`):** for any word $\mathrm{rest}\in\mathrm{List}\ \mathrm{Bool}$, $R(\texttt{false}::\mathrm{rest}) = 2 R(\mathrm{rest}\mathbin{++}[\texttt{false}])$ (even) and $2 R(\mathrm{rest}\mathbin{++}[\texttt{true}]) - 3 R(\texttt{true}::\mathrm{rest}) = 2^A - 3^B$ ($R(\texttt{true}::\mathrm{rest})$ odd), so divisibility $(2^A-3^B)\mid R_w$ propagates across all cyclic shifts with automatic parity matching; on every core step with $q_{\min}\le q\le q_{\max}$, both $(q_{\min}Q+p-1)q - q_{\min}P q' = (p-1)(q-q_{\min}) \ge 0$ and $q_{\max}P q' - (q_{\max}Q+p-1)q = (p-1)(q_{\max}-q) \ge 0$ hold simultaneously (summing to $(p-1)(q_{\max}-q_{\min})$); and at the cycle minimum $n_{\min}$, $3^B-2^B \le (2^A-3^B)n_{\min}$ eliminates $(2^A-3^B)$ against any upper multiplicative bound $((2^A-3^B)n_{\min})n_{\min}^{B-1} \le \mathcal{M}_{\mathrm{bound}}$ to give $(3^B-2^B)n_{\min}^{B-1} \le \mathcal{M}_{\mathrm{bound}}$.

## Formal Verification in Lean 4

Theorems [Theorem 1](#thm:two-arc-wronskian)--[Theorem 15](#thm:countable-core-stage-monoid) (`thm18`--`thm29`, `thm31_collatz_binary_gear_word_extremal_drift_envelope_and_cycle_squeeze`, `thm32_collatz_countable_core_stage_monoid_dual_drift_and_cycle_gap`, `thm33_collatz_boundary_fixed_point_reflection_cycle_ratio_and_qmin_collapse`, `thm37_collatz_resonant_gap_elimination_orbital_shift_and_qmin_qmax_sandwich`, and `collatz_global_convergence_from_local_descent`) are formally verified in the standalone module `CollatzPlanetarySplice.lean` at <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 A. I. Mal'cev, *Algebraic Systems*, Die Grundlehren der mathematischen Wissenschaften, vol. 192, Springer-Verlag, 1973 (Russian original: Nauka, Moscow, 1970). D. A. Karataev, "Cuboctahedral Rotator Calculus: Discrete Euler Exponential on $\mathbb{Z}_{512}$, Universal Constant Wronskian, and Closed-Form Quadrature on the Cuboctahedron $O_2(3)$ in Lean 4," <https://github.com/AI-Guiders/scientific-papers>, 2026. J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders).
