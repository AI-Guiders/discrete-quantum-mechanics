# Указатель формул

Полный указатель всех **38** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Дискретный ротатор на $\mathbb{Z}_{4Q}$, матричная алгебра над $\mathbb{Q}(i,\sqrt{d-1})$ и анализ без делений](ch02.md)

**[(1)](ch02.md#eq:math-rotator-quarter-shift)** · §2.1 — *Характер Эйлера на алмазе $L^1$, постоянный вронскиан и параметризация Вейерштрасса* · `eq:math-rotator-quarter-shift`

$$
\mathbf{u}_Q(\varphi + Q) \;=\; J\,\mathbf{u}_Q(\varphi) \;=\; \begin{pmatrix} -\mathcal{S}_Q(\varphi) \\ +\mathcal{C}_Q(\varphi) \end{pmatrix}, \qquad
  J \;=\; \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J^2 \;=\; -I_2. \tag{1}
$$

---

**[(2)](ch02.md#eq:math-const-wronskian)** · §2.1 — *Характер Эйлера на алмазе $L^1$, постоянный вронскиан и параметризация Вейерштрасса* · `eq:math-const-wronskian, eq:math-newton-leibniz`

$$
\begin{aligned}
    \mathcal{W}_Q(\varphi) &:= \det\bigl[\mathbf{u}_Q(\varphi),\; \mathbf{u}_Q(\varphi+1)\bigr] \;=\; \mathbf{u}_Q(\varphi)^{\mathsf{T}} J^{\mathsf{T}} \Delta\mathbf{u}_Q(\varphi) \;\equiv\; Q, \\
    \sum_{k=0}^{N-1} \bigl(F(a + k + 1) - F(a + k)\bigr) &\equiv F(a + N) - F(a). \end{aligned} \tag{2}
$$

*где:*

- $Q_\square$ — четверть-период фазового кольца `[1, шаг фазы]`

- $\mathbb{Z}_{4Q}$ — циклическое фазовое кольцо диаметра $4Q$ `[1, состояний]`

- $N$ — число шагов суммирования `[1, шагов]`

---

**[(3)](ch02.md#eq:math-weierstrass-circle)** · §2.1 — *Характер Эйлера на алмазе $L^1$, постоянный вронскиан и параметризация Вейерштрасса* · `eq:math-weierstrass-circle, eq:math-no-zero-divisors`

$$
\begin{aligned}
    X_T^2 + Y_T^2 &= (\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 + (2\mathcal{C}_Q\mathcal{S}_Q)^2 \;\equiv\; (\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 \;=\; R_T^2, \\
    2\,R_T &= 2\,\|\mathbf{u}_Q\|_2^2 \;\equiv\; (\mathcal{C}_Q + \mathcal{S}_Q)^2 + (\mathcal{C}_Q - \mathcal{S}_Q)^2 \;\ge\; Q^2 \;\ge\; 1. \end{aligned} \tag{3}
$$

---

**[(4)](ch02.md#eq:math-gauss-inv)** · §2.1 — *Характер Эйлера на алмазе $L^1$, постоянный вронскиан и параметризация Вейерштрасса* · `eq:math-gauss-inv`

$$
[L_z : D]^{-1} \;=\; \bigl[D\,\operatorname{adj}(L_z) \;:\; \det(L_z)\bigr], \qquad
    \operatorname{adj}\begin{pmatrix} a & m b \\ b & a \end{pmatrix} \;=\; \begin{pmatrix} a & -m b \\ -b & a \end{pmatrix}, \qquad
    \det(L_{a+b\sqrt{m}}) \;=\; a^2 - m b^2, \tag{4}
$$

---

**[(5)](ch02.md#eq:math-quad-inv)** · §2.1 — *Характер Эйлера на алмазе $L^1$, постоянный вронскиан и параметризация Вейерштрасса* · `eq:math-quad-inv`

$$
\operatorname{gaussFieldInv}(X, Y, R) \;:=\; \bigl(R X,\; -R Y,\; X^2 + Y^2\bigr), \qquad
    \operatorname{quadFieldInv}_m(a, b, D) \;:=\; \bigl(D a,\; -D b,\; a^2 - m b^2\bigr), \tag{5}
$$

---

**[(6)](ch02.md#eq:math-quot-numer-tower)** · §2.2 — *Башня производных частного, многомерная кубатура Симпсона и когомологии де Рама* · `eq:math-quot-numer-tower, eq:math-quot-denom-tower`

$$
\begin{aligned}
    N_0(x) &:= f(x), \qquad
    N_{n+1}(x) \;:=\; N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \\
    G_n(x) &:= \prod_{j=0}^n g(x+j) \end{aligned} \tag{6}
$$

---

**[(7)](ch02.md#eq:math-simpson-weights-d)** · §2.2 — *Башня производных частного, многомерная кубатура Симпсона и когомологии де Рама* · `eq:math-simpson-weights-d`

$$
\bigl(|Z_{-1}(d)|,\; |Z_0(d)| + w_0(d),\; |Z_{+1}(d)|\bigr) \;\equiv\; 2(d-1)\times(1,\; 4,\; 1), \tag{7}
$$

---

**[(8)](ch02.md#eq:math-atan-acot-l1)** · §2.3 — *Биекция полярных и декартовых координат и гиперболическая параметризация* · `eq:math-atan-acot-l1`

$$
M \;=\; \frac{\|\mathbf{x}\|_1}{Q}, \qquad
    \operatorname{atan}_{L^1}(Y, X) \;:=\; \frac{Q\,Y}{\|\mathbf{x}\|_1} \;\equiv\; \varphi, \qquad
    \operatorname{acot}_{L^1}(X, Y) \;:=\; \frac{Q\,X}{\|\mathbf{x}\|_1} \;\equiv\; Q - \varphi. \tag{8}
$$

---

**[(9)](ch02.md#eq:math-gudermann-hyperbolic-triple)** · §2.3 — *Биекция полярных и декартовых координат и гиперболическая параметризация* · `eq:math-gudermann-hyperbolic-triple`

$$
\mathcal{Ch}_Q(\varphi) \;:=\; \mathcal{C}_Q(\varphi)^2 + \mathcal{S}_Q(\varphi)^2, \qquad
    \mathcal{Sh}_Q(\varphi) \;:=\; 2\,\mathcal{C}_Q(\varphi)\,\mathcal{S}_Q(\varphi), \qquad
    D_{\mathrm{hyp}}(\varphi) \;:=\; \mathcal{C}_Q(\varphi)^2 - \mathcal{S}_Q(\varphi)^2, \tag{9}
$$

---

**[(10)](ch02.md#eq:math-minkowski-hyperbola-id)** · §2.3 — *Биекция полярных и декартовых координат и гиперболическая параметризация* · `eq:math-minkowski-hyperbola-id, eq:math-hyperbolic-lightcone-const`

$$
\begin{aligned}
    \mathcal{Ch}_Q(\varphi)^2 - \mathcal{Sh}_Q(\varphi)^2 &\equiv D_{\mathrm{hyp}}(\varphi)^2, \\
    \mathcal{Ch}_Q(\varphi) + \bigl|\mathcal{Sh}_Q(\varphi)\bigr| &\equiv \bigl(|\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)|\bigr)^2 \;\equiv\; Q^2. \end{aligned} \tag{10}
$$

---

**[(11)](ch02.md#eq:math-invhyp-factorization)** · §2.3 — *Биекция полярных и декартовых координат и гиперболическая параметризация* · `eq:math-invhyp-factorization`

$$
\mathcal{Ch}_Q(\varphi) + \mathcal{Sh}_Q(\varphi) - D_{\mathrm{hyp}}(\varphi) \;\equiv\; 2\,\mathcal{S}_Q(\varphi)\,\bigl(\mathcal{C}_Q(\varphi) + \mathcal{S}_Q(\varphi)\bigr), \tag{11}
$$

---

**[(12)](ch02.md#eq:math-invhyp-exact)** · §2.3 — *Биекция полярных и декартовых координат и гиперболическая параметризация* · `eq:math-invhyp-exact`

$$
\operatorname{invHyp}_Q\bigl(\mathcal{Ch}_Q(\varphi),\, \mathcal{Sh}_Q(\varphi),\, D_{\mathrm{hyp}}(\varphi)\bigr) \;:=\; \frac{\mathcal{Ch}_Q(\varphi) + \mathcal{Sh}_Q(\varphi) - D_{\mathrm{hyp}}(\varphi)}{2\,Q} \;\equiv\; \varphi, \tag{12}
$$

---

**[(13)](ch02.md#eq:math-fresnel-four-shells-zero)** · §2.4 — *Квадратичные суммы Гаусса на кольце $\mathbb{Z}_{4Q}$ и интегралы Френеля на полях $\mathbb{R}$ и $\mathbb{C}$* · `eq:math-fresnel-four-shells-zero`

$$
\varphi(b, k)^2 - K_P(b) \;\equiv\; \Phi_{\mathrm{half}}(b)\,k(k+1), \tag{13}
$$

---

**[(14)](ch02.md#eq:math-discrete-fresnel-even)** · §2.4 — *Квадратичные суммы Гаусса на кольце $\mathbb{Z}_{4Q}$ и интегралы Френеля на полях $\mathbb{R}$ и $\mathbb{C}$* · `eq:math-discrete-fresnel-even, eq:math-discrete-fresnel-odd, eq:math-discrete-fresnel-symmetry`

$$
\begin{aligned}
    \varphi(b, 2m)^2 &\equiv K_P(b) + N_{\mathrm{ring}}(b)\,m(2m+1), \\
    \varphi(b, 2m+1)^2 &\equiv K_P(b) + N_{\mathrm{ring}}(b)\,(m+1)(2m+1), \\
    \mathcal{C}_{\mathrm{Fresnel}}(b) &= \mathcal{S}_{\mathrm{Fresnel}}(b) \;:=\; (4b)\,K_P(b) \;=\; 4\,b^3 \qquad \bigl(\text{при } b = 8:\; 32 \times 64 = 2\,048\bigr). \end{aligned} \tag{14}
$$

---

**[(15)](ch02.md#eq:math-fresnel-halfperiod-norm)** · §2.4 — *Квадратичные суммы Гаусса на кольце $\mathbb{Z}_{4Q}$ и интегралы Френеля на полях $\mathbb{R}$ и $\mathbb{C}$* · `eq:math-fresnel-halfperiod-norm, eq:math-fresnel-plancherel-norm`

$$
\begin{aligned}
    \mathcal{C}_{\mathrm{Fresnel}}(b)^2 \;=\; \mathcal{S}_{\mathrm{Fresnel}}(b)^2 &\equiv \Phi_{\mathrm{half}}(b)\,Q(b)^2 \;=\; \frac{N_{\mathrm{ring}}(b)}{2}\,Q(b)^2 \;=\; 16\,b^6, \\
    \|\mathbf{I}_{\mathrm{Fresnel}}(b)\|_2^2 = \mathcal{C}_{\mathrm{Fresnel}}(b)^2 + \mathcal{S}_{\mathrm{Fresnel}}(b)^2 &\equiv N_{\mathrm{ring}}(b)\,Q(b)^2 \;=\; 32\,b^6. \end{aligned} \tag{15}
$$

---

**[(16)](ch02.md#eq:math-fresnel-pi-over-8)** · §2.4 — *Квадратичные суммы Гаусса на кольце $\mathbb{Z}_{4Q}$ и интегралы Френеля на полях $\mathbb{R}$ и $\mathbb{C}$* · `eq:math-fresnel-pi-over-8`

$$
\left(\frac{\mathcal{C}_{\mathrm{Fresnel}}(b)}{4\,Q(b)}\,\Delta t\right)^2
    \;=\; \frac{N_{\mathrm{ring}}(b)}{16}\cdot\frac{2\pi}{N_{\mathrm{ring}}(b)}
    \;\equiv\; \frac{\pi}{8}
    \quad\Longrightarrow\quad
    \int_0^\infty \cos(x^2)\,\mathrm{d}x \;=\; \int_0^\infty \sin(x^2)\,\mathrm{d}x \;=\; \sqrt{\frac{\pi}{8}} \;=\; \frac{1}{2}\sqrt{\frac{\pi}{2}}, \tag{16}
$$

---

## [Матричная группа $\mathrm{SL}_2(\mathbb{Z})$, спектральное разложение башни аппроксимантов Паде и кубическое сжатие](ch03.md)

**[(17)](ch03.md#eq:math-stage-matrix)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-stage-matrix`

$$
M_{a,b} \;=\; \begin{pmatrix} A\,x^{m-a} & B\,y^{n-b} \\ y^b & x^a \end{pmatrix} \in M_2(\mathbb{Z}),
  \qquad \det M_{a,b} \;=\; A\,x^m - B\,y^n \;=\; C \tag{17}
$$

---

**[(18)](ch03.md#eq:math-sl2-isotropic-cone)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-sl2-isotropic-cone`

$$
\frac{1}{4}\Bigl((\operatorname{Tr}\widetilde{P})^2 - 4\Bigr) \;=\; X^2 + Y^2 - T^2, \tag{18}
$$

---

**[(19)](ch03.md#eq:math-pade-monoid-p)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-pade-monoid-p, eq:math-pade-monoid-q`

$$
\begin{aligned}
    T_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2} &= T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}, \\
    \begin{pmatrix} P_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(U, V) \\ Q_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(U, V) \end{pmatrix} &= T_{\mathcal{R}_2}\begin{pmatrix} P_{\mathcal{R}_1}(U, V) \\ Q_{\mathcal{R}_1}(U, V) \end{pmatrix}. \end{aligned} \tag{19}
$$

---

**[(20)](ch03.md#eq:math-pade-sum-factor)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-pade-sum-factor, eq:math-pade-diff-factor`

$$
\begin{aligned}
    \mathbf{e}_+^{\mathsf{T}} \begin{pmatrix} P_{\mathcal{R}} \\ Q_{\mathcal{R}} \end{pmatrix} = P_{\mathcal{R}}(U, V) + Q_{\mathcal{R}}(U, V) &\equiv \Pi_+(\mathcal{R})\,(U + V), \\
    \mathbf{e}_-^{\mathsf{T}} \begin{pmatrix} P_{\mathcal{R}} \\ Q_{\mathcal{R}} \end{pmatrix} = P_{\mathcal{R}}(U, V) - Q_{\mathcal{R}}(U, V) &\equiv \Pi_-(\mathcal{R})\,(U - V) \;=\; \Pi_-(\mathcal{R})\,C. \end{aligned} \tag{20}
$$

---

**[(21)](ch03.md#eq:math-arbitrary-floor-cubic-pade)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-arbitrary-floor-cubic-pade, eq:math-arbitrary-floor-x3-cancel, eq:math-base-floor3-collapse, eq:math-cross-floor-wronskian23`

$$
\begin{aligned}
    U\,I_{\mathcal{R}}\,\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) &\equiv a^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) - (U b^3 - V a^3)\,Q_{\mathcal{R}}^3, \\
    \widetilde{A}\,I_{\mathcal{R}}\,\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) &\equiv Y'^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) - C'\,Y^3\,Q_{\mathcal{R}}^3 \qquad (X^3 \ge 1), \\
    U P_{[3]}^3 - V Q_{[3]}^3 &\equiv C^3\,(U + V), \\
    \det\mathcal{W}_{2,3}(U, V) &:= \widehat{P}_1\widehat{Q}_2 - \widehat{Q}_1\widehat{P}_2 \;\equiv\; (U - V)^3\bigl(U^2 + 3UV + V^2\bigr). \end{aligned} \tag{21}
$$

---

**[(22)](ch03.md#eq:math-adjacent-floor-escape)** · §3.1 — *Матричное представление ступеней, изотропный конус и жордановы матрицы в $\mathrm{SL}_2(\mathbb{Z})$* · `eq:math-adjacent-floor-escape`

$$
I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)\,I_{\mathcal{R}} \;\equiv\; -k_{\mathrm{shift}}\,(a + b)\,\Pi_-(\mathcal{R})\,C, \tag{22}
$$

---

## [Трёхшахтные планетарные дифференциалы, теорема Мейсона–Стотерса и интерполяция Лагранжа](ch04.md)

**[(23)](ch04.md#eq:math-frame-f3-lagrange)** · §4.1 — *Ортогональный репер дифференциала $\mathcal{F}_3$, матрица Ганкеля $\mathcal{H}_3$ и теорема Мейсона–Стотерса* · `eq:math-frame-f3-lagrange, eq:math-brahmagupta-shafts, eq:math-hankel-vandermonde-det`

$$
\begin{aligned}
    M_{BC}^2 + M_{CA}^2 + S_{AB}^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 &\equiv \|\mathbf{r}\|_2^2\,\|\boldsymbol{\omega}\|_2^2, \\
    (A + B)^2 + S_{AB}^2 &\equiv (A - B)^2 + M_{AB}^2 \;=\; (a_1^2 + b_1^2)(a_2^2 + b_2^2), \\
    -\det\mathcal{H}_3 = -\det(V^{\mathsf{T}} D V) &\equiv \widetilde{A}\widetilde{B}\widetilde{C}\,(\det V)^2 \;=\; \widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2. \end{aligned} \tag{23}
$$

*где:*

- $\mathcal{F}_3$ — ортогональный трёхмерный репер планетарного дифференциала `[1, безразм.]`

- $\mathcal{H}_3$ — матрица моментов Ганкеля третьего порядка `[1, безразм.]`

- $M_3(\mathbb{Z})$ — кольцо целочисленных матриц третьего порядка `[1, безразм.]`

---

**[(24)](ch04.md#eq:math-ms-minor-z2)** · §4.1 — *Ортогональный репер дифференциала $\mathcal{F}_3$, матрица Ганкеля $\mathcal{H}_3$ и теорема Мейсона–Стотерса* · `eq:math-ms-minor-z2, eq:math-ms-cubic-wronskian, eq:math-volume-wronskian-equiv, eq:math-ms-fourth-power-det`

$$
\begin{aligned}
    w_x\,\beta(t) - w_y\,\alpha(t) &\equiv d_{\mathrm{Bez}}\,Z^2, \\
    W^*(t) := A\,B^*(t) - B\,A^*(t) &\equiv d_{\mathrm{Bez}}\,(X^2 Y^2 Z^2), \\
    d_{\mathrm{Bez}}\,(A B C) &\equiv R_{\mathrm{full}}\,W^*(t), \\
    -\det\mathcal{W}_{\mathrm{MS}} &\equiv d_{\mathrm{Bez}}\,\bigl(X^4 + Y^4 + Z^4\bigr) + \bigl(Y^2 u_0 - X^2 v_0\bigr)\,S_3. \end{aligned} \tag{24}
$$

---

**[(25)](ch04.md#eq:math-vandermonde-proj-c)** · §4.1 — *Ортогональный репер дифференциала $\mathcal{F}_3$, матрица Ганкеля $\mathcal{H}_3$ и теорема Мейсона–Стотерса* · `eq:math-vandermonde-proj-c, eq:math-vandermonde-proj-a, eq:math-vandermonde-proj-b, eq:math-three-shaft-collapse-c, eq:math-three-shaft-collapse-b, eq:math-three-shaft-collapse-a`

$$
\begin{aligned}
    C\,(Z - X)(Z - Y) &\equiv Z^2\,\bigl(S_2(X + Y) - S_1 X Y - S_3\bigr), \\
    A\,(X - Y)(X - Z) &\equiv X^2\,\bigl(S_1 Y Z - S_2(Y + Z) + S_3\bigr), \\
    B\,(Y - X)(Y - Z) &\equiv Y^2\,\bigl(S_1 Z X - S_2(Z + X) + S_3\bigr), \\
    w_y\,C + (\widetilde{B}^2\widetilde{C})(Y^2 Z)\,\alpha - R_{\mathrm{full}}\,\beta &\equiv (\widetilde{B}\widetilde{C}Y Z)\,d_{\mathrm{Min},Z}, \\
    w_z\,B + (\widetilde{B}\widetilde{C}^2)(Y Z^2)\,\alpha - R_{\mathrm{full}}\,\gamma &\equiv (\widetilde{B}\widetilde{C}Y Z)\,d_{\mathrm{Min},Y}, \\
    w_y w_z\,A - R_{\mathrm{full}}(w_z\beta - w_y\gamma) &\equiv R_{\mathrm{full}}\,d_{\mathrm{Min},X}. \end{aligned} \tag{25}
$$

---

**[(26)](ch04.md#eq:math-rotator-ab-split)** · §4.1 — *Ортогональный репер дифференциала $\mathcal{F}_3$, матрица Ганкеля $\mathcal{H}_3$ и теорема Мейсона–Стотерса* · `eq:math-rotator-ab-split, eq:math-rotator-bezout-det`

$$
\begin{aligned}
    Q\,\mathcal{A} &\equiv \mathcal{C}\,\mathcal{C}_{\mathrm{rot}} - I_{\mathrm{rot}}, \qquad
    Q\,\mathcal{B} \;\equiv\; \mathcal{C}\,\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}, \\
    \mathcal{C}\,\Delta_{\mathrm{rot}} - (u + v)\,I_{\mathrm{rot}} &\equiv g\,Q, \end{aligned} \tag{26}
$$

---

## [Матричная алгебра многовинтовых каскадов, суперпозиция встречных волн и построение полей $\mathbb{R}$ и $\mathbb{C}$](ch05.md)

**[(27)](ch05.md#eq:math-multiscrew-d-rec)** · §5.1 — *Верхнетреугольные матрицы многовинтовых каскадов и перестановочная вилка дрейфа* · `eq:math-multiscrew-d-rec`

$$
M_{(P,Q,D)} \;=\; \begin{pmatrix} P & D \\ 0 & Q \end{pmatrix} \in M_2(\mathbb{Z}), \qquad
  M_L \;=\; M_{(P_M,Q_M,D_M)}\cdots M_{(P_1,Q_1,D_1)} \;=\; \begin{pmatrix} P_{\mathrm{tot}}(L) & D_{\mathrm{tot}}(L) \\ 0 & Q_{\mathrm{tot}}(L) \end{pmatrix}, \tag{27}
$$

---

**[(28)](ch05.md#eq:math-multiscrew-pq-hom)** · §5.1 — *Верхнетреугольные матрицы многовинтовых каскадов и перестановочная вилка дрейфа* · `eq:math-multiscrew-pq-hom, eq:math-multiscrew-d-hom, eq:math-multiscrew-c-hom`

$$
\begin{aligned}
    P_{\mathrm{tot}}(L_1 \mathbin{+\!+} L_2) &= P_{\mathrm{tot}}(L_1)\,P_{\mathrm{tot}}(L_2), \qquad
    Q_{\mathrm{tot}}(L_1 \mathbin{+\!+} L_2) \;=\; Q_{\mathrm{tot}}(L_1)\,Q_{\mathrm{tot}}(L_2), \\
    D_{\mathrm{tot}}(L_1 \mathbin{+\!+} L_2) &= Q_{\mathrm{tot}}(L_2)\,D_{\mathrm{tot}}(L_1) + P_{\mathrm{tot}}(L_1)\,D_{\mathrm{tot}}(L_2), \\
    C_{\mathrm{tot}}(L_1 \mathbin{+\!+} L_2) &= P_{\mathrm{tot}}(L_2)\,C_{\mathrm{tot}}(L_1) + Q_{\mathrm{tot}}(L_1)\,C_{\mathrm{tot}}(L_2), \end{aligned} \tag{28}
$$

---

**[(29)](ch05.md#eq:math-binary-word-extremal-envelope)** · §5.1 — *Верхнетреугольные матрицы многовинтовых каскадов и перестановочная вилка дрейфа* · `eq:math-binary-word-extremal-envelope`

$$
Q_w - P_{\mathrm{odd}} \;\le\; R_w \;\le\; P_{\mathrm{even}}\,(Q_w - P_{\mathrm{odd}}) \;=\; P_{\mathrm{even}} Q_w - P_w, \tag{29}
$$

---

**[(30)](ch05.md#eq:math-swap-variational-derivative)** · §5.1 — *Верхнетреугольные матрицы многовинтовых каскадов и перестановочная вилка дрейфа* · `eq:math-swap-variational-derivative`

$$
R_{w_1 \mathbin{+\!+} [0, 1] \mathbin{+\!+} w_2} - R_{w_1 \mathbin{+\!+} [1, 0] \mathbin{+\!+} w_2}
    \;\equiv\;
    P_{\mathrm{tot}}(L(w_1))\,Q_{\mathrm{tot}}(L(w_2)) \;\ge\; 1. \tag{30}
$$

---

**[(31)](ch05.md#eq:math-dual-core-drift-conservation)** · §5.1 — *Верхнетреугольные матрицы многовинтовых каскадов и перестановочная вилка дрейфа* · `eq:math-dual-core-drift-conservation`

$$
D_L + E_L \;\equiv\; (U_L - Q_L)\,q_0, \tag{31}
$$

---

**[(32)](ch05.md#eq:math-vec-ocean-sum)** · §5.2 — *Евклидово скалярное произведение встречных волн, тройная дихотомия каскада и независимость моделей* · `eq:math-vec-ocean-sum, eq:math-vec-ocean-diff`

$$
\begin{aligned}
    U_{\mathrm{vec}}(\delta) + V_{\mathrm{vec}}(\delta) &\equiv 2\,\mathrm{MainAmount}_{\mathrm{vec}}(\delta)
      \;=\; 2\,\Bigl(\|\mathbf{C}_\Sigma\|_2^2 + \delta^2\|\mathbf{A}_\Sigma\|_2^2\Bigr), \\
    U_{\mathrm{vec}}(\delta) - V_{\mathrm{vec}}(\delta) &\equiv 4\,\langle \mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta
      \;=\; 4\,\bigl(C_\Sigma A_\Sigma + S_\Sigma B_\Sigma\bigr)\,\delta. \end{aligned} \tag{32}
$$

---

**[(33)](ch05.md#eq:math-cascade-diff-trichotomy)** · §5.2 — *Евклидово скалярное произведение встречных волн, тройная дихотомия каскада и независимость моделей* · `eq:math-cascade-diff-trichotomy`

$$
P_R - Q_R \;=\; \mathbf{e}_-^{\mathsf{T}} T_R \begin{pmatrix} U_{\mathrm{vec}}(\delta) \\ V_{\mathrm{vec}}(\delta) \end{pmatrix} \;\equiv\; 4\,\Pi_-(R)\,\langle \mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta, \tag{33}
$$

---

**[(34)](ch05.md#eq:math-counterwave-zero-iff-trichotomy)** · §5.2 — *Евклидово скалярное произведение встречных волн, тройная дихотомия каскада и независимость моделей* · `eq:math-counterwave-zero-iff-trichotomy`

$$
I_q\bigl(P_R,\, Q_R,\, \mathcal{C}_q(\Delta\varphi)\bigr) = 0
    \;\Longleftrightarrow\;
    \Bigl(\Pi_-(R) = 0 \;\lor\; \langle \mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 0 \;\lor\; \delta = 0\Bigr)
    \;\land\; \operatorname{pauliPhaseDistNat}(q, \Delta\varphi) = 0. \tag{34}
$$

---

**[(35)](ch05.md#eq:math-stern-brocot-wronskian)** · §5.3 — *Конструктивное построение полей $\mathbb{R}$ и $\mathbb{C}$, биекция с окружностью $S^1(\mathbb{C})$ и теорема Мальцева* · `eq:math-stern-brocot-wronskian`

$$
\Delta(p_L, q_L, p_M, q_M) \;=\; \Delta(p_M, q_M, p_R, q_R) \;\equiv\; \Delta(p_L, q_L, p_R, q_R), \tag{35}
$$

---

**[(36)](ch05.md#eq:math-sl2-interval-wronskian)** · §5.3 — *Конструктивное построение полей $\mathbb{R}$ и $\mathbb{C}$, биекция с окружностью $S^1(\mathbb{C})$ и теорема Мальцева* · `eq:math-sl2-interval-wronskian`

$$
\Delta(p_L', q_L', p_R', q_R') \;\equiv\; (\det A)\,\Delta(p_L, q_L, p_R, q_R). \tag{36}
$$

---

**[(37)](ch05.md#eq:math-weierstrass-bijection-inverse)** · §5.3 — *Конструктивное построение полей $\mathbb{R}$ и $\mathbb{C}$, биекция с окружностью $S^1(\mathbb{C})$ и теорема Мальцева* · `eq:math-weierstrass-bijection-inverse`

$$
\begin{pmatrix} Q^2 + X \\ Q^2 - X \end{pmatrix} \;\equiv\; 2\,Q \begin{pmatrix} C \\ S \end{pmatrix}. \tag{37}
$$

---

**[(38)](ch05.md#eq:math-malcev-elementary-equivalence)** · §5.3 — *Конструктивное построение полей $\mathbb{R}$ и $\mathbb{C}$, биекция с окружностью $S^1(\mathbb{C})$ и теорема Мальцева* · `eq:math-malcev-elementary-equivalence`

$$
\forall\,\phi \in \mathrm{Formula}, \qquad
    \Bigl(\forall\,y \in M_{\mathrm{ext}},\ M_{\mathrm{ext}}, y \models \phi\Bigr)
    \;\Longleftrightarrow\;
    \Bigl(\forall\,m \in M_{\mathrm{base}},\ M_{\mathrm{base}}, m \models \phi\Bigr). \tag{38}
$$

---
