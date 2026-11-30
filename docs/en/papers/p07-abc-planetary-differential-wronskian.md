# **Integer Kinematics of Three-Shaft Planetary Differentials $A + B = C$: Bézout--Padé Wronskians, Circle-Remainder Degree Reduction, and Stereographic Weierstrass Embedding into $\mathbb{Z}_{4Q}$ in Lean 4**

!!! abstract "Аннотация / Abstract"

    We formulate any coprime additive triple $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$, with $k$-th floor decomposition $A = \widetilde{A}_k X_k^k,\ B = \widetilde{B}_k Y_k^k,\ C = \widetilde{C}_k Z_k^k$ and root weights $\widetilde{A}_k\widetilde{B}_k\widetilde{C}_k \le \operatorname{rad}(ABC)^{k-1}$) as a three-shaft planetary gear differential with orthogonal $3\mathrm{D}$ frame $\mathcal{F}_3 = (\mathbf{r},\mathbf{\omega},\mathbf{r}\times\mathbf{\omega})\in\mathbb{Z}^{3\times 3}$ ($\mathbf{r} = (a_1,b_1,c_1)\perp\mathbf{\omega} = (a_2,b_2,-c_2)$), planar gear-slip Brahmagupta law $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 = (a_1^2+b_1^2)(a_2^2+b_2^2)$, non-singular Hankel--Vandermonde moment matrix $-\det\mathcal{H}_3 = \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2 > 0$, Lagrange--Vandermonde shaft-gap projectors, and unimodular $2\times 3$ conjugate Bézout partner matrix $\mathcal{B}_{2\times 3}$ (`thm8`, `thm9`). We then prove five standalone Diophantine and geometric theorems across $\mathbb{Z}$: reverse Padé--Bézout cubic annihilation and quadratic-shaft descent $I_2$ (`thm12`); the integer Mason--Stothers--Bézout cubic Wronskian $W^* = A B^* - B A^* \equiv X^2 Y^2 Z^2$ with fourth-power determinant $-\det\mathcal{W}_{\mathrm{MS}} \equiv X^4 + Y^4 + Z^4$ (`thm13`); unconditional circle-remainder degree reduction with the full radical-shaft skeleton $R_{\mathrm{full}} = (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$ (`thm14`); cross-floor $k=2\leftrightarrow k=3$ coupling onto the 6th-degree Fermat--Selmer curve of genus $g(6)=10\ge 2$ (`thm15`); and Weierstrass stereographic embedding into a four-quadrant rotator ring $\mathbb{Z}_{4Q}$ ($\forall Q\in\mathbb{Z}$, recovering $\mathbb{Z}_{512}$ at $Q=128$) with quarter-modulus invariant $C\Delta_{\mathrm{rot},Q} - w I_{\mathrm{rot},Q} \equiv Q$ (`thm16`). All theorems are verified in `AbcPlanetaryWronskian.lean` (`0 sorryAx`, `0 Classical.choice`).

    **Keywords:** additive Diophantine triples, $abc$-triples, Mason--Stothers Wronskian, Padé--Bézout annihilation, Fermat--Selmer curves, Weierstrass stereographic homeomorphism, Lean 4.

    **MSC 2020:** 11D41, 11J86, 14H45, 68V20.

## Planetary Differential Frame $\mathcal{F}_3$, Hankel--Vandermonde Matrix $\mathcal{H}_3$, and Three-Channel Padé Matrix $\mathcal{P}_3$ {#sec:planetary-frame}

Following A. I. Mal'cev's model-theoretic terminology (*Algebraic Systems* [@Malcev1973], where the *carrier* / *носитель* is the underlying domain set of an algebraic sort), we treat the rotator system as a two-sorted algebraic structure $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$ linking the **discrete $M$-carrier** ($\mathbb{Z}_{4Q}$ with $L^1$ projections $\mathcal{C}_{4Q},\mathcal{S}_{4Q}$) and the **continuous Euclidean $T$-carrier** ($L^2$ circle $X^2+Y^2=R^2$ and continuum line $\mathbb{R}$).

<a id="thm:main-8"></a>
!!! note "Theorem 1"

    (Radical-bounded floor embedding, bordered $3\times 3$ matrix $\mathcal{M}_3$, orthogonal planetary differential frame $\mathcal{F}_3$, and Hankel--Vandermonde matrix $\mathcal{H}_3$, `thm8`). For any additive triple $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$), the bordered matrix $\mathcal{M}_3 = \begin{pmatrix} c_2 & a_2 & b_2 \\ a_1 & c_1 & 0 \\ b_1 & 0 & c_1 \end{pmatrix}$ satisfies $\det\mathcal{M}_3 = c_1(C-A-B) = 0$ and rank-$1$ adjugate idempotence $(\mathcal{M}_3^{\mathrm{adj}})^2 = (c_1^2+C)\mathcal{M}_3^{\mathrm{adj}}$. The gear-radius vector $\mathbf{r} = (a_1,b_1,c_1)$ and turn-count vector $\mathbf{\omega} = (a_2,b_2,-c_2)$ form an orthogonal frame $\mathcal{F}_3 = (\mathbf{r},\mathbf{\omega},\mathbf{r}\times\mathbf{\omega})$ with $\mathbf{r}\cdot\mathbf{\omega} = A+B-C = 0$, $\det\mathcal{F}_3 = M_{BC}^2 + M_{CA}^2 + S_{AB}^2 \equiv \|\mathbf{r}\|_2^2\|\mathbf{\omega}\|_2^2$, and planar Brahmagupta slip law $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 \equiv (a_1^2+b_1^2)(a_2^2+b_2^2)$. On floor $k=3$ ($A = \widetilde{A}X^3,\ B = \widetilde{B}Y^3,\ C = \widetilde{C}Z^3$, $S_m = \widetilde{A}X^m + \widetilde{B}Y^m - \widetilde{C}Z^m$, $S_3 = 0$), the Hankel moment matrix $\mathcal{H}_3 = \begin{pmatrix} S_0 & S_1 & S_2 \\ S_1 & S_2 & 0 \\ S_2 & 0 & S_4 \end{pmatrix}$ satisfies $-\det\mathcal{H}_3 \equiv \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2$ and the Lagrange--Vandermonde shaft-gap projectors $\widetilde{A}X(X-Y)(X-Z) \equiv S_1 YZ - S_2(Y+Z)$, $\widetilde{B}Y(Y-X)(Y-Z) \equiv S_1 ZX - S_2(Z+X)$, and $\widetilde{C}Z(Z-X)(Z-Y) \equiv S_2(X+Y) - S_1 XY$.

