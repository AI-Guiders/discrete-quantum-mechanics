# **Stage-Partition Matrix Transmissions on the Isotropic Cone: Parabolic $\mathrm{SL}_2(\mathbb{Z})$ Jordan Locks and Root-Free Integer Padé--Thue--Wronskian Compression in Lean 4**

!!! abstract "Аннотация / Abstract"

    We develop a purely algebraic, root-free matrix and Padé--Thue framework for exponential Diophantine equations $A x^m - B y^n = C$ ($m,n\ge 2$) over $\mathbb{Z}$, completely avoiding the irrational roots $\sqrt[3]{\widetilde{A}/\widetilde{B}}\in\mathbb{R}$ and analytic differential estimates of classical Thue--Siegel--Mahler proofs. We prove that every interior exponent pair $(a,b)$ defines a $2\times 2$ joint matrix $M_{a,b}$ of determinant $C$, whose cross-stage transition $\widetilde{P} = \frac{1}{C}M_{a,b}^{\mathrm{adj}}M_{a',b'}\in\mathrm{SL}_2(\mathbb{Q})$ obeys an exact rank-$1$ factorization and embeds into the isotropic discriminant cone $X^2 + Y^2 - T^2 = \frac{1}{4}(\operatorname{Tr}\widetilde{P}^2 - 4)$. Along the linear cone rulings $X^2 - T^2 = 0$ ($\operatorname{Tr}\widetilde{P} = \mp 2$), the gap factors as $C = (x^{m-a}\mp y^b)(x^a - y^b)$, and integrality $\widetilde{P}_k = I_2 \pm k N_0\in\mathrm{SL}_2(\mathbb{Z})$ ($N_0^2 = 0$) generates the parabolic Jordan lock quartet $k\in\{6,12,15,40\}$ for $(3^2-2^3=1,\ 2^5-3^3=5,\ 5^3-3^4=44,\ 2^{10}-5^4=399)$.

    We further prove the unimodular Farey--Bézout exponent matrix reconstruction, the weight-independent three-level recursive descent $C_0 - (x^k+y^j)C_1 + x^k y^j C_2 = 0$ with Hankel--Wronskian square law $C_1^2 - C_0 C_2 = A B x^{m-2k}y^{n-2j}(x^k-y^j)^2$, the non-singular Padé--Thue Wronskian tower $\det\mathcal{M}_N = -(3N+1)X Y C^{2N+1}$, the cross-floor Wronskian identity $\det\mathcal{W}_{2,3} = (U-V)^3(U^2+3UV+V^2)$ (`thm11`), and the root-free cubic Padé compression identity $U I_1 \Phi_3(a\widehat{P}_1, b\widehat{Q}_1) = a^3(U-V)^3(U+V) - (U b^3 - V a^3)\widehat{Q}_1^3$ across all $d^2=9$ residue cells in $\mathbb{Z}$ (`thm10`). All theorems (`thm6`, `thm7`, `thm10`, `thm11`) are formally verified in pure **Lean 4** core (`0 sorryAx`, `0 Classical.choice`).

    **Keywords:** exponential Diophantine equations, Pillai's equation, Padé--Thue approximation, Wronskian determinant, isotropic discriminant cone, parabolic $\mathrm{SL}_2(\mathbb{Z})$ Jordan matrices, Lean 4.

    **MSC 2020:** 11D61, 11J68, 15B36, 68V20.

## Joint Matrix Decomposition on the Isotropic Discriminant Cone and the Parabolic $\mathrm{SL}_2(\mathbb{Z})$ Jordan Lock Quartet {#sec:isotropic-cone}

