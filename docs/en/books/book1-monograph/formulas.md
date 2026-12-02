# Указатель формул

Полный указатель всех **116** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Предисловие. Предмет монографии и дедуктивное строение теории снизу вверх](ch01.md)

**[(1)](ch01.md#eq:mono-preface-newton-second-law)** · §1.3 — *§ 0.3. Двусортное проективно-ретракционное соответствие оснований естественных наук: Трёхзаконная целочисленная механика Ньютона* · `eq:mono-preface-newton-second-law`

$$
\mathbf{F}  \;=\; \frac{\mathrm{d} \mathbf{p} }{\mathrm{d} t_{\mathrm{SI}} }, \tag{1}
$$

*где:*

- $\mathbf{F}$ — результирующая сила, действующая на узел `[Н]`

- $\mathbf{p}$ — вектор импульса частицы (возбуждения) `[кг·м/с]`

- $t_{\mathrm{SI}}$ — макроскопическое время `[с]`

---

## [Вывод дискретной квантовой механики (ДКМ) из неделимости элементарного объёма, отсутствия внешней памяти у природы и уравнения Каталана](ch02.md)

**[(2)](ch02.md#eq:mono-nilpotency-d1d0-d2d1)** · §2.1 — *Доказательство отсутствия внешней памяти у физической природы и невозможности континуального регистра внутри неделимой ячейки* · `eq:mono-nilpotency-d1d0-d2d1`

$$
D_1 D_0 \;=\; 0, \qquad D_2 D_1 \;=\; 0 \tag{2}
$$

---

**[(3)](ch02.md#eq:mono-no-ext-memory-kernel)** · §2.1 — *Доказательство отсутствия внешней памяти у физической природы и невозможности континуального регистра внутри неделимой ячейки* · `eq:mono-no-ext-memory-kernel, eq:mono-no-ext-memory-kernel-d2`

$$
\begin{aligned}
    D_1\bigl(\mathbf{r} + D_0(\delta\boldsymbol{\chi})\bigr) &\equiv D_1\mathbf{r}, \\
    D_2\bigl(\mathbf{n} + D_1(\delta\mathbf{q})\bigr) &\equiv D_2\mathbf{n}. \end{aligned} \tag{3}
$$

*где:*

- $D_0$ — матричный оператор дискретного градиента на вершинах `[1, безразм.]`

- $D_1$ — матричный оператор дискретного ротора на рёбрах `[1, безразм.]`

- $D_2$ — матричный оператор дискретной дивергенции на гранях `[1, безразм.]`

---

**[(4)](ch02.md#eq:mono-nring-power-two)** · §2.1 — *Доказательство отсутствия внешней памяти у физической природы и невозможности континуального регистра внутри неделимой ячейки* · `eq:mono-nring-power-two`

$$
N_{\mathrm{ring}} (d) \;=\; 2^{\mathrm{mod\_bits}(d)}. \tag{4}
$$

*где:*

- $N_{\mathrm{ring}}$ — модуль однооборотного циклического фазового кольца `[1, состояний]`

- $d$ — пространственная размерность решётки `[1, безразм.]`

---

**[(5)](ch02.md#eq:mono-two-sorted-maltsev-system)** · §2.1 — *Доказательство отсутствия внешней памяти у физической природы и невозможности континуального регистра внутри неделимой ячейки* · `eq:mono-two-sorted-maltsev-system`

$$
\mathfrak{A} \;=\; \bigl\langle \mathcal{M},\, \mathcal{T};\; \pi_{M\to T},\, \iota_{T\to M} \bigr\rangle, \tag{5}
$$

*где:*

- $\mathcal{M}$ — дискретный носитель целочисленных фазовых колец $\mathbb{Z}_{4Q}$ на решётке $\mathbb{Z}^d$ с однооборотным регистром $\mathbb{Z}_{512}$ `[1, безразм.]`

- $\mathcal{T}$ — непрерывный континуальный носитель наблюдаемых траекторий и интегралов Римана `[1, безразм.]`

- $\pi_{M\to T}$ — проективный оператор рациональной параметризации Вейерштрасса `[1, безразм.]`

- $\iota_{T\to M}$ — линейный оператор ретракции с непрерывного носителя на дискретный `[1, безразм.]`

---

**[(6)](ch02.md#eq:mono-weierstrass-bijection-map)** · §2.1 — *Доказательство отсутствия внешней памяти у физической природы и невозможности континуального регистра внутри неделимой ячейки* · `eq:mono-weierstrass-bijection-map`

$$
\pi_{M\to T}(C, S) \;=\; \bigl(C^2 - S^2 \;:\; 2CS \;:\; C^2 + S^2\bigr), \qquad C^2 + S^2 \;\ge\; 1, \tag{6}
$$

---

**[(7)](ch02.md#eq:mono-catalan-lock)** · §2.2 — *Последовательный вывод трёхмерности пространства, кольца $\mathbb{Z}_{512}$, кубооктаэдра $O_2(3)$ и шага Верле* · `eq:mono-catalan-lock`

$$
|\mathcal{B}_{\mathrm{cell}}(d)| \;=\; \dim M_d(\mathbb{Q})
    \qquad\Longleftrightarrow\qquad
    1 + 2^d \;=\; d^2. \tag{7}
$$

*где:*

- $d$ — пространственная размерность решётки `[1, безразм.]`

- $M_d(\mathbb{Q})$ — полная матричная алгебра операторов перехода порядка $d\times d$ `[1, безразм.]`

---

**[(8)](ch02.md#eq:mono-muvac-catalan-diff)** · §2.2 — *Последовательный вывод трёхмерности пространства, кольца $\mathbb{Z}_{512}$, кубооктаэдра $O_2(3)$ и шага Верле* · `eq:mono-muvac-catalan-diff`

$$
\mu_{\mathrm{vac}}(3) \;=\; d^2 - 2^d \;=\; 9 - 8 \;=\; 1. \tag{8}
$$

---

**[(9)](ch02.md#eq:mono-isotropy-tensor)** · §2.2 — *Последовательный вывод трёхмерности пространства, кольца $\mathbb{Z}_{512}$, кубооктаэдра $O_2(3)$ и шага Верле* · `eq:mono-isotropy-tensor`

$$
M \;=\; E^{\mathsf{T}}E \;=\; 8\,I_3 \;=\; |{\triangle}(3)|\,I_3, \tag{9}
$$

*где:*

- $E \in M_{12\times 3}(\mathbb{Z})$ — матрица двенадцати направляющих векторов кубооктаэдра `[1, шаг решётки]`

- $I_3$ — единичная матрица третьего порядка `[1, безразм.]`

---

**[(10)](ch02.md#eq:mono-dphidisc-41-derivation)** · §2.2 — *Последовательный вывод трёхмерности пространства, кольца $\mathbb{Z}_{512}$, кубооктаэдра $O_2(3)$ и шага Верле* · `eq:mono-dphidisc-41-derivation`

$$
\Delta\varphi_{\mathrm{seam}}(3) \;=\; \left\lfloor \frac{256}{12} \right\rfloor \;=\; 21, \qquad
    \Delta\varphi_{\mathrm{disc}}(3) \;=\; \frac{512 + 21}{13} \;=\; \frac{533}{13} \;=\; 41. \tag{10}
$$

*где:*

- $\Delta\varphi_{\mathrm{seam}}$ — угловой шов одной грани кубооктаэдра `[1, шаг фазы]`

- $\Delta\varphi_{\mathrm{disc}}$ — целочисленный порог квантования (мёртвая зона затвора) `[1, шаг фазы]`

---

**[(11)](ch02.md#eq:mono-d3-constants)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-d3-constants, eq:mono-d3-squares, eq:mono-d3-triangles, eq:mono-d3-modbits, eq:mono-d3-nring, eq:mono-d3-muvac, eq:mono-d3-qsquare, eq:mono-d3-pauli, eq:mono-d3-kp`

$$
\begin{aligned}
  d &= 3, \\
  |\square(3)| &= 2d = 6, \\
  |{\triangle}(3)| &= 2^d = 8, \\
  \mathrm{mod\_bits}(3) &= d^2 = 9, \\
   N_{\mathrm{ring}} (3) &= 2^9 = 8^3 = 512, \\
  \mu_{\mathrm{vac}}(3) &= d^2 - 2^d = 1, \\
  Q_\square(3) &= 2^{d^2-2} = 128, \\
  \Phi_{\mathrm{Pauli}}(3) &= 2 Q_\square(3) = 256, \\
  K_P(3) &= 2^{2d} = 64. \end{aligned} \tag{11}
$$

*где:*

- $d$ — пространственная размерность решётки `[1, безразм.]`

- $N_{\mathrm{ring}}$ — модуль однооборотного фазового кольца `[1, состояний]`

- $\mu_{\mathrm{vac}}$ — неделимый вакуумный квант амплитуды `[1, безразм.]`

- $Q_\square$ — четверть-период фазового кольца `[1, шаг фазы]`

- $\Phi_{\mathrm{Pauli}}$ — полупериодный противофазный потолок Паули `[1, шаг фазы]`

- $K_P$ — мантисса амплитуды и шаг стационарной фазы `[1, безразм.]`

---

**[(12)](ch02.md#eq:mono-verlet-general-candidate)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-verlet-general-candidate`

$$
\varphi(t+1) \;\equiv\; \alpha\,\varphi(t) + \beta\,\varphi(t-1) + \Phi_{\mathrm{gate}} \pmod{ N_{\mathrm{ring}} (d)} \tag{12}
$$

---

**[(13)](ch02.md#eq:mono-verlet-cond-jacobian)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-verlet-cond-jacobian`

$$
\det J \;=\; -\beta \;=\; 1, \tag{13}
$$

---

**[(14)](ch02.md#eq:mono-verlet-cond-shift)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-verlet-cond-shift`

$$
\varphi \;\mapsto\; \varphi + c \qquad\Longrightarrow\qquad \alpha + \beta \;=\; 1, \tag{14}
$$

---

**[(15)](ch02.md#eq:mono-verlet-alpha)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-verlet-alpha, eq:mono-verlet-beta, eq:mono-verlet-law`

$$
\begin{aligned}
  \alpha &= 2 = \left(\frac{c_0}{c}\right)^2, \\
  \beta &= -1, \\
  \varphi(t+1) &\equiv \bigl(2\varphi(t) - \varphi(t-1) + \Phi_{\mathrm{gate}}\bigr) \bmod 512. \end{aligned} \tag{15}
$$

---

**[(16)](ch02.md#eq:mono-verlet-reverse)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-verlet-reverse`

$$
\varphi(t-1) \;\equiv\; \bigl(2\varphi(t) - \varphi(t+1) + \Phi_{\mathrm{gate}}\bigr) \bmod 512. \tag{16}
$$

*где:*

- $\alpha$ — коэффициент удвоения текущей фазы в рекурсии Верле `[1, безразм.]`

- $\beta$ — коэффициент возврата прошлой фазы `[1, безразм.]`

- $c_0$ — тактовая скорость связи вдоль ребра кубооктаэдра `[м/с]`

- $c$ — фазовая скорость фронта в координатных осях `[м/с]`

---

**[(17)](ch02.md#eq:mono-cuboct-laplacian-cond)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-cuboct-laplacian-cond`

$$
\Delta f(\mathbf{0}) \;=\; \frac{1}{4}\sum_{\mathbf{e}\in O_2(3)}\bigl(f(\mathbf{e}) - f(\mathbf{0})\bigr), \tag{17}
$$

---

**[(18)](ch02.md#eq:mono-cuboct-def)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-cuboct-def, eq:mono-cuboct-card`

$$
\begin{aligned}
  O_2(3) &= \bigl\{\mathbf{e} \in \{-1, 0, +1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = 2\bigr\}, \\
  |N(3)| &= |O_2(3)| \;=\; 12. \end{aligned} \tag{18}
$$

---

**[(19)](ch02.md#eq:mono-cuboct-shells)** · §2.3 — *Теоремы единственности: трёхмерность пространства, кубооктаэдр $O_2(3)$ и шаг Верле* · `eq:mono-cuboct-shells, eq:mono-cuboct-shells-1234`

$$
\begin{aligned}
  S_k(3) &= 10k^2 + 2 \quad (k \ge 1), \\
  (S_1, S_2, S_3, S_4) &= (12, 42, 92, 162). \end{aligned} \tag{19}
$$

*где:*

- $O_2(3)$ — двенадцативершинная координационная оболочка кубооктаэдра `[1, узлов]`

- $B_1(3)$ — тринадцатиузловое причинное ядро кубооктаэдра `[1, узлов]`

- $S_1$ — первая координационная сфера кубооктаэдра `[1, узлов]`

---

**[(20)](ch02.md#eq:mono-holonomy-polar-split)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-holonomy-polar-split`

$$
i\,(\partial_t z_c)\,z_c^* \;=\; \underbrace{-\mu^2\,\partial_t\varphi_c}_{\text{чётный канал фазы }\mathcal{C}_3} \;+\; i\,\underbrace{\frac{1}{2}\,\partial_t(\mu^2)}_{\text{нечётный канал потока }\mathcal{S}_3} \;=\; -\gamma\Bigl(\bigl(\mathcal{Z}_{\mathrm{real},c} - |O_2(3)|\,Q_\square\,\mu^2\bigr) + i\,\mathcal{Z}_{\mathrm{imag},c}\Bigr). \tag{20}
$$

---

**[(21)](ch02.md#eq:mono-natural-scale-ladder)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-natural-scale-ladder`

$$
c_0 = \frac{dh}{dt} = 1, \quad
    c = \kappa_{\mathrm{geom}}\,c_0 = \frac{1}{\sqrt{2}}, \quad
    E_0 = \frac{s_0}{dt} = \frac{1}{2}, \quad
    p_0 = \frac{s_0}{dh} = \frac{1}{2}, \quad
    F_0 = \frac{s_0}{dh\cdot dt} = \frac{1}{2}, \quad
    m_{\mathrm{arg}} = \frac{2 s_0\,dt}{dh^2} = 1. \tag{21}
$$

*где:*

- $c_0$ — тактовая скорость сигнала вдоль ребра кубооктаэдра `[м/с]`

- $c$ — скорость света в координатных осях `[м/с]`

- $s_0$ — элементарная ступень действия на одну ячейку и один такт `[Дж·с]`

- $E_0$ — элементарный энергетический квант лестницы `[Дж]`

- $p_0$ — элементарный импульсный квант лестницы `[кг·м/с]`

- $F_0$ — элементарный силовой квант лестницы `[Н]`

---

**[(22)](ch02.md#eq:mono-si-residue-4pi)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-si-residue-4pi, eq:mono-si-bohr-rydberg`

$$
\begin{aligned}
    r_{\mathcal{M}} &= \frac{\Delta\varphi_{\mathrm{disc}}(3)}{ N_{\mathrm{ring}} (3)} \;=\; \frac{41}{512} \;\approx\; \frac{1}{4\pi}, \\
    a_0 &= \frac{\hbar}{m_e\,c\,\alpha_{\mathrm{fs}}} \;\approx\; 0{,}529177\times 10^{-10}\text{ м}, \qquad
    \mathrm{BE}_{\mathrm{H}} \;=\; \frac{1}{2}\alpha_{\mathrm{fs}}^2 m_e c^2 \;\approx\; 13{,}6057\text{ эВ}. \end{aligned} \tag{22}
$$

---

**[(23)](ch02.md#eq:mono-si-wavelength-bridge)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-si-wavelength-bridge`

$$
\lambda_{\mathrm{SI}}(\widehat{\Lambda}) \;=\; 2\pi\,\bar{\lambda} \;=\; \widehat{\Lambda}\cdot\bigl(2\pi\,a_0\,\alpha_{\mathrm{fs}}^{-1}\bigr),
    \qquad
    2\pi\,a_0\,\alpha_{\mathrm{fs}}^{-1} \;=\; \frac{1}{2 R_\infty} \;\approx\; 45{,}56335\text{ нм}. \tag{23}
$$

---

**[(24)](ch02.md#eq:mono-field-state-tuple)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-field-state-tuple`

$$
\Psi^{(t)}(\mathbf{x}) \;=\; \Bigl(\mu(\mathbf{x}),\ \varphi_0^{(t)}(\mathbf{x}),\ \varphi_1^{(t)}(\mathbf{x}),\ \varphi_0^{(t-1)}(\mathbf{x}),\ \varphi_1^{(t-1)}(\mathbf{x})\Bigr). \tag{24}
$$

---

**[(25)](ch02.md#eq:mono-iv263-inball)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-iv263-inball, eq:mono-iv263-mu, eq:mono-iv263-bg, eq:mono-iv263-oct, eq:mono-iv263-bits, eq:mono-iv263-phi0`

$$
\begin{aligned}
    \mathrm{inBall}(\mathbf{x}) &= \mathbf{1}_{\{z^2 + y^2 + x^2 \le 36\}} \in \{0, 1\}, \\
    \mu(\mathbf{x}) &= \mu_{\mathrm{vac}}(3) + |O_2(3)|\,\mathrm{inBall}(\mathbf{x}) \;=\; 1 + 12\,\mathrm{inBall}(\mathbf{x}) \in \{1, 13\}, \\
    \varphi_{\mathrm{bg}}(x) &= \Bigl(\bigl((x + 12) \bmod 13\bigr) \times 41\Bigr) \bmod 512, \\
    \mathrm{oct}(\mathbf{x}) &= 4\,\mathbf{1}_{\{z \ge 0\}} + 2\,\mathbf{1}_{\{y \ge 0\}} + \mathbf{1}_{\{x \ge 0\}} \in \{0, \dots, 7\}, \\
    b_0(\mathbf{x}) &= \bigl\lfloor 7 / 2^{\mathrm{oct}(\mathbf{x})} \bigr\rfloor \bmod 2, \qquad
    b_1(\mathbf{x}) \;=\; \bigl\lfloor 7 / 2^{\mathrm{oct}(\mathbf{x}) \oplus 3} \bigr\rfloor \bmod 2, \\
    \varphi_c^{(0)}(\mathbf{x}) &= \bigl(\varphi_{\mathrm{bg}}(x) + 3 \times 41\,\mathrm{inBall}(\mathbf{x})\,b_c(\mathbf{x})\bigr) \bmod 512 \qquad (c \in \{0, 1\}). \end{aligned} \tag{25}
$$

---

**[(26)](ch02.md#eq:mono-field-summu)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-field-summu, eq:mono-field-zr, eq:mono-field-zi`

$$
\begin{aligned}
    \Sigma_\mu(\mathbf{x}) &= \mathbf{1}_{12}^{\mathsf{T}}\boldsymbol{\mu}(\mathbf{x}), \\
    \mathcal{Z}_{\mathrm{real},c}(\mathbf{x}) &= \mu(\mathbf{x})\,\boldsymbol{\mu}(\mathbf{x})^{\mathsf{T}}\boldsymbol{\mathcal{C}}_{3,c}(\mathbf{x}), \\
    \mathcal{Z}_{\mathrm{imag},c}(\mathbf{x}) &= \mu(\mathbf{x})\,\boldsymbol{\mu}(\mathbf{x})^{\mathsf{T}}\boldsymbol{\mathcal{S}}_{3,c}(\mathbf{x}). \end{aligned} \tag{26}
$$

---

**[(27)](ch02.md#eq:mono-field-deficit)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-field-deficit, eq:mono-field-zdrive, eq:mono-field-draw, eq:mono-field-dguard`

$$
\begin{aligned}
    \delta\mathcal{Z}_{\mathrm{real},c}(\mathbf{x}) &= 128\,\mu(\mathbf{x})\,\Sigma_\mu(\mathbf{x}) - \mathcal{Z}_{\mathrm{real},c}(\mathbf{x}), \\
    z_{\mathrm{drive},c}(\mathbf{x}) &= \mathcal{Z}_{\mathrm{imag},c}(\mathbf{x}) + \mathrm{sgn}\bigl(\mathcal{Z}_{\mathrm{imag},c}(\mathbf{x})\bigr)\,\delta\mathcal{Z}_{\mathrm{real},c}(\mathbf{x}), \\
    D_{\mathrm{raw},c}(\mathbf{x}) &= \mathcal{Z}_{\mathrm{real},c}(\mathbf{x}) + 128\,\mu(\mathbf{x})^2 + 8\,192, \\
    D_c(\mathbf{x}) &= \mathbf{1}_{\{D_{\mathrm{raw},c}(\mathbf{x}) \ge 1\}}\,D_{\mathrm{raw},c}(\mathbf{x}) + \mathbf{1}_{\{D_{\mathrm{raw},c}(\mathbf{x}) \le 0\}}\,8\,192. \end{aligned} \tag{27}
$$

---

**[(28)](ch02.md#eq:mono-field-phiraw)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-field-phiraw, eq:mono-field-philane, eq:mono-field-phifield, eq:mono-field-step-g3`

$$
\begin{aligned}
    \Phi_{\mathrm{raw},c}(\mathbf{x}) &= \mathrm{wrap}_{512}\!\left(\left\lfloor \frac{64\,z_{\mathrm{drive},c}(\mathbf{x})}{D_c(\mathbf{x})} \right\rfloor\right), \\
    \Phi_{\mathrm{lane},c}(\mathbf{x}) &= \mathbf{1}_{\{|\Phi_{\mathrm{raw},c}(\mathbf{x})| \ge 41\}}\,\Phi_{\mathrm{raw},c}(\mathbf{x}), \\
    \Phi_{\mathrm{field}}(\mathbf{x}) &= \mathbf{1}_{\{|\Phi_{\mathrm{lane},1}| > |\Phi_{\mathrm{lane},0}|\}}\,\Phi_{\mathrm{lane},1}(\mathbf{x}) + \mathbf{1}_{\{|\Phi_{\mathrm{lane},1}| \le |\Phi_{\mathrm{lane},0}|\}}\,\Phi_{\mathrm{lane},0}(\mathbf{x}), \\
    \varphi_c^{(t+1)}(\mathbf{x}) &= \bigl(2\varphi_c^{(t)}(\mathbf{x}) - \varphi_c^{(t-1)}(\mathbf{x}) + \Phi_{\mathrm{field}}^{(t)}(\mathbf{x})\bigr) \bmod 512. \end{aligned} \tag{28}
$$

---

**[(29)](ch02.md#eq:mono-iv263-seed-def)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-iv263-seed-def`

$$
\mathrm{IV}(3) \;=\; \Phi_{\mathrm{Pauli}}(3) + |{\triangle}(3)| - \mu_{\mathrm{vac}}(3) \;=\; 256 + 8 - 1 \;=\; 263, \tag{29}
$$

*где:*

- $\mathrm{IV}(3)$ — затравочное простое число Каталана `[1, безразм.]`

- $\Phi_{\mathrm{Pauli}}$ — полупериодный противофазный потолок Паули `[1, шаг фазы]`

- $\mu_{\mathrm{vac}}$ — неделимый вакуумный квант амплитуды `[1, безразм.]`

---

**[(30)](ch02.md#eq:mono-domain-wall-chiral)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-domain-wall-chiral`

$$
\Phi_{\mathrm{field}}^{(0)}(0, 2, 2) + \Phi_{\mathrm{field}}^{(0)}(-1, 2, 2) \;=\; 76 + (-77) \;=\; -1 \;\ne\; 0. \tag{30}
$$

---

**[(31)](ch02.md#eq:mono-first-vortex-t01)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-first-vortex-t01, eq:mono-first-vortex-t2`

$$
\begin{aligned}
    w_{xy}^{(0)}(-1,-1,0) &= 0, \qquad
    w_{xy}^{(1)}(-1,-1,0) \;=\; 0, \\
    w_{xy}^{(2)}(-1,-1,0) &= +1, \qquad
    \mathcal{B}_{xy}^{(2)}(-1,-1,0) \;=\; 512. \end{aligned} \tag{31}
$$

---

**[(32)](ch02.md#eq:mono-t2-86-plaquettes)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-t2-86-plaquettes`

$$
N_{\mathrm{vortex}}^{(t=2)}(3) \;=\; 26 + 26 + 34 \;=\; 86 \;=\; |\square(3)|\,N_\varphi(3) + |{\triangle}(3)| \;=\; Z(\mathrm{Rn}). \tag{32}
$$

---

**[(33)](ch02.md#eq:mono-eta-b)** · §2.4 — *Переход к естественным полярным координатам, затравочное состояние Каталана $\mathrm{IV}(3)$ и уравнения оператора эволюции $\mathcal{G}_3$* · `eq:mono-eta-b, eq:mono-bbn-div, eq:mono-eta-b-bbn-yp`

$$
\begin{aligned}
    \eta_B &= \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \;\approx\; 6{,}12\times 10^{-10}, \\
    208 &= 4 \times 45 + 28, \\
    Y_p &= \frac{45}{208 - 26} \;=\; \frac{45}{182} \;\approx\; 0{,}24725. \end{aligned} \tag{33}
$$

*где:*

- $\eta_B$ — барионная асимметрия (отношение числа барионов к числу фотонов) `[1, безразм.]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

- $Y_p$ — первичная массовая доля гелия-4 `[1, безразм.]`

---

**[(34)](ch02.md#eq:mono-euler-curve-k)** · §2.5 — *Разложение Хегора и структурные пороги трёхмерного носителя* · `eq:mono-euler-curve-k`

$$
\chi(\mathcal{C}_k) \;=\; 2 - 2g(k) \;=\; 2 - (k - 1)(k - 2) \;\equiv\; k(3 - k), \tag{34}
$$

---

**[(35)](ch02.md#eq:mono-heegaard-s3-splitting)** · §2.5 — *Разложение Хегора и структурные пороги трёхмерного носителя* · `eq:mono-heegaard-s3-splitting`

$$
S^3 \;=\; \mathcal{C}_{13}^{(+)} \cup_{O_2(3)} \mathcal{C}_{13}^{(-)}, \qquad
  \chi(S^3) \;=\; \chi\bigl(\mathcal{C}_{13}^{(+)}\bigr) + \chi\bigl(\mathcal{C}_{13}^{(-)}\bigr) - \chi\bigl(O_2(3)\bigr) \;=\; 1 + 1 - 2 \;=\; 0. \tag{35}
$$

*где:*

- $S^3$ — трёхмерная односвязная сфера `[1, безразм.]`

- $\mathcal{C}_{13}$ — тринадцатиузловой кликовый комплекс причинного ядра `[1, безразм.]`

- $O_2(3)$ — двенадцативершинная оболочка кубооктаэдра `[1, безразм.]`

---

**[(36)](ch02.md#eq:mono-field-temporal-kinetic)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-field-temporal-kinetic, eq:mono-field-spatial-potential`

$$
\begin{aligned}
  \mathcal{T}_{\mathrm{time},c}(\Psi)(\mathbf{x}) &:= M(\mathbf{x})^2\,\Bigl(128 - \mathcal{C}_3\bigl((P_c(\mathbf{x}) - Q_c(\mathbf{x})) \bmod 512\bigr)\Bigr), \\
  \mathcal{U}_{\mathrm{grad},c}(\Psi)(\mathbf{x}) &:= 128\,M(\mathbf{x})\,\Sigma_\mu(\mathbf{x}) - \mathcal{Z}_{\mathrm{real},c}(\Psi)(\mathbf{x}). \end{aligned} \tag{36}
$$

---

**[(37)](ch02.md#eq:mono-c13-odd)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-c13-odd, eq:mono-c13-even, eq:mono-c13-denom`

$$
\begin{aligned}
    \mathcal{Z}_{\mathrm{imag},c}^{\mathcal{C}_{13}}(\mathbf{x}) &:= M(\mathbf{x})^2\,\mathcal{S}_3(0) + \mathcal{Z}_{\mathrm{imag},c}^{O_2}(\mathbf{x}) \;\equiv\; \mathcal{Z}_{\mathrm{imag},c}^{O_2}(\mathbf{x}), \\
    \mathcal{Z}_{\mathrm{real},c}^{\mathcal{C}_{13}}(\mathbf{x}) &:= M(\mathbf{x})^2\,\mathcal{C}_3(0) + \mathcal{Z}_{\mathrm{real},c}^{O_2}(\mathbf{x}) \;\equiv\; 128\,M(\mathbf{x})^2 + \mathcal{Z}_{\mathrm{real},c}^{O_2}(\mathbf{x}), \\
    D_{\mathrm{raw},c}(\mathbf{x}) &\equiv \mathcal{Z}_{\mathrm{real},c}^{\mathcal{C}_{13}}(\mathbf{x}) + \varepsilon(3) \;=\; \mathcal{Z}_{\mathrm{real},c}^{\mathcal{C}_{13}}(\mathbf{x}) + 8\,192. \end{aligned} \tag{37}
$$

---

**[(38)](ch02.md#eq:mono-worldline-denom-balance)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-worldline-denom-balance`

$$
\mathcal{U}_{\mathrm{grad},c}\bigl(\Psi^{(t)}\bigr)(\mathbf{x}) + D_{\mathrm{raw},c}\bigl(\Psi^{(t)}\bigr)(\mathbf{x})
    \;\equiv\;
    128\,M(\mathbf{x})\bigl(\Sigma_\mu(\mathbf{x}) + M(\mathbf{x})\bigr) + 8\,192
    \;=\; \mathrm{const}(t). \tag{38}
$$

---

**[(39)](ch02.md#eq:mono-world-lagrangian-hamiltonian-defs)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-world-lagrangian-hamiltonian-defs`

$$
\mathcal{L}_{\mathrm{world},c} \;=\; \mathcal{T}_{\mathrm{time},c} - \mathcal{U}_{\mathrm{grad},c}, \qquad
    \mathcal{H}_{\mathrm{world},c} \;=\; \mathcal{T}_{\mathrm{time},c} + \mathcal{U}_{\mathrm{grad},c} \tag{39}
$$

---

**[(40)](ch02.md#eq:mono-parabola-trajectory)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-parabola-trajectory, eq:mono-parabola-t-u`

$$
\begin{aligned}
    \varphi(t) &= \varphi(0) + \frac{t(t+1)}{2}\,\Phi_0, \\
    T(t) &= \frac{1}{2}\,M_{\mathrm{eff}}\,v_{-}(t)\,v_{+}(t), \qquad
    U(t) \;=\; -M_{\mathrm{eff}}\,\Phi_0\bigl(\varphi(t) - \varphi(0)\bigr), \end{aligned} \tag{40}
$$

---

**[(41)](ch02.md#eq:mono-tetrahedral-action)** · §2.6 — *Полевой Лагранжиан $\mathcal{L}_{\mathrm{world}}$, Гамильтониан $\mathcal{H}_{\mathrm{world}}$, разложение знаменателя по ядру $\mathcal{C}_{13}$ и тетраэдральное действие Верле* · `eq:mono-tetrahedral-action`

$$
3 \sum_{t=1}^{N} \mathcal{L}(t) \;\equiv\; M_{\mathrm{eff}}\,\Phi_0^2\,N(N+1)(N+2). \tag{41}
$$

*где:*

- $\mathcal{L}_{\mathrm{world}}$ — плотность полевого Лагранжиана `[1, безразм.]`

- $\mathcal{H}_{\mathrm{world}}$ — плотность полевого Гамильтониана `[1, безразм.]`

- $N$ — число тактов накопления действия `[1, тактов]`

---

## [Дискретная экспонента Эйлера на $\mathbb{Z}_{512}$, однородная проективная арифметика над $\mathbb{Q}(i,\sqrt{2})$ и выход в непрерывный анализ](ch03.md)

**[(42)](ch03.md#eq:mono-rotator-def)** · §3.1 — *Дискретная экспонента Эйлера, код Грея, соотношения Коши–Римана и тождество постоянного вронскиана* · `eq:mono-rotator-def`

$$
\begin{aligned}
  \bigl(\mathcal{C}_3(\varphi),\ \mathcal{S}_3(\varphi)\bigr) &= (+\overline{m}_7,\ +m_7) \qquad \text{при } (b_8, b_7) = (0, 0) \text{ (квадрант I, Грей } 00\text{)}, \\
  \bigl(\mathcal{C}_3(\varphi),\ \mathcal{S}_3(\varphi)\bigr) &= (-m_7,\ +\overline{m}_7) \qquad \text{при } (b_8, b_7) = (0, 1) \text{ (квадрант II, Грей } 01\text{)}, \nonumber \\
  \bigl(\mathcal{C}_3(\varphi),\ \mathcal{S}_3(\varphi)\bigr) &= (-\overline{m}_7,\ -m_7) \qquad \text{при } (b_8, b_7) = (1, 0) \text{ (квадрант III, Грей } 11\text{)}, \nonumber \\
  \bigl(\mathcal{C}_3(\varphi),\ \mathcal{S}_3(\varphi)\bigr) &= (+m_7,\ -\overline{m}_7) \qquad \text{при } (b_8, b_7) = (1, 1) \text{ (квадрант IV, Грей } 10\text{)}. \nonumber
\end{aligned} \tag{42}
$$

---

**[(43)](ch03.md#eq:mono-l1-norm)** · §3.1 — *Дискретная экспонента Эйлера, код Грея, соотношения Коши–Римана и тождество постоянного вронскиана* · `eq:mono-l1-norm, eq:mono-rotator-shift-c, eq:mono-rotator-shift-s`

$$
\begin{aligned}
    \|\mathbf{u}_3(\varphi)\|_1 = |\mathcal{C}_3(\varphi)| + |\mathcal{S}_3(\varphi)| &\equiv Q_\square(3) \;=\; 128, \\
    \mathcal{C}_3(\varphi + 128) &= -\mathcal{S}_3(\varphi), \\
    \mathcal{S}_3(\varphi + 128) &= +\mathcal{C}_3(\varphi), \end{aligned} \tag{43}
$$

---

**[(44)](ch03.md#eq:mono-wronskian)** · §3.1 — *Дискретная экспонента Эйлера, код Грея, соотношения Коши–Римана и тождество постоянного вронскиана* · `eq:mono-wronskian`

$$
\mathcal{W}_3(\varphi) \;:=\; \det\bigl[\mathbf{u}_3(\varphi),\; \mathbf{u}_3(\varphi+1)\bigr] \;=\; \mathbf{u}_3(\varphi)^{\mathsf{T}} J^{\mathsf{T}} \Delta\mathbf{u}_3(\varphi) \;\equiv\; 128 \;=\; Q_\square(3) \qquad \forall\,\varphi \in \mathbb{Z}_{512}. \tag{44}
$$

*где:*

- $\mathcal{W}_3$ — разностный вронскиан дискретной экспоненты Эйлера `[1, шаг фазы в квадрате]`

- $\mathcal{C}_3$ — чётная проекция дискретной экспоненты Эйлера `[1, шаг фазы]`

- $\mathcal{S}_3$ — нечётная проекция дискретной экспоненты Эйлера `[1, шаг фазы]`

- $Q_\square$ — четверть-период фазового кольца `[1, шаг фазы]`

---

**[(45)](ch03.md#eq:mono-closed-integrals)** · §3.1 — *Дискретная экспонента Эйлера, код Грея, соотношения Коши–Римана и тождество постоянного вронскиана* · `eq:mono-closed-integrals, eq:mono-parseval-sum, eq:mono-bessel-sum`

$$
\begin{aligned}
    \mathcal{I}_{\mathrm{Fresnel},C}(512) &= \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi^2) \;=\; \sum_{\varphi=0}^{511} \mathcal{S}_3(\varphi^2) \;=\; 2\,048, \\
    6\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)^2 &= 6\sum_{\varphi=0}^{511} \mathcal{S}_3(\varphi)^2 \;=\; 512\,(2\cdot 128^2 + 1) \;=\; 16\,777\,728, \\
    \bigl(\mathcal{J}_0(0),\ \mathcal{J}_0(1),\ \mathcal{J}_0(4)\bigr) &= (65\,536,\ 32\,768,\ 0). \end{aligned} \tag{45}
$$

---

**[(46)](ch03.md#eq:mono-ball-polynomial)** · §3.2 — *Вывод классического интеграла Римана и формулы Ньютона–Лейбница в макропределе масштаба $N$* · `eq:mono-ball-polynomial, eq:mono-ball-123`

$$
\begin{aligned}
    3\,V_{O_2}(3, N) &= 10\,N^3 + 15\,N^2 + 11\,N + 3, \\
    \bigl(V_{O_2}(3,1),\ V_{O_2}(3,2),\ V_{O_2}(3,3)\bigr) &= (13,\ 55,\ 147). \end{aligned} \tag{46}
$$

---

**[(47)](ch03.md#eq:mono-archimedes-limit)** · §3.2 — *Вывод классического интеграла Римана и формулы Ньютона–Лейбница в макропределе масштаба $N$* · `eq:mono-archimedes-limit`

$$
\lim_{N \to \infty} \frac{1}{10\,N^3} \sum_{k=1}^{N} S_k(3) \;=\; \lim_{N \to \infty} \frac{V_{O_2}(3, N) - 1}{10\,N^3} \;=\; \frac{1}{3} \;=\; \int_0^1 x^2\,\mathrm{d}x. \tag{47}
$$

*где:*

- $N$ — число радиальных координационных слоёв шара кубооктаэдра `[1, слоёв]`

- $S_1$ — мощность первой координационной сферы кубооктаэдра `[1, узлов]`

---

**[(48)](ch03.md#eq:mono-newton-leibniz)** · §3.2 — *Вывод классического интеграла Римана и формулы Ньютона–Лейбница в макропределе масштаба $N$* · `eq:mono-newton-leibniz, eq:mono-newton-leibniz-loop`

$$
\begin{aligned}
    \sum_{\varphi=a}^{b-1} \Delta F(\varphi) &= F(b) - F(a), \\
    \oint_{\mathbb{Z}_{512}} \Delta F(\varphi) &= 0. \end{aligned} \tag{48}
$$

---

**[(49)](ch03.md#eq:mono-diamond-no-zero-div)** · §3.3 — *Матричная алгебра над полем $\mathbb{Q}(i,\sqrt{d-1})$, башня производных отношения и кубатура Симпсона* · `eq:mono-diamond-no-zero-div, eq:mono-gauss-inv, eq:mono-quad-inv`

$$
\begin{aligned}
    2(C^2 + S^2) &= (C + S)^2 + (C - S)^2 \;\ge\; Q^2 \;\ge\; 1, \\
    \operatorname{gaussFieldInv}(X, Y, R) &= (R X,\; -R Y,\; X^2 + Y^2), \\
    \operatorname{quadFieldInv}_m(a, b, D) &= (D a,\; -D b,\; a^2 - m b^2). \end{aligned} \tag{49}
$$

---

**[(50)](ch03.md#eq:mono-quotient-numer-rec)** · §3.3 — *Матричная алгебра над полем $\mathbb{Q}(i,\sqrt{d-1})$, башня производных отношения и кубатура Симпсона* · `eq:mono-quotient-numer-rec, eq:mono-quotient-denom-prod, eq:mono-quotient-deriv-step`

$$
\begin{aligned}
    N_0(x) &= f(x), \qquad
    N_{n+1}(x) \;=\; N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \\
    G_n(x) &= \prod_{j=0}^n g(x+j) \;\ge\; 1, \\
    \bigl(N_n(x+1)\,G_n(x) &- N_n(x)\,G_n(x+1)\bigr)\,g(x) \;=\; N_{n+1}(x)\,G_n(x). \end{aligned} \tag{50}
$$

---

**[(51)](ch03.md#eq:mono-action-variation)** · §3.3 — *Матричная алгебра над полем $\mathbb{Q}(i,\sqrt{d-1})$, башня производных отношения и кубатура Симпсона* · `eq:mono-action-variation`

$$
\delta\mathcal{S} \;=\; P_1\,(D_w' - D_w)\,Q_2 \qquad \bigl(\delta\mathcal{S} = 0 \iff D_w' = D_w \text{ при } P_1, Q_2 \ge 1\bigr). \tag{51}
$$

---

**[(52)](ch03.md#eq:mono-belt-partition-d)** · §3.3 — *Матричная алгебра над полем $\mathbb{Q}(i,\sqrt{d-1})$, башня производных отношения и кубатура Симпсона* · `eq:mono-belt-partition-d, eq:mono-simpson-weights-d`

$$
\begin{aligned}
    \bigl(|Z_{-1}(d)|,\ |Z_0(d)|,\ |Z_{+1}(d)|\bigr) &= \bigl(2(d-1),\ 2(d-1)(d-2),\ 2(d-1)\bigr), \\
    \bigl(|Z_{-1}(d)|,\ |Z_0(d)| + w_0(d),\ |Z_{+1}(d)|\bigr) &= 2(d-1) \times (1,\ 4,\ 1). \end{aligned} \tag{52}
$$

---

**[(53)](ch03.md#eq:mono-scale-gate-cancel)** · §3.4 — *Сокращение масштаба этажа $K$, размерность Хаусдорфа $D_H$ и проективные операторы логарифма и рациональной степени на $\mathbb{Z}_{4Q}$* · `eq:mono-scale-gate-cancel, eq:mono-scale-action-inv`

$$
\begin{aligned}
    z_{\mathrm{drive}}^{(K)}\,D^{(1)} &\equiv z_{\mathrm{drive}}^{(1)}\,D^{(K)}, \\
    s_{\mathrm{floor}}(K) &= \Delta p(K)\cdot (K\,dh) \;=\; p_0\,dh \;=\; s_0. \end{aligned} \tag{53}
$$

*где:*

- $K$ — целочисленный коэффициент масштабирования макроэтажа `[1, безразм.]`

- $p_0$ — элементарный импульсный квант лестницы `[кг·м/с]`

- $s_0$ — элементарная ступень действия `[Дж·с]`

---

**[(54)](ch03.md#eq:mono-rotator-log2-homog)** · §3.4 — *Сокращение масштаба этажа $K$, размерность Хаусдорфа $D_H$ и проективные операторы логарифма и рациональной степени на $\mathbb{Z}_{4Q}$* · `eq:mono-rotator-log2-homog, eq:mono-rotator-exp2-homog`

$$
\begin{aligned}
    \operatorname{Log2}_{d,Q}(k,\mu) &:= d_{\mathrm{in}}(\square) |{\triangle}(d)|\,Q^2\bigl(k Q + \mathcal{S}_Q(\mu)\bigr) \nonumber \\
      &\quad + \mathcal{C}_Q(\mu)\mathcal{S}_Q(\mu)\Bigl(\bigl(|O_2(d)| - \mu_{\mathrm{vac}}(d)\bigr)Q + d\bigl(\mathcal{C}_Q(\mu) - \mathcal{S}_Q(\mu)\bigr)\Bigr), \\
    \operatorname{Exp2Mant}_{d,Q}(r) &:= d_{\mathrm{in}}(\square) |{\triangle}(d)|\,Q^2\,\mathcal{S}_Q(r) \nonumber \\
      &\quad - \mathcal{C}_Q(r)\mathcal{S}_Q(r)\Bigl(\bigl(|O_2(d)| - \mu_{\mathrm{vac}}(d)\bigr)Q - d\bigl(\mathcal{C}_Q(r) - \mathcal{S}_Q(r)\bigr)\Bigr). \end{aligned} \tag{54}
$$

---

**[(55)](ch03.md#eq:mono-rotator-log-cubic-homog)** · §3.4 — *Сокращение масштаба этажа $K$, размерность Хаусдорфа $D_H$ и проективные операторы логарифма и рациональной степени на $\mathbb{Z}_{4Q}$* · `eq:mono-rotator-log-cubic-homog, eq:mono-rotator-log-pow-values, eq:mono-rotator-hausdorff-inversion`

$$
\begin{aligned}
    \operatorname{Log2}_{d,KQ}(k, K\mu) &\equiv K^3\operatorname{Log2}_{d,Q}(k,\mu), \qquad
    \log_a(b) \;=\; \frac{\operatorname{Log2}_{d,Q}(b)}{\operatorname{Log2}_{d,Q}(a)}, \\
    \bigl(\log_2 3,\ \log_2 7,\ \log_3 13\bigr) &= \left(\frac{203}{128},\ \frac{359}{128},\ \frac{474}{203}\right), \qquad
    \bigl(\sqrt{2},\ \sqrt{3},\ 16^{3/4}\bigr) \;=\; \left(\frac{181}{128},\ \frac{111}{64},\ 8\right), \\
    \bigl(2^{203/128},\ \operatorname{round}(2^{359/128}),\ 3^{474/203}\bigr) &= (3,\ 7,\ 13). \end{aligned} \tag{55}
$$

---

## [Булева полнота Поста, редукция 3-SAT, конструктивные когомологии де Рама и барьеры внутренних вычислителей](ch04.md)

**[(56)](ch04.md#eq:mono-boolean-poles)** · §4.1 — *Функционально полный базис Поста на двух каналах $\mathbb{Z}_{512}$ и полиномиальная редукция 3-SAT* · `eq:mono-boolean-poles`

$$
\mathcal{C}_3(0) \;=\; +128 \quad (\text{булева истина } 1), \qquad
  \mathcal{C}_3(256) \;=\; -128 \quad (\text{булева ложь } 0). \tag{56}
$$

*где:*

- $\mathcal{C}_3$ — чётная проекция дискретной экспоненты Эйлера `[1, шаг фазы]`

- $Q_\square$ — четверть-период фазового кольца (амплитуда полюса 128) `[1, шаг фазы]`

---

**[(57)](ch04.md#eq:mono-pre-rotator-xor)** · §4.1 — *Функционально полный базис Поста на двух каналах $\mathbb{Z}_{512}$ и полиномиальная редукция 3-SAT* · `eq:mono-pre-rotator-xor`

$$
Q_\square(3)^2\,\mathcal{C}_3(\psi_1 + \psi_2 + \psi_3) \;\equiv\; \mathcal{C}_3(\psi_1)\,\mathcal{C}_3(\psi_2)\,\mathcal{C}_3(\psi_3). \tag{57}
$$

---

**[(58)](ch04.md#eq:mono-post-rotator-or-and)** · §4.1 — *Функционально полный базис Поста на двух каналах $\mathbb{Z}_{512}$ и полиномиальная редукция 3-SAT* · `eq:mono-post-rotator-or-and, eq:mono-post-rotator-and`

$$
\begin{aligned}
    q_{\mathrm{OR}}(\psi_1, \psi_2, \psi_3) &:= \mathrm{tdiv}\bigl(\Delta_{\mathrm{3SAT}}(\psi_1, \psi_2, \psi_3),\,512\bigr) \in \{0, 1\}, \\
    q_{\mathrm{AND}}(\psi_1, \psi_2, \psi_3) &:= \mathrm{tdiv}\Bigl(128 + \sum_{k=1}^3 \mathcal{C}_3(\psi_k),\,512\Bigr) \in \{0, 1\}. \end{aligned} \tag{58}
$$

---

**[(59)](ch04.md#eq:mono-3sat-sum-zero)** · §4.1 — *Функционально полный базис Поста на двух каналах $\mathbb{Z}_{512}$ и полиномиальная редукция 3-SAT* · `eq:mono-3sat-sum-zero`

$$
\sum_{m=1}^M q_{\mathrm{OR}}(\psi_{m,1}, \psi_{m,2}, \psi_{m,3}) \;=\; 0. \tag{59}
$$

---

**[(60)](ch04.md#eq:mono-3sat-7t-branching)** · §4.1 — *Функционально полный базис Поста на двух каналах $\mathbb{Z}_{512}$ и полиномиальная редукция 3-SAT* · `eq:mono-3sat-7t-branching`

$$
r(\Delta_{\mathrm{3SAT}}) \in \{-256,\ 0,\ +256\}, \qquad
    N_{\mathrm{branch}}(T) \;=\; (2^3 - 1)^T \;=\; 7^T \quad \bigl(7^3 = 343 \text{ при } T = 3\bigr). \tag{60}
$$

---

**[(61)](ch04.md#eq:mono-barrier-dirichlet)** · §4.2 — *Четыре барьера внутреннего вычислителя и встроенный блокнот Вернама Шеннона на $\mathbb{Z}_{512}$* · `eq:mono-barrier-dirichlet, eq:mono-barrier-blindness, eq:mono-barrier-horizon, eq:mono-barrier-backaction`

$$
\begin{aligned}
    B_2(3)\,V_{\mathrm{adv}} &= 72\,V_{\mathrm{adv}} \;<\; 72\,V_{O_2}(3, T) \qquad (\text{I. барьер ёмкости Дирихле}), \\
    K_P(3)\cdot |\mathcal{E}_{\mathrm{Heis}}(3)| &= 64 \times 81 \;=\; 5\,184 \;=\; 72^2 \qquad (\text{II. проекционная слепота } T\text{-слоя}), \\
    R_{\mathrm{cone}}(T + \Delta t) &= T + \Delta t \;\ge\; 2T \;>\; T \qquad (\text{III. горизонт скорости связи } c_0), \\
    \delta(d_1 r)_f &= 512\,\delta w_f \;\ne\; 0 \qquad (\text{IV. обратное действие при записи}). \end{aligned} \tag{61}
$$

*где:*

- $B_2(3)$ — двухтактовый битовый бюджет ячейки Верле (72 бита) `[1, бит]`

- $K_P$ — число подуровней мантиссы амплитуды (64) `[1, состояний]`

- $c_0$ — предельная тактовая скорость связи вдоль ребра кубооктаэдра `[м/с]`

---

**[(62)](ch04.md#eq:mono-vernam-entropy)** · §4.2 — *Четыре барьера внутреннего вычислителя и встроенный блокнот Вернама Шеннона на $\mathbb{Z}_{512}$* · `eq:mono-vernam-entropy`

$$
\Phi_f \;=\; (d_1 r)_f \;=\; 512\,w_f, \qquad
    H(M \mid T) \;=\; H(M), \tag{62}
$$

---

**[(63)](ch04.md#eq:mono-stokes-d1d0)** · §4.3 — *Матричный комплекс когомологий де Рама, формула Стокса и конечно-аддитивная мера* · `eq:mono-stokes-d1d0, eq:mono-chern-flux-512`

$$
\begin{aligned}
    (D_1 D_0\boldsymbol{\varphi})_f &\equiv 0, \\
    (D_1 \mathbf{r})_f &= -512\,(D_1\mathbf{q})_f \;=\; 512\,n_f \in 512\mathbb{Z}. \end{aligned} \tag{63}
$$

*где:*

- $D_0$ — матрица кограничного оператора градиента `[1, безразм.]`

- $D_1$ — матрица кограничного оператора ротора `[1, безразм.]`

- $D_2$ — матрица кограничного оператора дивергенции `[1, безразм.]`

---

**[(64)](ch04.md#eq:mono-gauss-d2d1)** · §4.3 — *Матричный комплекс когомологий де Рама, формула Стокса и конечно-аддитивная мера* · `eq:mono-gauss-d2d1`

$$
(D_2 D_1 \mathbf{e})_{\square^3} \;\equiv\; 0. \tag{64}
$$

---

**[(65)](ch04.md#eq:mono-nilpotent-inv)** · §4.3 — *Матричный комплекс когомологий де Рама, формула Стокса и конечно-аддитивная мера* · `eq:mono-nilpotent-inv, eq:mono-measure-additivity`

$$
\begin{aligned}
    \mathcal{M}^{-1} &= (I_4 + N_{\mathrm{nil}})^{-1} \;=\; I_4 - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 \qquad (N_{\mathrm{nil}}^3 = 0), \\
    V_{O_2}(3, T) &= 1 + \sum_{k=1}^T (10k^2 + 2). \end{aligned} \tag{65}
$$

---

## [Дискретная и непрерывная квантовая механика (ДКМ и НКМ), электродинамика Максвелла и граница применимости континуума](ch05.md)

**[(66)](ch05.md#eq:mono-quotient-remainder)** · §5.1 — *Алгебраическое происхождение корпускулярно-волнового дуализма и правила Борна* · `eq:mono-quotient-remainder, eq:mono-quotient-remainder-bounds`

$$
\begin{aligned}
  \delta &= \varphi_y - \varphi_x \;=\; 512\,q(\delta) + r(\delta), \\
  q(\delta) &\in \{-1, 0, +1\}, \qquad r(\delta) \in (-256, +256]. \end{aligned} \tag{66}
$$

---

**[(67)](ch05.md#eq:mono-born-bilinear)** · §5.1 — *Алгебраическое происхождение корпускулярно-волнового дуализма и правила Борна* · `eq:mono-born-bilinear, eq:mono-born-exact, eq:mono-born-prob`

$$
\begin{aligned}
  \Phi_{\mathrm{wave}}(\mu) &= \frac{Q_\square(3)\,\mu(\mathbf{x})\,\mu(\mathbf{x}-\mathbf{e})}{Q_\square(3)} \;=\; \mu^2, \\
  N_{\mathrm{clicks}}(\mu) &= \bigl|\bigl\{\varphi_{\mathrm{bg}} \in \{0,\dots,511\} \;\big|\; \varphi_{\mathrm{bg}} + \Phi_{\mathrm{wave}}(\mu) \ge 512\bigr\}\bigr| \;\equiv\; \mu^2 \;=\; |\psi|^2, \\
  P(\mu) &= \frac{N_{\mathrm{clicks}}(\mu)}{ N_{\mathrm{ring}} (3)} \;=\; \frac{\mu^2}{512}. \end{aligned} \tag{67}
$$

*где:*

- $Q_\square$ — четверть-период фазового кольца (квант грани 128) `[1, шаг фазы]`

- $N_{\mathrm{ring}}$ — полное число состояний фазового кольца (512) `[1, состояний]`

- $\psi$ — комплексная амплитуда волновой функции `[1, безразм.]`

---

**[(68)](ch05.md#eq:mono-heisenberg-lock)** · §5.2 — *Порог дискретности $\Delta\varphi_{\mathrm{disc}}$, уравнения Максвелла и граница применимости континуальной теории* · `eq:mono-heisenberg-lock`

$$
N_{\mathrm{ring}} (3) + \Delta\varphi_{\mathrm{seam}}(3) \;=\; 512 + 21 \;=\; 533 \;=\; 13 \times 41 \;=\; N_\varphi(3)\cdot \Delta\varphi_{\mathrm{disc}}(3). \tag{68}
$$

---

**[(69)](ch05.md#eq:mono-heisenberg-41)** · §5.2 — *Порог дискретности $\Delta\varphi_{\mathrm{disc}}$, уравнения Максвелла и граница применимости континуальной теории* · `eq:mono-heisenberg-41, eq:mono-heisenberg-quanta`

$$
\begin{aligned}
  \Delta\varphi_{\mathrm{disc}}(3) &= \frac{533}{13} \;=\; 41, \\
  \hat{n}_E(\Phi) &= \left\lfloor \frac{|\Phi|}{\Delta\varphi_{\mathrm{disc}}(3)} \right\rfloor \in \{0, 1, \dots, 6\}. \end{aligned} \tag{69}
$$

---

**[(70)](ch05.md#eq:mono-link-speed-c0)** · §5.2 — *Порог дискретности $\Delta\varphi_{\mathrm{disc}}$, уравнения Максвелла и граница применимости континуальной теории* · `eq:mono-link-speed-c0, eq:mono-tsirelson-bound`

$$
\begin{aligned}
    c_0 &= \sqrt{2}\,c, \qquad \kappa \;=\; \frac{c}{c_0} \;=\; \frac{1}{\sqrt{2}}, \\
    |\mathcal{S}_{\mathrm{prod}}| &\le \frac{1}{\kappa} \;=\; \sqrt{2}, \qquad
    |\mathcal{S}_{\mathrm{LHV}}| \;\le\; d - 1 \;=\; 2, \qquad
    \mathcal{S}_{\mathrm{CHSH}} \;=\; 4\kappa \;=\; 2\,\frac{c_0}{c} \;=\; 2\sqrt{2}. \end{aligned} \tag{70}
$$

*где:*

- $c_0$ — тактовая скорость связи вдоль диагонального ребра кубооктаэдра `[м/с]`

- $c$ — скорость света вдоль координатных осей `[м/с]`

- $\kappa$ — геометрический косинус проекции ребра кубооктаэдра на ось квадратной грани `[1, безразм.]`

---

**[(71)](ch05.md#eq:mono-ee-vi-balance)** · §5.2 — *Порог дискретности $\Delta\varphi_{\mathrm{disc}}$, уравнения Максвелла и граница применимости континуальной теории* · `eq:mono-ee-vi-balance, eq:mono-ee-max-power, eq:mono-ee-ortho-rectifier`

$$
\begin{aligned}
    V(\Delta\varphi) + I(\Delta\varphi) &= \mathcal{C}_3(\Delta\varphi) + \mathcal{S}_3(\Delta\varphi) \;\equiv\; 128 \;=\; Q_\square(3), \\
    P(\Delta\varphi) &= V(\Delta\varphi)\,I(\Delta\varphi) \;=\; (128 - \Delta\varphi)\,\Delta\varphi \;\le\; 64^2 \;=\; 4\,096, \\
    \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) &= 0, \qquad
    |\mathcal{C}_3(\varphi)| + |\mathcal{S}_3(\varphi)| \;\equiv\; 128. \end{aligned} \tag{71}
$$

---

**[(72)](ch05.md#eq:mono-spring-force-potential-defs)** · §5.3 — *Нелинейная механика маятника на произвольных углах, четыре режима упругости и предел усталостной выносливости металла* · `eq:mono-spring-force-potential-defs`

$$
F_{\mathrm{spring}}(k, \Delta\varphi) \;=\; k\,\mathcal{S}_3(\Delta\varphi), \qquad
  U_{\mathrm{spring}}(k, \Delta\varphi) \;=\; k\bigl(Q_\square(3) - \mathcal{C}_3(\Delta\varphi)\bigr), \qquad
  \Phi_{\mathrm{fric}}(\Delta\varphi) \;=\; \mathbf{1}_{\{|\Delta\varphi| \ge 41\}}\,\Delta\varphi, \tag{72}
$$

---

**[(73)](ch05.md#eq:mono-hooke-lossless)** · §5.3 — *Нелинейная механика маятника на произвольных углах, четыре режима упругости и предел усталостной выносливости металла* · `eq:mono-hooke-lossless, eq:mono-infinite-fatigue-endurance`

$$
\begin{aligned}
    F_{\mathrm{spring}}(1, \Delta\varphi) &= \Delta\varphi, \qquad
    U_{\mathrm{spring}}(1, \Delta\varphi) \;=\; \Delta\varphi, \qquad
    \Phi_{\mathrm{fric}}(\Delta\varphi) \;\equiv\; 0, \\
    D_{\mathrm{fatigue}}(N_{\mathrm{cycles}}, 40) &:= N_{\mathrm{cycles}}\cdot|\Phi_{\mathrm{fric}}(40)| \;\equiv\; 0 \qquad (\forall\,N_{\mathrm{cycles}} \in \mathbb{N}), \end{aligned} \tag{73}
$$

---

**[(74)](ch05.md#eq:mono-uts-peak-128)** · §5.3 — *Нелинейная механика маятника на произвольных углах, четыре режима упругости и предел усталостной выносливости металла* · `eq:mono-uts-peak-128`

$$
F_{\mathrm{spring}}(1, 128) \;=\; Q_\square(3) \;=\; 128 \;\ge\; F_{\mathrm{spring}}(1, \varphi) \quad (\forall\,\varphi \in \mathbb{Z}_{512}), \qquad
    \mathcal{C}_3(128) \;=\; 0. \tag{74}
$$

---

**[(75)](ch05.md#eq:mono-burgers-dislocation-jump)** · §5.3 — *Нелинейная механика маятника на произвольных углах, четыре режима упругости и предел усталостной выносливости металла* · `eq:mono-burgers-dislocation-jump`

$$
q_e(256) \;=\; 0 \;\longrightarrow\; q_e(257) \;=\; +1, \qquad
    w_f(0, 128, 256, 257) \;=\; +1, \qquad
    \mathcal{B}_f \;=\; 512. \tag{75}
$$

---

**[(76)](ch05.md#eq:mono-metal-velocity-scaling)** · §5.3 — *Нелинейная механика маятника на произвольных углах, четыре режима упругости и предел усталостной выносливости металла* · `eq:mono-metal-velocity-scaling`

$$
\sigma_{-1} = \frac{5\,E}{8\,192}, \qquad
    v_{-1} = \frac{5\,c_s}{8\,192}, \qquad
    \sigma_{\mathrm{B}} = \frac{E}{512}, \qquad
    v_{128} = \frac{c_s}{512}, \qquad
    v_{\mathrm{Karman}} = \frac{c_s}{256}. \tag{76}
$$

*где:*

- $\sigma_{-1}$ — предел неограниченной усталостной выносливости материала `[Па]`

- $\sigma_{\mathrm{B}}$ — предел прочности материала на растяжение `[Па]`

- $E$ — модуль упругости Юнга `[Па]`

- $c_s$ — продольная скорость звука в материале `[м/с]`

- $v_{\mathrm{Karman}}$ — критическая скорость ударного разрыва фон Кармана `[м/с]`

---

## [Калибровочная группа Стандартной модели, гравитационное преломление и космология](ch06.md)

**[(77)](ch06.md#eq:mono-c13-cliques)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-c13-cliques, eq:mono-c13-euler`

$$
\begin{aligned}
    \bigl(K_1(3),\ K_2(3),\ K_3(3),\ K_4(3),\ K_{\ge 5}(3)\bigr) &= (13,\ 36,\ 32,\ 8,\ 0), \\
    \chi(\mathcal{C}_{13}) \;=\; K_1 - K_2 + K_3 - K_4 &= 13 - 36 + 32 - 8 \;=\; 1 \;=\; \mu_{\mathrm{vac}}(3). \end{aligned} \tag{77}
$$

*где:*

- $\mathcal{C}_{13}$ — тринадцатиузловой кликовый комплекс причинного ядра `[1, безразм.]`

- $K_1$ — число вершинных 1-клик ядра (13) `[1, вершин]`

- $K_2$ — число рёберных 2-клик ядра (36) `[1, рёбер]`

- $K_3$ — число треугольных 3-клик ядра (32) `[1, граней]`

- $K_4$ — число тетраэдральных 4-клик ядра (8) `[1, тетраэдров]`

---

**[(78)](ch06.md#eq:mono-sm-gauge)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-sm-gauge`

$$
\dim\bigl(\mathfrak{u}(1) \oplus \mathfrak{su}(2) \oplus \mathfrak{su}(3)\bigr) \;=\; 1 + 3 + 8 \;=\; 12 \;=\; |N(3)|, \tag{78}
$$

---

**[(79)](ch06.md#eq:mono-su2-comm)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-su2-comm`

$$
[L_1, L_2] \;=\; L_3, \qquad
      [L_2, L_3] \;=\; L_1, \qquad
      [L_3, L_1] \;=\; L_2; \tag{79}
$$

---

**[(80)](ch06.md#eq:mono-su3-comm)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-su3-comm, eq:mono-su3-cartan`

$$
\begin{aligned}
      [E_{12}, E_{23}] &= E_{13}, \qquad
      [E_{12}, E_{21}] \;=\; H_1, \qquad
      [E_{23}, E_{32}] \;=\; H_2, \\
      [H_1, H_2] &= 0, \qquad
      \operatorname{Tr}(H_1) \;=\; \operatorname{Tr}(H_2) \;=\; 0. \end{aligned} \tag{80}
$$

---

**[(81)](ch06.md#eq:mono-mhat-97)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-mhat-97, eq:mono-alpha-fs`

$$
\begin{aligned}
    \widehat{M}(3) &= 1 + |O_2(3)|\cdot|{\triangle}(3)| \;=\; d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}(3)^2 \;=\; 4^2 + 9^2 \;=\; 97, \\
    \bigl\lfloor \alpha_{\mathrm{fs}}^{-1}(3) \bigr\rfloor &= \widehat{M}(3) + \bigl(\Delta\varphi_{\mathrm{disc}}(3) - 1\bigr) \;=\; 97 + 40 \;=\; 137 \;=\; Q_\square(3) + \mathrm{mod\_bits}(3). \end{aligned} \tag{81}
$$

---

**[(82)](ch06.md#eq:mono-alpha-4loop-den)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-alpha-4loop-den, eq:mono-alpha-4loop-num, eq:mono-alpha-4loop-fraction`

$$
\begin{aligned}
    \mathcal{D}_\alpha(d) &= \underbrace{\frac{\kappa_{\mathrm{geom}}}{\widehat{M}(d)}}_{k=1\ (K_2\text{-ребро})} \;+\; \underbrace{\frac{\kappa_{\mathrm{geom}}^2}{d_{\mathrm{out}}(V)\,\widehat{M}(d)^2}}_{k=2\ (K_3\text{-возвратный клин})} \;=\; \frac{\sqrt{2}}{2\,\widehat{M}(d)} + \frac{1}{2\bigl(|{\triangle}(d)|-1\bigr)\widehat{M}(d)^2}, \\
    \mathcal{N}_\alpha(d) &= 1 \;-\; \underbrace{\frac{2\kappa_{\mathrm{geom}}}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(V)\,\widehat{M}(d)^3}}_{k=3\ (\square\to K_4\text{ экранировка грани})} \;-\; \underbrace{\frac{|K_4(d)|}{d_{\mathrm{out}}(V)^2\,\widehat{M}(d)^4}}_{k=4\ (\text{замыкание }K_4)} \nonumber \\
    &= 1 - \frac{\sqrt{2}}{d_{\mathrm{in}}(\square)\bigl(|{\triangle}(d)|-1\bigr)\widehat{M}(d)^3} - \frac{|{\triangle}(d)|}{\bigl(|{\triangle}(d)|-1\bigr)^2\widehat{M}(d)^4}, \\
    \alpha_{\mathrm{fs}}^{-1}(d) &= \frac{\mathcal{N}_\alpha(d)}{\mathcal{D}_\alpha(d)}. \end{aligned} \tag{82}
$$

---

**[(83)](ch06.md#eq:mono-alpha-zsqrt2-coeffs)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-alpha-zsqrt2-coeffs, eq:mono-alpha-bnum, eq:mono-alpha-aden, eq:mono-alpha-bden`

$$
\begin{aligned}
    A_{\mathrm{num}}(3) &= \tfrac{1}{2}d_{\mathrm{in}}(\square)\bigl(|{\triangle}(3)|-1\bigr)\widehat{M}(3)^2 \;=\; 131\,726, \\
    B_{\mathrm{num}}(3) &= \tfrac{1}{2}d_{\mathrm{in}}(\square)\bigl(|{\triangle}(3)|-1\bigr)^2\widehat{M}(3)^3 \;=\; 89\,441\,954, \\
    A_{\mathrm{den}}(3) &= d_{\mathrm{in}}(\square)\Bigl(\bigl(|{\triangle}(3)|-1\bigr)^2\widehat{M}(3)^4 - |{\triangle}(3)|\Bigr) \;=\; 17\,351\,739\,044, \\
    B_{\mathrm{den}}(3) &= -\bigl(|{\triangle}(3)|-1\bigr)\widehat{M}(3) \;=\; -679, \end{aligned} \tag{83}
$$

---

**[(84)](ch06.md#eq:mono-alpha-codata)** · §6.1 — *Симплициальный комплекс $\mathcal{C}_{13}$, матричные коммутаторы алгебры Ли $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ и четырёхпетлевой вывод постоянной тонкой структуры $\alpha_{\mathrm{fs}}$* · `eq:mono-alpha-codata`

$$
\alpha_{\mathrm{fs}}^{-1}(3) \;=\; \frac{A_{\mathrm{den}}(3) + B_{\mathrm{den}}(3)\sqrt{2}}{A_{\mathrm{num}}(3) + B_{\mathrm{num}}(3)\sqrt{2}} \;=\; \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} \;=\; 137{,}035\,999\,187\dots \tag{84}
$$

*где:*

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры электромагнитного взаимодействия `[1, безразм.]`

- $\widehat{M}(3)$ — гауссов кулоновский модуль причинного ядра (97) `[1, состояний]`

- $\kappa$ — геометрический фактор проекции диагонального ребра `[1, безразм.]`

---

**[(85)](ch06.md#eq:mono-electron-13-partition)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-electron-13-partition`

$$
N_\varphi(3) \;=\; 1_{\mathrm{core}} \;+\; d_{\mathrm{in}}(V) \;+\; d_{\mathrm{same}}(V) \;+\; d_{\mathrm{out}}(V) \;=\; 1 + 1 + 4 + 7 \;=\; 13, \tag{85}
$$

---

**[(86)](ch06.md#eq:mono-quant-obs-12)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-quant-obs-12, eq:mono-quant-obs-34, eq:mono-quant-obs-56, eq:mono-quant-obs-78`

$$
\begin{aligned}
    \bigl(B_1(3),\ B_2(3)\bigr) &= \bigl(36 = K_2(\mathcal{C}_{13}),\ 72\bigr), \qquad
    \bigl(\mu_{\mathrm{vac}}(3),\ K_P(3)^2\bigr) \;=\; (1,\ 4\,096), \\
    \hat{n}_E(\Phi) &= \lfloor|\Phi|/41\rfloor \in \{0,\dots,6\}, \qquad
    q_e \in \{-1, 0, +1\}, \\
    (d_1 r)_f &= 512\,w_f, \qquad
    T_{\mathrm{spinor}} \;=\; 2\, N_{\mathrm{ring}} (3) \;=\; 1\,024 \leftrightarrow 4\pi, \\
    (q_u,\ q_d) &= \left(+\frac{2}{3},\ -\frac{1}{3}\right), \qquad
    D(\mathbf{x}) \in [8\,192,\ 833\times 8\,192], \qquad
    N_{\mathrm{pack}}(K) = K^3. \end{aligned} \tag{86}
$$

---

**[(87)](ch06.md#eq:mono-sm-atlas-preconditions)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-sm-atlas-preconditions`

$$
\kappa_{\mathrm{geom}}^2 \;=\; \frac{1}{2}, \qquad
  \delta_{\mathrm{pack}} \;=\; \frac{\kappa_{\mathrm{geom}}^2}{|O_2(3)|} \;=\; \frac{1}{24}, \qquad
  r_{\mathcal{M}} \;=\; \frac{\Delta\varphi_{\mathrm{disc}}(3)}{ N_{\mathrm{ring}} (3)} \;=\; \frac{41}{512}, \qquad
  \frac{v}{E_0} \;=\; r_{\mathcal{M}}^{-1/2}\,\alpha_{\mathrm{fs}}^{|{\triangle}(3)|}, \tag{87}
$$

---

**[(88)](ch06.md#eq:mono-pmns-angles)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-pmns-angles, eq:mono-pmns-23, eq:mono-pmns-13`

$$
\begin{aligned}
    \sin^2\theta_{12}^{\mathrm{PMNS}} &= \frac{d_{\mathrm{same}}(V)}{N_\varphi(3)} \;=\; \frac{4}{13}, \\
    \sin^2\theta_{23}^{\mathrm{PMNS}} &= \frac{d_{\mathrm{out}}(V)}{N_\varphi(3)} \;=\; \frac{7}{13}, \\
    \sin^2\theta_{13}^{\mathrm{PMNS}} &= \frac{1_{\mathrm{core}} + d_{\mathrm{in}}(V)}{S_3(3)} \;=\; \frac{2}{92} \;=\; \frac{1}{46}. \end{aligned} \tag{88}
$$

---

**[(89)](ch06.md#eq:mono-quarks-ud)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-quarks-ud, eq:mono-quarks-sc, eq:mono-quarks-scbt, eq:mono-ckm-params`

$$
\begin{aligned}
    \frac{m_u}{m_e} &= d_{\mathrm{in}}(\square) = 4, \qquad
    \frac{m_d}{m_e} = \mathrm{mod\_bits}(3) = 9, \qquad
    \left(\frac{m_u}{m_e}\right)^2 + \left(\frac{m_d}{m_e}\right)^2 = 97 = \widehat{M}(3), \\
    \frac{m_p}{m_s} &= S_1(3) - 2 = 10, \qquad
    \frac{m_c}{m_p} = \frac{d_{\mathrm{in}}(\square)}{d} = \frac{4}{3}, \\
    \frac{m_b}{\alpha_{\mathrm{fs}}\,v} &= \frac{d_{\mathrm{out}}(V)}{d} = \frac{7}{3}, \qquad
    \left(\frac{m_t^{(\mathrm{bare})}}{v}\right)^2 = \frac{1}{2}, \\
    \lambda_{\mathrm{CKM}} &= \frac{d_{\mathrm{out}}(E)\,d_{\mathrm{out}}(V)}{|O_2(3)|\,N_\varphi(3)} = \frac{35}{156}, \qquad
    A_{\mathrm{CKM}} = \frac{10}{12} = \frac{5}{6}, \qquad
    \bar{\rho} + i\bar{\eta} = \frac{4 + 9i}{26}. \end{aligned} \tag{89}
$$

---

**[(90)](ch06.md#eq:mono-nucleon-moments)** · §6.2 — *Структура 13-узлового ротора электрона, полное квантование восьми наблюдаемых и единый вихревой атлас Стандартной модели на кликах $\mathcal{C}_{13}$* · `eq:mono-nucleon-moments, eq:mono-weak-decays, eq:mono-muon-channels, eq:mono-neutron-channels, eq:mono-weinberg-dressed, eq:mono-bosons-hydrogen`

$$
\begin{aligned}
    \frac{\mu_p}{\mu_N} &= 3 - 5\delta_{\mathrm{pack}} = \frac{67}{24}, \qquad
    \frac{\mu_n}{\mu_N} = -2 + 2\delta_{\mathrm{pack}} = -\frac{23}{12}, \qquad
    \frac{\mu_p + \mu_n}{\mu_N} = 1 - 3\delta_{\mathrm{pack}} = \frac{7}{8}, \\
    \frac{m_n - m_p}{m_e} &= \frac{2\,|\mathcal{E}_{\mathrm{Heis}}(3)|}{K_P(3)} = \frac{81}{32} = 2{,}53125, \qquad
    g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi(3)} = \frac{5}{4} + \frac{1}{39} = \frac{199}{156}, \\
    N_{\mathrm{open}}(\mu) &= |O_2(3)|\cdot\bigl( N_{\mathrm{ring}} (3) - N_\varphi(3)\bigr) = 12 \times 499 = 5\,988, \\
    N_{\mathrm{open}}^{(\mathrm{tot})}(n) &= N_{\mathrm{HB}}(3)\cdot\bigl(|O_2(3)| - 1\bigr) = 63 \times 11 = 693, \qquad
    w_{\mathrm{ray}}(n) = \frac{N_{\mathrm{open}}^{(\mathrm{tot})}(n)}{|O_2(3)|} = \frac{693}{12} = \frac{231}{4}, \\
    \sin^2\theta_W^{(0)} &= \frac{d}{N_\varphi(3)} = \frac{3}{13}, \qquad
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi(3)} + \frac{\kappa_{\mathrm{geom}}^2\,\alpha_{\mathrm{fs}}}{|{\triangle}(3)|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16}, \\
    \frac{m_H^{(\mathrm{bare})}}{v} &= \frac{1}{2}, \qquad
    \frac{\mathrm{BE}_{\mathrm{H}}}{E_0} = \frac{\alpha_{\mathrm{fs}}^2}{2}\,\frac{m_e}{E_0} = \frac{\alpha_{\mathrm{fs}}^{11}}{4\,N_\varphi(3)\,r_{\mathcal{M}}^{1/2}}. \end{aligned} \tag{90}
$$

*где:*

- $m_e$ — масса покоя одетого электрона `[кг]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

- $E_0$ — элементарный энергетический квант лестницы `[Дж]`

---

**[(91)](ch06.md#eq:mono-gravity-denom-raw)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-gravity-denom-raw`

$$
D_{\mathrm{raw}}(\mathbf{x}) \;=\; \varepsilon(3) + Q_\square(3)\,\mu(\mathbf{x})^2 + \mu(\mathbf{x})\,\boldsymbol{\mu}(\mathbf{x})^{\mathsf{T}}\boldsymbol{\mathcal{C}}_3(\mathbf{x}) \tag{91}
$$

---

**[(92)](ch06.md#eq:mono-gravity-denom)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-gravity-denom`

$$
D(\mathbf{x}) \;=\; \mathbf{1}_{\{D_{\mathrm{raw}}(\mathbf{x}) \ge 1\}}\,D_{\mathrm{raw}}(\mathbf{x}) + \mathbf{1}_{\{D_{\mathrm{raw}}(\mathbf{x}) \le 0\}}\,\varepsilon(3) \;\ge\; 1 \tag{92}
$$

---

**[(93)](ch06.md#eq:mono-stasis-833)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-stasis-833`

$$
D_{\max}(3) \;=\; \bigl(1 + N_\varphi(3)\cdot K_P(3)\bigr)\,\varepsilon(3) \;=\; (1 + 13\times 64)\times 8\,192 \;=\; 833 \times 8\,192 \;=\; 6\,823\,936, \tag{93}
$$

---

**[(94)](ch06.md#eq:mono-zero-dark-residual)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-zero-dark-residual`

$$
D(\mathbf{x}) \;=\; \underbrace{\varepsilon(3) + Q_\square(3)\,\mu(\mathbf{x})^2 + Q_\square(3)\,\mu(\mathbf{x})\sum_{\mathbf{e}\in O_2(3)}\mu(\mathbf{x}-\mathbf{e})}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{\mathbf{e}\in O_2(3)}\mu(\mathbf{x})\mu(\mathbf{x}-\mathbf{e})\,|A_{\mathbf{x},\mathbf{x}-\mathbf{e}}|}_{\delta K(\mathbf{x})}. \tag{94}
$$

---

**[(95)](ch06.md#eq:mono-vacuum-halo-impedance)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-vacuum-halo-impedance`

$$
D_{\mathrm{vac}}(\mathbf{x}) \;=\; 9\,856 \;-\; \sum_{\mathbf{e}\in O_2(3)} |A_{\mathbf{x},\mathbf{x}-\mathbf{e}}|, \tag{95}
$$

---

**[(96)](ch06.md#eq:mono-voronoi-halo-16-3)** · §6.3 — *Гравитация как преломление на импедансе ворот без сингулярности деления на нуль, ряд сферического сжатия и фазы коры нейтронных звёзд* · `eq:mono-voronoi-halo-16-3, eq:mono-voronoi-halo-19-3`

$$
\begin{aligned}
    \frac{\Omega_{\mathrm{halo}}}{\Omega_b} &= \frac{W_{\mathrm{halo}}(3)}{W_{\mathrm{core}}(3)} \;=\; \frac{2\,|{\triangle}(3)|}{d} \;=\; \frac{2^{d_{\mathrm{in}}(\square)}}{d} \;=\; \frac{16}{3} \;\approx\; 5{,}3333, \\
    \frac{\Omega_{\mathrm{halo}} + \Omega_b}{\Omega_b} &= \frac{W_{\mathrm{halo}}(3) + W_{\mathrm{core}}(3)}{W_{\mathrm{core}}(3)} \;=\; \frac{16 + 3}{3} \;=\; \frac{19}{3} \;=\; \frac{N_\varphi(3) + |\square(3)|}{d} \;\approx\; 6{,}3333, \end{aligned} \tag{96}
$$

---

## [Атомные и ядерные оболочки кубооктаэдра, планетогенез по шести зонам диска, тождества Безу на $\mathbb{Z}_{512}$, сверхпроводимость и когерентный коллапс барьера](ch07.md)

**[(97)](ch07.md#eq:mono-periodic-limits-chain)** · §7.1 — *Периодическая система до восьмого периода, четыре физических предела, двухсферный перенос урана на остров стабильности, планетогенез и четыре тождества Безу* · `eq:mono-periodic-limits-chain`

$$
\begin{aligned}
    Z(\mathrm{Pb}) = 82 &< Z(\mathrm{U}) = 92 < Z(\mathrm{Fl}) = 114 < Z(\mathrm{Og}) = 118 < Z(\mathrm{Ubn}) = 120 \nonumber \\
    &< Z_{\mathrm{Dirac}}^{(0)} = 123 < Z_{\mathrm{fiss}} = 126 < Z_{\mathrm{Feyn}} = 137 < Z_{\mathrm{QED}} = 172 < N_{\mathrm{island}} = 184. \end{aligned} \tag{97}
$$

---

**[(98)](ch07.md#eq:mono-hot-fusion-119)** · §7.1 — *Периодическая система до восьмого периода, четыре физических предела, двухсферный перенос урана на остров стабильности, планетогенез и четыре тождества Безу* · `eq:mono-hot-fusion-119, eq:mono-hot-fusion-120, eq:mono-uranium-transfer-184`

$$
\begin{aligned}
    Z(\mathrm{Ti}_{22}) + Z(\mathrm{Bk}_{97}) &= Z(\mathrm{V}_{23}) + Z(\mathrm{Cm}_{96}) \;=\; 119, \\
    Z(\mathrm{Ti}_{22}) + Z(\mathrm{Cf}_{98}) &= Z(\mathrm{Cr}_{24}) + Z(\mathrm{Cm}_{96}) \;=\; Z(\mathrm{Fe}_{26}) + Z(\mathrm{Pu}_{94}) \;=\; 120, \\
    2\,N\bigl(^{238}_{92}\mathrm{U}_{146}\bigr) - 2\,\bigl(S_1(3) + S_2(3)\bigr) &= 292 - 108 \;=\; 184 \;=\; 2\,S_3(3) \;=\; N_{\mathrm{island}}(3). \end{aligned} \tag{98}
$$

*где:*

- $S_1$ — первая координационная сфера кубооктаэдра (12 узлов) `[1, нуклонов]`

- $S_2(3)$ — вторая координационная сфера кубооктаэдра (42 узла) `[1, нуклонов]`

- $S_3(3)$ — третья координационная сфера кубооктаэдра (92 узла) `[1, нуклонов]`

---

**[(99)](ch07.md#eq:mono-four-bezout)** · §7.1 — *Периодическая система до восьмого периода, четыре физических предела, двухсферный перенос урана на остров стабильности, планетогенез и четыре тождества Безу* · `eq:mono-four-bezout, eq:mono-bezout-au197, eq:mono-bezout-au79, eq:mono-bezout-pu94`

$$
\begin{aligned}
    25 \times 41 - 2 \times 512 &= 1025 - 1024 = 1, \\
    197 \times 13 - 5 \times 512 &= 2561 - 2560 = 1, \\
    417 \times 97 - 79 \times 512 &= 40\,449 - 40\,448 = 1, \\
    183 \times 263 - 94 \times 512 &= 48\,129 - 48\,128 = 1. \end{aligned} \tag{99}
$$

---

**[(100)](ch07.md#eq:mono-huckel-ring-phase)** · §7.2 — *Седло химической связи, закон Гесса, правила симметрии, спаривание Купера и коллапс барьера* · `eq:mono-huckel-ring-phase`

$$
\Phi_{\mathrm{ring}}(N_\pi) \;\equiv\; Q_\square(3)\,N_\pi + \Phi_{\mathrm{Pauli}}(3) \;\equiv\; 128\,N_\pi + 256 \pmod{512}
    \quad\Longrightarrow\quad
    \begin{cases}
      \mathcal{C}_3(0) = +128 & (N_\pi = 4n + 2), \\
      \mathcal{C}_3(256) = -128 & (N_\pi = 4n),
    \end{cases} \tag{100}
$$

---

**[(101)](ch07.md#eq:mono-cooper-odd-cancel)** · §7.2 — *Седло химической связи, закон Гесса, правила симметрии, спаривание Купера и коллапс барьера* · `eq:mono-cooper-odd-cancel, eq:mono-cooper-revival`

$$
\begin{aligned}
    \mathcal{S}_3(\Delta\varphi) + \mathcal{S}_3(-\Delta\varphi) &\equiv 0, \\
    \mathcal{C}_3\bigl(2\,\Phi_{\mathrm{Pauli}}(3)\bigr) &= \mathcal{C}_3(512) \;=\; +128, \end{aligned} \tag{101}
$$

---

**[(102)](ch07.md#eq:mono-acoh-139)** · §7.2 — *Седло химической связи, закон Гесса, правила симметрии, спаривание Купера и коллапс барьера* · `eq:mono-acoh-139, eq:mono-acoh-cs`

$$
\begin{aligned}
    A_{\mathrm{coh}}(3) &= Q_\square(3) + |N(3)| - 1 \;=\; 128 + 11 \;=\; 139, \\
    \bigl(\mathcal{C}_3(139),\ \mathcal{S}_3(139)\bigr) &= (-11,\ +117), \end{aligned} \tag{102}
$$

---

**[(103)](ch07.md#eq:mono-587-collapse)** · §7.2 — *Седло химической связи, закон Гесса, правила симметрии, спаривание Купера и коллапс барьера* · `eq:mono-587-collapse`

$$
\left\lfloor \frac{D_{\max}(3)}{D_{\mathrm{coh}}(3)} \right\rfloor \;=\; \left\lfloor \frac{6\,823\,936}{11\,616} \right\rfloor \;=\; 587 \;=\; 512 + 3 \times 25 \;=\;  N_{\mathrm{ring}} (3) + d\cdot d_{\mathrm{out}}(E)^2. \tag{103}
$$

*где:*

- $Q_\square$ — четверть-период фазового кольца (седло реакции 128) `[1, шаг фазы]`

- $\Phi_{\mathrm{Pauli}}$ — полупериодный антиподальный сдвиг Паули (256) `[1, шаг фазы]`

- $N_{\mathrm{ring}}$ — полный период фазового кольца (512) `[1, шаг фазы]`

---

## [Молекулярная биофизика, планетарные фотонные окна, генетический код ДНК, фолдинг белков и морфогенез](ch08.md)

**[(104)](ch08.md#eq:mono-nhb-63)** · §8.1 — *Делитель водородной связи $N_{\mathrm{HB}}(3)$ и три планетарных фотонных окна* · `eq:mono-nhb-63`

$$
N_{\mathrm{HB}}(3) \;=\; K_P(3) - \mu_{\mathrm{vac}}(3) \;=\; 64 - 1 \;=\; 63 \;=\; 7 \times 9 \;=\; d_{\mathrm{out}}(V)\cdot \mathrm{mod\_bits}(3). \tag{104}
$$

*где:*

- $N_{\mathrm{HB}}(3)$ — безразмерный делитель энергии водородной связи `[1, безразм.]`

- $K_P$ — мантисса амплитуды (64) `[1, состояний]`

- $\mu_{\mathrm{vac}}$ — неделимый вакуумный квант амплитуды (1) `[1, безразм.]`

---

**[(105)](ch08.md#eq:mono-three-bio-windows)** · §8.1 — *Делитель водородной связи $N_{\mathrm{HB}}(3)$ и три планетарных фотонных окна* · `eq:mono-three-bio-windows`

$$
\Bigl(\widehat{\Lambda}_{\mathrm{soft}}^{(-1)},\ \widehat{\Lambda}_{\mathrm{soft}}^{(0)},\ \widehat{\Lambda}_{\mathrm{soft}}^{(+1)}\Bigr)
    \;=\; 63 \times (7,\ 2,\ 1) \;=\; (441,\ 126,\ 63),
    \qquad
    \Bigl[\widehat{\Lambda}_{13}^{(0)},\ \widehat{\Lambda}_{8}^{(0)}\Bigr]
    \;=\; \left[\frac{2 N_{\mathrm{HB}}(3)}{N_\varphi(3)},\ \frac{2 N_{\mathrm{HB}}(3)}{|{\triangle}(3)|}\right]
    \;=\; \left[\frac{126}{13},\ \frac{63}{4}\right], \tag{105}
$$

---

**[(106)](ch08.md#eq:mono-bio-backbones)** · §8.1 — *Делитель водородной связи $N_{\mathrm{HB}}(3)$ и три планетарных фотонных окна* · `eq:mono-bio-backbones, eq:mono-bio-aromatics`

$$
\begin{aligned}
    Z(\mathrm{C}) + Z(\mathrm{N}) &= Z(\mathrm{B}) + Z(\mathrm{O}) \;=\; 13 \;=\; N_\varphi(3), \qquad
    Z(\mathrm{SiN}) \;=\; 14 + 7 \;=\; 21 \;=\; \frac{S_2(3)}{2}, \\
    Z(\mathrm{C_6H_6}) &= Z(\mathrm{B_3N_3H_6}) \;=\; 42 \;=\; S_2(3). \end{aligned} \tag{106}
$$

---

**[(107)](ch08.md#eq:mono-cortical-column-chi)** · §8.1 — *Делитель водородной связи $N_{\mathrm{HB}}(3)$ и три планетарных фотонных окна* · `eq:mono-cortical-column-chi`

$$
\chi_{\mathrm{col}}(3) \;=\; E - V - K_P(3) \;=\; 147 - 42 - 64 \;=\; 41 \;=\; \Delta\varphi_{\mathrm{disc}}(3). \tag{107}
$$

---

## [Бесфононный кремниевый гетеропереход, общая конструкция предела по счётным моноидам стадий и гёделевская неизбежность лабораторного арбитража](ch09.md)

**[(108)](ch09.md#eq:mono-tetracene-128-lock)** · §9.1 — *Бесфононный кремниевый гетеропереход, барьер оболочечной пассивации и вычисления без тепла Ландауэра* · `eq:mono-tetracene-128-lock, eq:mono-tetracene-128-cs`

$$
\begin{aligned}
    Z(\mathrm{C_{18}H_{12}}) + Z(\mathrm{O}) &= 120 + 8 \;=\; 128 \;=\; Q_\square(3), \\
    \bigl(\mathcal{C}_3(128),\ \mathcal{S}_3(128)\bigr) &= (0,\ +128). \end{aligned} \tag{108}
$$

---

**[(109)](ch09.md#eq:mono-882-masons-stothers)** · §9.1 — *Бесфононный кремниевый гетеропереход, барьер оболочечной пассивации и вычисления без тепла Ландауэра* · `eq:mono-882-masons-stothers`

$$
Z(\mathrm{AlO_4})^2 = 2\,025 \;<\; P_{\mathrm{Pauli}}(3) = 2\,048 \;<\; 2\,116 = Z(\mathrm{SiO_4})^2,
    \qquad
    T_{\mathrm{Fresnel}}(3) = \frac{|{\triangle}(3)|\,d_{\mathrm{in}}(\square)\,\mathrm{mod\_bits}(3)}{\bigl(\mathrm{mod\_bits}(3) + |{\triangle}(3)|\bigr)^2} = \frac{288}{289}. \tag{109}
$$

*где:*

- $Q_\square$ — четверть-период фазового кольца (седло 128) `[1, электронов]`

- $P_{\mathrm{Pauli}}(3)$ — полупорог плотности состояний тетраэдра Паули (2048) `[1, состояний]`

- $T_{\mathrm{Fresnel}}(3)$ — коэффициент прохождения согласованного окна Френеля `[1, безразм.]`

---

**[(110)](ch09.md#eq:mono-radiation-shield-833)** · §9.1 — *Бесфононный кремниевый гетеропереход, барьер оболочечной пассивации и вычисления без тепла Ландауэра* · `eq:mono-radiation-shield-833`

$$
D_{\mathrm{shield,\max}}(3) \;=\; 833\,\varepsilon(3) \;=\; 6\,823\,936,
      \qquad
      \left\lfloor\frac{K_P(3)\,z_{\mathrm{rad}}}{D_{\mathrm{shield,\max}}(3)}\right\rfloor \;<\; 41
      \;\;\Longrightarrow\;\;
      \Phi_{\mathrm{scatter}}(z_{\mathrm{rad}}) \;=\; 0,
      \quad
      \hat{n}_E\bigl(\Phi_{\mathrm{scatter}}(z_{\mathrm{rad}})\bigr) \;=\; 0, \tag{110}
$$

---

**[(111)](ch09.md#eq:mono-malcev-congruence)** · §9.2 — *Общий оператор предела по счётным моноидам стадий, проективные башни Мальцева и двусторонняя эквивалентность носителей $\mathcal{M}$ и $\mathcal{T}$* · `eq:mono-malcev-congruence`

$$
x \equiv_{\ker\pi} x' \;\land\; y \equiv_{\ker\pi} y' \quad\Longrightarrow\quad (x \star_A y) \equiv_{\ker\pi} (x' \star_A y') \;\land\; \bigl(\mathrm{rel}_A(x) \leftrightarrow \mathrm{rel}_A(x')\bigr), \tag{111}
$$

---

**[(112)](ch09.md#eq:mono-elementary-equivalence)** · §9.2 — *Общий оператор предела по счётным моноидам стадий, проективные башни Мальцева и двусторонняя эквивалентность носителей $\mathcal{M}$ и $\mathcal{T}$* · `eq:mono-elementary-equivalence`

$$
\forall\varphi \in \mathrm{Formula}, \qquad \bigl(\forall y \in M_{\mathrm{ext}},\ (M_{\mathrm{ext}}, y) \models \varphi\bigr) \;\Longleftrightarrow\; \bigl(\forall m \in M_{\mathrm{base}},\ (M_{\mathrm{base}}, m) \models \varphi\bigr). \tag{112}
$$

---

**[(113)](ch09.md#eq:mono-tower-stabilization)** · §9.2 — *Общий оператор предела по счётным моноидам стадий, проективные башни Мальцева и двусторонняя эквивалентность носителей $\mathcal{M}$ и $\mathcal{T}$* · `eq:mono-tower-stabilization`

$$
\mathrm{obs}_0\bigl(\Pi_{n\to 0}(x_n)\bigr) \;=\; \mathrm{obs}_n(x_n) \qquad \forall\,n\in\mathbb{N},\ \forall\,x_n\in M_n. \tag{113}
$$

---

**[(114)](ch09.md#eq:mono-kernel-annihilation)** · §9.2 — *Общий оператор предела по счётным моноидам стадий, проективные башни Мальцева и двусторонняя эквивалентность носителей $\mathcal{M}$ и $\mathcal{T}$* · `eq:mono-kernel-annihilation, eq:mono-boundary-telescoping`

$$
\begin{aligned}
    D_1\bigl(\mathbf{r} + D_0(\delta\boldsymbol{\chi})\bigr) &\equiv D_1\mathbf{r}, \qquad
    D_2\bigl(\mathbf{n} + D_1(\delta\mathbf{q})\bigr) \;\equiv\; D_2\mathbf{n}, \\
    \sum_{k=0}^{N-1}\bigl(F(k+1) - F(k)\bigr) &= F(N) - F(0). \end{aligned} \tag{114}
$$

---

**[(115)](ch09.md#eq:mono-bracket-squeeze)** · §9.2 — *Общий оператор предела по счётным моноидам стадий, проективные башни Мальцева и двусторонняя эквивалентность носителей $\mathcal{M}$ и $\mathcal{T}$* · `eq:mono-bracket-squeeze`

$$
L_w \le X \le U_w \;\land\; U_w - L_w = 0 \quad\Longrightarrow\quad L_w \;=\; X \;=\; U_w. \tag{115}
$$

---

**[(116)](ch09.md#eq:mono-lawvere-godel-tarski)** · §9.3 — *Конструктивная непротиворечивость, диагональная лемма Гёделя и теорема Тарского* · `eq:mono-lawvere-godel-tarski, eq:mono-tarski-undefinability`

$$
\begin{aligned}
    \mathrm{eval}(p, p) &\ne \mathrm{oracle}(p) \qquad (\forall\,p), \\
    \mathrm{internalEval}\bigl(c,\, \mathrm{sub}(c, c)\bigr) &\not\Longleftrightarrow \mathrm{oracleModels}\bigl(\mathrm{sub}(c, c)\bigr). \end{aligned} \tag{116}
$$

---