<a id="thm:main-9"></a>
!!! note "Theorem 2"

    (Unimodular $2\times 3$ conjugate Bézout partner matrix $\mathcal{B}_{2\times 3}$ and three-channel cubic Padé matrix $\mathcal{P}_3(A,B,C)$, `thm9`). For any $A + B = C$ and any Bézout pair $A v - B u = 1$ ($w = u + v$), the $2\times 3$ conjugate matrix $\mathcal{B}_{2\times 3} = \begin{pmatrix} A & B & C \\ u & v & w \end{pmatrix}$ has all three $2\times 2$ minors equal to $+1$ ($Av-Bu = Aw-Cu = Bw-Cv = 1$), while the three-channel cubic Padé matrix $\mathcal{P}_3(A,B,C)$ has exact null-vector $(A,B,-C)^T$ ($\mathcal{P}_3(A,B,C)(A,B,-C)^T = \mathbf{0}$) and trace $\operatorname{Tr}\mathcal{P}_3(A,B,C) = A C(A+C)$.

## Mason--Stothers Wronskian, Circle-Remainder Reduction, Genus-10 Lock, and $\mathbb{Z}_{4Q}$ Stereographic Embedding {#sec:universal-theorems}

<a id="thm:reverse-pade-thm12"></a>
!!! note "Theorem 3"

    (Reverse Padé--Bézout cubic annihilation, Stern--Brocot mediant elimination, and quadratic-shaft descent $I_2$, `thm12`). For $A = \widetilde{C}Z^3 - \widetilde{B}Y^3$, $I_0 = Yw - Zv$, and $I_1 = Yw(\widetilde{C}w^3+2\widetilde{B}v^3) - Zv(2\widetilde{C}w^3+\widetilde{B}v^3)$, <a id="eq:reverse-pade-bezout"></a>$$
    Z^3 I_1 \;+\; A\,w^3(2Zv - Yw) \;\equiv\; \widetilde{B}\,I_0^3(Yw + Zv),\qquad
      Y^3 I_1 \;+\; A\,v^3(2Yw - Zv) \;\equiv\; \widetilde{C}\,I_0^3(Yw + Zv), \tag{1}
    $$ and between the left and right Stern--Brocot parents $(v,w)$ and $(v_m,w_m) = (Y-v,Z-w)$ of the Farey mediant $(Y,Z)$ ($p = v_m w,\ q = v w_m,\ K_+ = w^3(2Zv-Yw),\ K_- = w_m^3(2Zv_m-Yw_m)$), eliminating $A$ cancels $Z^3$ identically: $I_1 K_- - I_{1m} K_+ \equiv \widetilde{B} I_0^3\bigl((vw + v_m w_m)(p+q) - (p^2+q^2)\bigr)$. Moreover, the quadratic-shaft descent invariant $I_2 := \widetilde{B}Yv^2(3Yw-Zv) - \widetilde{C}Zw^2(3Zv-Yw)$ eliminates $(v,w)$ from the right-hand side ($Z^2 I_2 + A w^2(3Zv-Yw) \equiv \widetilde{B}Y I_0^3$, $Y^2 I_2 + A v^2(3Yw-Zv) \equiv \widetilde{C}Z I_0^3$) and forms an $A$-free $2\times 2$ Wronskian system with $I_1$ of determinant $3 I_0^3$.