<a id="thm:main-6"></a>
!!! note "Theorem 1"

    (Joint Matrix Decomposition, Isotropic Discriminant Cone Generators, Exact Generator Factorization $C = (x^{m-a}\mp y^b)(x^a-y^b)$, and the Parabolic $\mathrm{SL}_2(\mathbb{Z})$ Jordan Lock Quartet $k\in\{6,12,15,40\}$). For the exponential Diophantine equation $A x^m - B y^n = C$ ($m,n\ge 2$), the following matrix and quadric-cone decompositions hold (`thm6_pillai_skeletal_matrix_decomposition_and_parabolic_sl2_jordan_triptych`):

    1.  **Joint matrix factorization and rank-$1$ cross-stage transition identity:** every interior exponent pair $(a,b)$ ($1\le a\le m-1$, $1\le b\le n-1$) defines a $2\times 2$ joint matrix $M_{a,b} = \begin{pmatrix} A x^{m-a} & B y^{n-b} \\ y^b & x^a \end{pmatrix}$ with invariant determinant $\det M_{a,b} = C$. The normalized cross-stage transition matrix $\widetilde{P} = \frac{1}{C} M_{a,b}^{\mathrm{adj}} M_{a',b'}\in\mathrm{SL}_2(\mathbb{Q})$ ($\det\widetilde{P} = +1$, $\Delta a = a'-a$, $\Delta b = b'-b$) obeys the exact rank-$1$ factorization $$
        \widetilde{P} \;-\; \begin{pmatrix} y^{\Delta b} & 0 \\ 0 & x^{\Delta a} \end{pmatrix}
            \;=\; \frac{x^{\Delta a}y^{\Delta b}-1}{C}\,\begin{pmatrix} -x^a \\ y^b \end{pmatrix}\begin{pmatrix} A x^{m-a'} & B y^{n-b'} \end{pmatrix}.
        $$

    2.  **Isotropic discriminant cone generators, exact generator factorization, and the $\mathrm{SL}_2(\mathbb{Z})$ nilpotent Jordan lock quartet ($k\in\{6,12,15,40\}$):** in the quadric coordinates $X = (\widetilde{P}_{11}-\widetilde{P}_{22})/2$, $Y = (\widetilde{P}_{12}+\widetilde{P}_{21})/2$, $T = (\widetilde{P}_{12}-\widetilde{P}_{21})/2$, the characteristic discriminant equals $\frac{1}{4}(\operatorname{Tr}\widetilde{P}^2 - 4) = X^2 + Y^2 - T^2$. On symmetric midpoint stages ($m=a+a'$, $n=b+b'$, $A=B=1$), $Y\equiv 0$ and the linear generator (ruling) $X - T$ obeys $2C(X - T) = (x^a - y^b)^2 - (x^{a'} - y^{b'})^2$, while $y^b(x^{m-a}-y^{n-b}) + x^{m-a}(x^a-y^b) = C$ yields the exact generator factorization $C = (x^{m-a}\mp y^b)(x^a - y^b)$ along the isotropic cone $X^2 - T^2 = 0$ ($\operatorname{Tr}\widetilde{P} = \mp 2$). For coprime bases, integrality $\widetilde{P}_k\in\mathrm{SL}_2(\mathbb{Z})$ generates the four canonical Jordan locks: $$
        \begin{aligned}
              3^2 - 2^3 &= 1 = 1\times 1 &\implies k &= 6 = |\square(3)|, &\quad \widetilde{P}_{\mathrm{I}} &= \begin{pmatrix} -7 & -6 \\ 6 & 5 \end{pmatrix} \quad (6^2 = 36,\ \operatorname{Tr}=-2), \\
              2^5 - 3^3 &= 5 = 5\times 1 &\implies k &= 12 = |V(O_2)|, &\quad \widetilde{P}_{\mathrm{II}} &= \begin{pmatrix} -13 & -12 \\ 12 & 11 \end{pmatrix} \quad (12^2 = 144,\ \operatorname{Tr}=-2), \\
              5^3 - 3^4 &= 44 = 22\times 2 &\implies k &= 15 = 3\cdot 5, &\quad \widetilde{P}_{\mathrm{III}} &= \begin{pmatrix} -16 & -15 \\ 15 & 14 \end{pmatrix} \quad (30^2 = 900,\ \operatorname{Tr}=-2), \\
              2^{10} - 5^4 &= 399 = 133\times 3 &\implies k &= 40 = 4^2+5^2-1, &\quad \widetilde{P}_{\mathrm{IV}} &= \begin{pmatrix} -39 & -40 \\ 40 & 41 \end{pmatrix} \quad (2^7-2^3 = 5^3-5^1 = 120,\ \operatorname{Tr}=+2).
            \end{aligned}
        $$

## Three-Level Hankel--Wronskian Descent, the Padé--Thue Wronskian Tower, and Root-Free Cubic Compression {#sec:pade-thue}

<a id="thm:main-7"></a>
!!! note "Theorem 2"

    (Unimodular Farey--Bézout exponent matrix, three-level recursive descent, Padé--Thue gear-cascade monoid, adjacent-floor non-degeneracy $|I_{\mathcal{R}}| + |I_{\mathcal{R}\mathbin{+\!+}[r]}| \ge 1$, and bilateral Padé bracket, `thm7`). For any coprime exponent pair $\gcd(m,n)=1$ of $A x^m - B y^n = C$, the Farey--Bézout parent stages $(a,b)$ and $(a',b') = (m-a,n-b)$ form $E_{\mathrm{B\acute{e}zout}} = \begin{pmatrix} a & b \\ a' & b' \end{pmatrix}\in\mathrm{SL}_2(\mathbb{Z})$ ($a b' - a' b = +1$), reconstructing the bases via $(x^a)^{b'} = x\cdot (x^{a'})^b$ and $(y^{b'})^a = y\cdot (y^b)^{a'}$. Along any ray $(k,j)$, consecutive stage differences $C_t = A x^{m-tk} - B y^{n-tj}$ satisfy the weight-independent three-term recurrence $C_0 - (x^k+y^j)C_1 + x^k y^j C_2 = 0$ and the Hankel--Wronskian square identity $C_1^2 - C_0 C_2 = A B x^{m-2k}y^{n-2j}(x^k-y^j)^2$. Across the countable monoid $\mathbb{Z}^{<\infty}$ of $M$-floor Padé--Thue gear cascades $\mathcal{R} = [r_0,r_1,\dots,r_{M-1}]$ (`padeTowerP`, `padeTowerQ`, `padeTowerProdPlus`, `padeTowerProdMinus`), composition satisfies $P_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(C,B) = P_{\mathcal{R}_2}(P_{\mathcal{R}_1},Q_{\mathcal{R}_1})$, $Q_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(C,B) = Q_{\mathcal{R}_2}(P_{\mathcal{R}_1},Q_{\mathcal{R}_1})$, $\Pi_\pm(\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2) = \Pi_\pm(\mathcal{R}_1)\Pi_\pm(\mathcal{R}_2)$ ($\Pi_+(\mathcal{R})=\prod_{m=0}^{M-1}r_m$, $\Pi_-(\mathcal{R})=\prod_{m=0}^{M-1}(2-r_m)$), $P_{\mathcal{R}}+Q_{\mathcal{R}} = \Pi_+(\mathcal{R})(C+B)$, $P_{\mathcal{R}}-Q_{\mathcal{R}} = \Pi_-(\mathcal{R})A$ ($A = C - B$), and $Q_{\mathcal{R}}(u-v) - I_{\mathcal{R}} = -u\,\Pi_-(\mathcal{R})A$ for $I_{\mathcal{R}} := u P_{\mathcal{R}} - v Q_{\mathcal{R}}$. Moreover, between any floor $\mathcal{R}$ and the next floor $\mathcal{R}' = \mathcal{R}\mathbin{+\!+}[k+1]$ ($P_{\mathcal{R}'} = P_{\mathcal{R}} + k Q_{\mathcal{R}}$, $Q_{\mathcal{R}'} = k P_{\mathcal{R}} + Q_{\mathcal{R}}$): <a id="eq:adjacent-pade-wronskian"></a>$$
    \begin{aligned}
        I_{\mathcal{R}'} - (k+1)I_{\mathcal{R}} &= -k(u+v)\,\Pi_-(\mathcal{R})\,A, &\quad
        I_{\mathcal{R}'} + (k-1)I_{\mathcal{R}} &= k(u-v)\,\Pi_+(\mathcal{R})(C+B), \\
        Q_{\mathcal{R}'}I_{\mathcal{R}} - Q_{\mathcal{R}}I_{\mathcal{R}'} &= k\,u\,\Pi_-(\mathcal{R})\,\Pi_+(\mathcal{R})\,A(C+B), &\quad
        P_{\mathcal{R}'}Q_{\mathcal{R}} - Q_{\mathcal{R}'}P_{\mathcal{R}} &= -k\,\Pi_-(\mathcal{R})\,\Pi_+(\mathcal{R})\,A(C+B).
      \end{aligned} \tag{1}
    $$ Consequently, whenever $k(u+v)\,\Pi_-(\mathcal{R})A \ne 0$, two adjacent-floor collision residuals never vanish simultaneously: $$
    \neg\bigl(I_{\mathcal{R}} = 0 \;\land\; I_{\mathcal{R}'} = 0\bigr), \qquad
      |I_{\mathcal{R}}| + |I_{\mathcal{R}'}| \;\ge\; 1 \quad\bigl(\max(|I_{\mathcal{R}}|,|I_{\mathcal{R}'}|) \ge 1\bigr),
    $$ and opposite signs between adjacent floors ($I_{\mathcal{R}} \le 0 \le I_{\mathcal{R}'}$ or $I_{\mathcal{R}'} \le 0 \le I_{\mathcal{R}}$) trap $(u,v)$ in the bilateral integer bracket $u P_{\mathcal{R}} \le v Q_{\mathcal{R}} \land v Q_{\mathcal{R}'} \le u P_{\mathcal{R}'}$ (respectively $u P_{\mathcal{R}'} \le v Q_{\mathcal{R}'} \land v Q_{\mathcal{R}} \le u P_{\mathcal{R}}$).

<a id="thm:main-10"></a>
!!! note "Theorem 3"

    (Arbitrary-floor $9$-cell cubic Padé compression identity, closed-form cubic residual $8(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3)$, leading-term annihilation $\Pi_+(\mathcal{R})+3\Pi_-(\mathcal{R})=0$, and adjacent-floor escape, `thm10`, `thm10b`, `thm10c`). For every floor word $\mathcal{R}\in\mathbb{Z}^{<\infty}$ of the countable Padé tower ($P_{\mathcal{R}} = \texttt{padeTowerP}\;\mathcal{R}\;U\;V$, $Q_{\mathcal{R}} = \texttt{padeTowerQ}\;\mathcal{R}\;U\;V$) and all $(U,V,a,b)\in\mathbb{Z}^4$, the floor collision invariant $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$ and cubic factor $\Phi_3(x,y) = x^2 + xy + y^2$ ($\Psi_3(x,y) = x^2 - xy + y^2$) satisfy <a id="eq:root-free-cubic-compression"></a>$$
    U\,I_{\mathcal{R}}\,\Phi_3\bigl(a P_{\mathcal{R}},\,b Q_{\mathcal{R}}\bigr) \;\equiv\; a^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; \bigl(U b^3 - V a^3\bigr)\,Q_{\mathcal{R}}^3, \tag{2}
    $$ where on every floor $\mathcal{R}\in\mathbb{Z}^{<\infty}$ the cubic residual $U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3$ is divisible by $C = U - V$ ($U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3 = C(\Pi_-(\mathcal{R})U\Phi_3(P_{\mathcal{R}},Q_{\mathcal{R}}) + Q_{\mathcal{R}}^3)$), its double is divisible by $C(U+V)$ ($2(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3) = C(U+V)(\Pi_-(\mathcal{R})\Phi_3(P_{\mathcal{R}},Q_{\mathcal{R}}) + \Pi_+(\mathcal{R})\Psi_3(P_{\mathcal{R}},Q_{\mathcal{R}}))$), and its $8$-fold multiple admits the closed-form decomposition (`thm10c_pillai_arbitrary_floor_closed_cubic_residual_and_annihilation_condition`) <a id="eq:closed-form-cubic-residual-8x"></a>$$
    8\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr)
      \;=\; C(U+V)\Bigl(\Pi_+(\mathcal{R})^2\bigl(\Pi_+(\mathcal{R})+3\Pi_-(\mathcal{R})\bigr)(U+V)^2
      \;+\; \Pi_-(\mathcal{R})^2\bigl(3\Pi_+(\mathcal{R})+\Pi_-(\mathcal{R})\bigr)C^2\Bigr), \tag{3}
    $$ so on any floor $\mathcal{R}$ satisfying $\Pi_+(\mathcal{R}) + 3\Pi_-(\mathcal{R}) = 0$ (including $\mathcal{R}=[3]$, where $\Pi_+([3])=3,\ \Pi_-([3])=-1$) the leading $(U+V)^3$ term vanishes identically: $U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3 = -\Pi_-(\mathcal{R})^3 C^3(U+V)$. For any two solutions $(X,Y)$ and $(X',Y')$ in the same modulo-$3$ residue cell ($U = \widetilde{A}X^3,\ V = \widetilde{B}Y^3,\ C = U-V,\ C' = \widetilde{A}(X')^3 - \widetilde{B}(Y')^3$), setting $a = Y'X,\ b = X'Y$ yields $U b^3 - V a^3 = X^3 Y^3 C'$ and cancels $X^3 \ge 1$ identically on every floor $\mathcal{R}\in\mathbb{Z}^{<\infty}$ (`thm10b_pillai_same_cell_two_solution_collision_and_gap_law`): $$
    \widetilde{A}\,I_{\mathcal{R}}\,\Phi_3\bigl(Y'X P_{\mathcal{R}},\ X'Y Q_{\mathcal{R}}\bigr)
      \;=\; (Y')^3\,\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; C'\,Y^3\,Q_{\mathcal{R}}^3.
    $$ Consequently, on every floor $\mathcal{R}\in\mathbb{Z}^{<\infty}$ where $(Y')^3(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3) < C' Y^3 Q_{\mathcal{R}}^3$ ($\widetilde{A}\ge 1,\ a P_{\mathcal{R}}\ge 1,\ b Q_{\mathcal{R}}\ge 1$), one has $I_{\mathcal{R}} \le -1 < 0$ ($I_{\mathcal{R}}\ne 0$) and $3\widetilde{A} \le C' Y^3 Q_{\mathcal{R}}^3 - (Y')^3(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3)$; whereas if $I_{\mathcal{R}} = 0$ on floor $\mathcal{R}$, the next floor $\mathcal{R}' = \mathcal{R}\mathbin{+\!+}[k+1]$ ($k(a+b)\Pi_-(\mathcal{R})C \ne 0$) satisfies $I_{\mathcal{R}'} = -k(Y'X + X'Y)\Pi_-(\mathcal{R})C \ne 0$ ($|I_{\mathcal{R}'}|\ge 1$).

<a id="thm:main-11"></a>
!!! note "Theorem 4"

    (Cross-floor Wronskian identity between floors $k=2$ and $k=3$, `thm11`). For all $(U,V)\in\mathbb{Z}^2$, the cross-floor Wronskian between the quadratic Padé pair ($\widehat{P}_{1,2}=U+3V,\ \widehat{Q}_{1,2}=3U+V$) and the cubic Padé pair ($\widehat{P}_{1,3}=U+2V,\ \widehat{Q}_{1,3}=2U+V$) factors identically as <a id="eq:cross-floor-wronskian"></a>$$
    \det\mathcal{W}_{2,3} \;=\; \widehat{Q}_{1,2}^2\widehat{P}_{1,3}^3 - \widehat{P}_{1,2}^2\widehat{Q}_{1,3}^3 \;\equiv\; (U - V)^3\bigl(U^2 + 3UV + V^2\bigr). \tag{4}
    $$

## Formal Verification in Lean 4 {#sec:lean4}

The formalization of Theorems [Theorem 1](#thm:main-6)--[Theorem 4](#thm:main-11) (`thm6`, `thm7`, `thm10`, `thm10b_pillai_same_cell_two_solution_collision_and_gap_law`, `thm10c_pillai_arbitrary_floor_closed_cubic_residual_and_annihilation_condition`, `thm11`) resides in `PillaiDiophantine.lean` in <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 S. S. Pillai, "On the inequality $0 < a^x - b^y \le n$," *Journal of the Indian Mathematical Society* **19** (1931), 1--11. A. Thue, "Über Annäherungswerte algebraischer Zahlen," *Journal für die reine und angewandte Mathematik* **135** (1909), 284--305. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders).