<a id="thm:countable-pade-tower-thm12b"></a>
!!! note "Theorem 4"

    (Countable Padé-tower cubic annihilation, $Z^3$ elimination, and adjacent-floor escape across arbitrary floors $\mathcal{R}\in\mathrm{List}\ \mathbb{Z}$, `thm12b_abc_countable_pade_tower_cubic_annihilation_and_adjacent_floor_escape`). For every floor $\mathcal{R}\in\mathrm{List}\ \mathbb{Z}$ of the countable Padé approximant tower $(P_{\mathcal{R}},Q_{\mathcal{R}}) = (\texttt{padeTowerP}\ \mathcal{R}\ U\ V,\ \texttt{padeTowerQ}\ \mathcal{R}\ U\ V)$ built over $U = \widetilde{C}Z^3$, $V = \widetilde{B}Y^3$, $A = U - V$ ($A + B = C$), and any shaft-approximant pair $(w,v)$ with $a = v Z$, $b = w Y$, $A' = \widetilde{C}w^3 - \widetilde{B}v^3$, and floor invariant $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$:

    1.  $P_{\mathcal{R}} - Q_{\mathcal{R}} = \Pi_-(\mathcal{R})\,A$, $P_{\mathcal{R}} + Q_{\mathcal{R}} = \Pi_+(\mathcal{R})\,(U + V)$, and at base floor $\mathcal{R} = [3]$, $U P_{[3]}^3 - V Q_{[3]}^3 = A^3(U + V)$;

    2.  With $u_Z = a P_{\mathcal{R}}$, $v_Y = b Q_{\mathcal{R}}$, and $\Phi_3(u_Z,v_Y) = u_Z^2 + u_Z v_Y + v_Y^2$, whenever $Z^3 \ge 1$ the factor $Z^3$ cancels identically on floor $\mathcal{R}$: <a id="eq:abc-arbitrary-floor-z3-cancel"></a>$$
        \widetilde{C}\,I_{\mathcal{R}}\,\Phi_3(u_Z, v_Y) \;=\; v^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; A'\,Y^3 Q_{\mathcal{R}}^3; \tag{2}
        $$

    3.  Across adjacent floors $\mathcal{R}$ and $\mathcal{R}' = \mathcal{R}\mathbin{++}[k+1]$, $I_{\mathcal{R}'} - (k+1)I_{\mathcal{R}} = -k(a+b)\Pi_-(\mathcal{R})A$, so whenever $k(a+b)\Pi_-(\mathcal{R})A \ne 0$, $\neg(I_{\mathcal{R}} = 0 \land I_{\mathcal{R}'} = 0)$, $|I_{\mathcal{R}}| + |I_{\mathcal{R}'}| \ge 1$, and $I_{\mathcal{R}} = 0 \implies I_{\mathcal{R}'} = -k(a+b)\Pi_-(\mathcal{R})A \ne 0$.

<a id="thm:mason-stothers-thm13"></a>
!!! note "Theorem 5"

    (Integer Mason--Stothers--Bézout cubic Wronskian and fourth-power determinant, `thm13`). For $\widetilde{A}X^3 + \widetilde{B}Y^3 = \widetilde{C}Z^3$ and $\widetilde{A}Xv_0 - \widetilde{B}Yu_0 = 1$, setting $\alpha = u_0 Z^2 + t\widetilde{A}X$, $\beta = v_0 Z^2 + t\widetilde{B}Y$, $\gamma = u_0 X^2 + v_0 Y^2 + t\widetilde{C}Z$ yields $A^*+B^*=C^*$ ($A^*=\alpha X^2,\ B^*=\beta Y^2,\ C^*=\gamma Z^2$) with shaft-square minors $(\widetilde{A}X\beta-\widetilde{B}Y\alpha,\ \widetilde{C}Z\alpha-\widetilde{A}X\gamma,\ \widetilde{C}Z\beta-\widetilde{B}Y\gamma) = (Z^2,Y^2,X^2)$ and exact Wronskian <a id="eq:ms-wronskian"></a>$$
    W^* \;:=\; A B^* - B A^* \;\equiv\; X^2 Y^2 Z^2,\qquad
      -\det\mathcal{W}_{\mathrm{MS}} \;\equiv\; X^4 + Y^4 + Z^4. \tag{3}
    $$

<a id="thm:circle-remainder-thm14"></a>
!!! note "Theorem 6"

    (Circle-remainder full-skeleton degree reduction and $3\times 3$ cubic Cramer--Bézout lock, `thm14`). With the full radical-shaft skeleton $R_{\mathrm{full}} := (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$, the volume identity $A B C \equiv R_{\mathrm{full}} W^*$ holds alongside <a id="eq:circle-remainder-rfull"></a>$$
    (\widetilde{B}Y)\,C \;+\; (\widetilde{B}^2\widetilde{C})(Y^2 Z)\,\alpha \;\equiv\; R_{\mathrm{full}}\,\beta,\qquad
      (\widetilde{A}X)\,\beta \;=\; Z^2 + (\widetilde{B}Y)\,\alpha. \tag{4}
    $$ Reducing $u_0 Z^2$ on the circle of circumference $\widetilde{A}X$ to $0\le\alpha\le\widetilde{A}X-1$ yields $(\widetilde{A}X)\beta \le Z^2 + (\widetilde{B}Y)(\widetilde{A}X-1)$ and $(\widetilde{B}Y)C \le R_{\mathrm{full}}\beta$ (implying $C \le R_{\mathrm{full}}^2$ whenever $\beta\le R_{\mathrm{full}}$ and $C \le R_{\mathrm{full}}^3$ across all positive shafts and weights). For the $3\times 3$ cubic Cramer--Bézout system $U_0 Y^3 - V_0 X^3 = 1$ and $V_1 Z^3 - U_1 Y^3 = 1$, the determinant $\Delta_{\mathrm{cube}} := \widetilde{A}U_0 V_1 + \widetilde{B}V_0 V_1 - \widetilde{C}U_1 V_0 \in [1, \widetilde{A}+\widetilde{C}]$ satisfies $\Delta_{\mathrm{cube}}(X^3, Y^3, Z^3) = \bigl(\widetilde{C}(U_0+U_1)-\widetilde{B}V_1,\ \widetilde{A}V_1+\widetilde{C}V_0,\ \widetilde{A}(U_0+U_1)+\widetilde{B}V_0\bigr)$.

<a id="thm:floor-defect-trichotomy-thm14b"></a>
!!! note "Theorem 7"

    (Lagrange--Vandermonde floor-defect trichotomy $(S_1,S_2,S_3=0)$, three-shaft minor closure $(Z^2,Y^2,X^2)$, and principal-cell bilateral Bézout brackets for $(\alpha,\beta,\gamma)$, `thm14b`, `thm14c`). For any radical-floor decomposition $A = \widetilde{A}X^3,\ B = \widetilde{B}Y^3,\ C = \widetilde{C}Z^3$ satisfying $S_3 = A + B - C = 0$, with lower-floor defects $S_1 = \widetilde{A}X + \widetilde{B}Y - \widetilde{C}Z$ and $S_2 = \widetilde{A}X^2 + \widetilde{B}Y^2 - \widetilde{C}Z^2$:

    1.  **Full-height Lagrange--Vandermonde projectors at $S_3 = 0$:** $$
        C(Z-X)(Z-Y) \;=\; Z^2\bigl(S_2(X+Y) - S_1 XY\bigr), \quad
            A(X-Y)(X-Z) \;=\; X^2\bigl(S_1 YZ - S_2(Y+Z)\bigr), \quad
            B(Y-X)(Y-Z) \;=\; Y^2\bigl(S_1 ZX - S_2(Z+X)\bigr);
        $$

    2.  **Lower-floor non-degeneracy and sign trichotomy of $(S_1,S_2)$:** whenever $\widetilde{C}\ge 1,\ X\ge 1,\ Y\ge 1,\ X<Z,\ Y<Z$, we have $S_2(X+Y) - S_1 XY = \widetilde{C}Z(Z-X)(Z-Y) \ge 1$, so $\neg(S_1=0\land S_2=0)$ and $|S_1|+|S_2|\ge 1$: (a) if $S_1 \ge 0$, then $\widetilde{C}Z \le \widetilde{A}X + \widetilde{B}Y$ and $C \le (\widetilde{A}X + \widetilde{B}Y)Z^2$; (b) if $S_2 \le 0$, then $S_1 \le -1$ and $(-S_1)XY \ge 1$; (c) if $S_1 \le -1$ and $S_2 \ge 1$, then $\widetilde{A}X + \widetilde{B}Y + 1 \le \widetilde{C}Z$ and $\widetilde{C}Z^2 + 1 \le \widetilde{A}X^2 + \widetilde{B}Y^2$;

    3.  **Three-shaft minor closure and joint principal-cell bilateral brackets ($0 \le \alpha \le \widetilde{A}X - 1$):** when $(\alpha,\beta,\gamma)$ satisfies all three shaft-square minor laws $(\widetilde{A}X)\beta - (\widetilde{B}Y)\alpha = Z^2$, $(\widetilde{A}X)\gamma - (\widetilde{C}Z)\alpha = Y^2$, $(\widetilde{C}Z)\beta - (\widetilde{B}Y)\gamma = X^2$ with $X^2\alpha + Y^2\beta = Z^2\gamma$, the three-shaft volume collapse system over $R_{\mathrm{full}} = \widetilde{A}\widetilde{B}\widetilde{C}XYZ$ reads $(\widetilde{B}Y)C + (\widetilde{B}^2\widetilde{C}Y^2 Z)\alpha = R_{\mathrm{full}}\beta$, $(\widetilde{C}Z)B + (\widetilde{B}\widetilde{C}^2 Y Z^2)\alpha = R_{\mathrm{full}}\gamma$, and $(\widetilde{B}Y)(\widetilde{C}Z)A = R_{\mathrm{full}}((\widetilde{C}Z)\beta - (\widetilde{B}Y)\gamma)$, while in the principal cell $0 \le \alpha \le \widetilde{A}X - 1$ ($\widetilde{A}X,\widetilde{B}Y,\widetilde{C}Z,Y,Z \ge 1$) one has $\beta \ge 1$, $\gamma \ge 1$, $Y^2\beta \le Z^2\gamma \le Y^2\beta + A - X^2$, and <a id="eq:bilateral-bezout-height-bracket"></a>$$
        \begin{aligned}
              Z^2 &\le (\widetilde{A}X)\beta \le Z^2 + (\widetilde{B}Y)(\widetilde{A}X - 1), &\quad
              R_{\mathrm{full}}\beta - (\widetilde{B}^2\widetilde{C}Y^2 Z)(\widetilde{A}X - 1) &\le (\widetilde{B}Y)C \le R_{\mathrm{full}}\beta, \\
              Y^2 &\le (\widetilde{A}X)\gamma \le Y^2 + (\widetilde{C}Z)(\widetilde{A}X - 1), &\quad
              R_{\mathrm{full}}\gamma - (\widetilde{B}\widetilde{C}^2 Y Z^2)(\widetilde{A}X - 1) &\le (\widetilde{C}Z)B \le R_{\mathrm{full}}\gamma.
            \end{aligned} \tag{5}
        $$

<a id="thm:genus-10-thm15"></a>
!!! note "Theorem 8"

    (Cross-floor $k=2 \leftrightarrow k=3$ coupling onto the genus-10 curve and Euler characteristic trichotomy, `thm15`). The Euler characteristic of a degree-$k$ plane curve satisfies $\chi(\mathcal{C}_k) = 2 - (k-1)(k-2) \equiv k(3-k)$ (vanishing uniquely at $k = 3$, matching the simplicial Poincaré--Heegaard decomposition $S^3 = \mathcal{C}_{13}^{(+)}\cup_{O_2(3)}\mathcal{C}_{13}^{(-)}$ with $\chi(\mathcal{C}_{13}) = +1,\ \chi(O_2(3)) = +2,\ \chi(S^3) = 0$). Coupling the spherical floor $k=2$ ($A = A_2 X_2^2,\ B = B_2 Y_2^2,\ C = C_2 Z_2^2$, $\chi=+2$) and the toroidal floor $k=3$ ($A = A_3 X_3^3,\ B = B_3 Y_3^3,\ C = C_3 Z_3^3$, $\chi=0$) via $3-2=+1$ lifts $(U_6,V_6,W_6) = (X_2 Y_3 Z_3, Y_2 X_3 Z_3, Z_2 X_3 Y_3)$ onto the 6th-degree curve of genus $g(6) = 10 \ge 2$ ($\chi(\mathcal{C}_6) = -18 < 0$): <a id="eq:genus-10-curve"></a>$$
    A_2^3 B_3^2 C_3^2\,U_6^6 \;+\; B_2^3 A_3^2 C_3^2\,V_6^6 \;=\; C_2^3 A_3^2 B_3^2\,W_6^6. \tag{6}
    $$

<a id="thm:main-12-16"></a>
!!! note "Theorem 9"

    (Weierstrass stereographic embedding into a four-quadrant rotator $\mathbb{Z}_{4Q}$, `thm16`). For any $A+B=C\in\mathbb{Z}^3$ with Bézout partner $A v - B u = 1$ ($u+v=w$), the Weierstrass lift $X_T = A^2-B^2,\ Y_T = 2AB,\ R_T = A^2+B^2$ satisfies $X_T^2+Y_T^2=R_T^2$, $R_T+Y_T=C^2$, and $(C^2+X_T,C^2-X_T)=(2CA,2CB)$, while for any quarter-modulus $Q\in\mathbb{Z}$ on the four-quadrant ring $\mathbb{Z}_{4Q}$ (recovering $\mathbb{Z}_{512}$ at $Q = 128$) and any rotator cell $\varphi_0\in\mathbb{Z}$ ($\mathcal{C}_{4Q}(\varphi_0)=Q-\varphi_0,\ \mathcal{S}_{4Q}(\varphi_0)=\varphi_0,\ I_{\mathrm{rot},Q} = B\mathcal{C}_{4Q}(\varphi_0)-A\mathcal{S}_{4Q}(\varphi_0),\ \Delta_{\mathrm{rot},Q} = \mathcal{C}_{4Q}(\varphi_0)v-\mathcal{S}_{4Q}(\varphi_0)u$), <a id="eq:quarter-ring-invariant"></a>$$
    Q\,A \;=\; C\,\mathcal{C}_{4Q}(\varphi_0) - I_{\mathrm{rot},Q},\qquad
      Q\,B \;=\; C\,\mathcal{S}_{4Q}(\varphi_0) + I_{\mathrm{rot},Q},\qquad
      C\cdot\Delta_{\mathrm{rot},Q} \;-\; w\cdot I_{\mathrm{rot},Q} \;\equiv\; Q. \tag{7}
    $$

## Formal Verification in Lean 4 {#sec:lean4}

The formalization of Theorems [Theorem 1](#thm:main-8)--[Theorem 9](#thm:main-12-16) (`thm8`, `thm9`, `thm12`, `thm12b_abc_countable_pade_tower_cubic_annihilation_and_adjacent_floor_escape`, `thm13`, `thm14`, `thm14b_abc_hankel_vandermonde_floor_defect_trichotomy_and_bilateral_bezout_bracket`, `thm14c_abc_three_shaft_minor_closure_and_joint_beta_gamma_brackets`, `thm15`, `thm16`) resides in `AbcPlanetaryWronskian.lean` in <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 A. I. Mal'cev, *Algebraic Systems*, Die Grundlehren der mathematischen Wissenschaften, vol. 192, Springer-Verlag, Berlin--Heidelberg--New York, 1973 (Russian original: *Алгебраические системы*, Nauka, Moscow, 1970). R. C. Mason, *Diophantine Equations over Function Fields*, LMS Lecture Note Series, vol. 96, Cambridge University Press, 1984. H. Darmon and A. Granville, "On the equations $z^m = F(x,y)$ and $Ax^p + By^q = Cz^r$," *Bulletin of the London Mathematical Society* **27**(6) (1995), 513--543. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders).
