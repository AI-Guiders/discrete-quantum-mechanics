# Указатель формул

Полный указатель всех **25** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Побитовый паспорт элементарной ячейки $V_P$ и целочисленное кольцо $\mathbb{Z}_{512}[i]^2$](ch03.md)

**[(1)](ch03.md#eq:compute-bv-budget)** · Ch. 3 · `eq:compute-bv-budget`

$$
\begin{aligned}
   B_V &= \frac{2\pi}{\ln 2} \approx 9{,}06472\ \mathrm{бит}
  \quad\Longrightarrow\quad
  \mathrm{mod\_bits} = \lfloor B_V \rfloor = 9\ \mathrm{бит},\\
   N_{\mathrm{ring}} &= 2^{\mathrm{mod\_bits}} = 512.
\end{aligned} \tag{1}
$$

---

**[(2)](ch03.md#eq:compute-16bit-word)** · §3.1 — *Разбиение 9-битного регистра и 16-битное слово полуспинора* · `eq:compute-16bit-word`

$$
\mathrm{mod\_bits} + \mathrm{frac\_bits} + 1_{\mathrm{occupancy}} = 9 + 6 + 1 = 16\ \mathrm{бит} = 2\, N_{\mathrm{hier}} . \tag{2}
$$

---

## [Обратимая схема второго порядка («лягушка») в модулярной арифметике $\mathbb{Z}_{512}[i]^2$](ch04.md)

**[(3)](ch04.md#eq:compute-leapfrog-forward)** · Ch. 4 · `eq:compute-leapfrog-forward`

$$
Z(\tau +  \Delta t ) \;\equiv\; \bigl(2\,Z(\tau) + \lfloor\mathcal{N}(Z(\tau))\rfloor - Z(\tau -  \Delta t )\bigr) \pmod{ N_{\mathrm{ring}} } \tag{3}
$$

---

**[(4)](ch04.md#eq:compute-leapfrog-inverse)** · Ch. 4 · `eq:compute-leapfrog-inverse`

$$
Z(\tau -  \Delta t ) \;\equiv\; \bigl(2\,Z(\tau) + \lfloor\mathcal{N}(Z(\tau))\rfloor - Z(\tau +  \Delta t )\bigr) \pmod{ N_{\mathrm{ring}} }. \tag{4}
$$

---

## [Аппаратная реализация: отличие от архитектуры фон Неймана и отображение на GPU/FPGA/ASIC](ch05.md)

**[(5)](ch05.md#eq:compute-kernel-degeneracy)** · §5.1 — *Разделение классов сложности $\mathrm{P}$ и $\mathrm{NP}$ между микроуровнем $M$ и проектором $\mathcal{B}$: почему криптографическая стойкость не зависит от гипотезы $\mathrm{P}\neq\mathrm{NP}$* · `eq:compute-kernel-degeneracy`

$$
\bigl|\mathcal{B}^{-1}(Y)\bigr| \;\sim\; 2^{\lfloor B_V \rfloor R^3} = 512^{R^3} \gg 1. \tag{5}
$$

---

**[(6)](ch05.md#eq:compute-cascade-det-and-inverse)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-cascade-det-and-inverse`

$$
T_{\mathrm{cascade}} =
    \begin{pmatrix}
      1 & 4 & 2 & 0 \\
      0 & 2 & 2 & 1 \\
      0 & 0 & 4 & 0 \\
      0 & 0 & 0 & 3
    \end{pmatrix},
    \qquad
    \mathrm{diag}\bigl(24\,T_{\mathrm{cascade}}^{-1}\bigr)
    = \bigl(24,\; 12,\; 6,\; 8\bigr)
    = \bigl(|E|,\; |V|,\; |\square|,\; |\triangle|\bigr). \tag{6}
$$

---

**[(7)](ch05.md#eq:compute-nilpotent-generator)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-nilpotent-generator`

$$
N_{\mathrm{nil}} =
    \begin{pmatrix}
      0 & 2 & 1/2 & 0 \\
      0 & 0 & 1/2 & 1/3 \\
      0 & 0 & 0 & 0 \\
      0 & 0 & 0 & 0
    \end{pmatrix},
    \qquad
    N_{\mathrm{nil}}^2 =
    \begin{pmatrix}
      0 & 0 & 1 & 2/3 \\
      0 & 0 & 0 & 0 \\
      0 & 0 & 0 & 0 \\
      0 & 0 & 0 & 0
    \end{pmatrix},
    \qquad
    N_{\mathrm{nil}}^d = N_{\mathrm{nil}}^3 \equiv 0. \tag{7}
$$

---

**[(8)](ch05.md#eq:compute-forward-inverse-channel-polynomials)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-forward-inverse-channel-polynomials`

$$
\begin{aligned}
    M_{\mathrm{chan}}^{+m} &= I_4 + m\,N_{\mathrm{nil}} + \binom{m}{2} N_{\mathrm{nil}}^2 =
    \begin{pmatrix}
      1 & 2m & \frac{m^2}{2} & \frac{m(m-1)}{3} \\
      0 & 1 & \frac{m}{2} & \frac{m}{3} \\
      0 & 0 & 1 & 0 \\
      0 & 0 & 0 & 1
    \end{pmatrix},\\
    M_{\mathrm{chan}}^{-m} &= I_4 - m\,N_{\mathrm{nil}} + \binom{m+1}{2} N_{\mathrm{nil}}^2 =
    \begin{pmatrix}
      1 & -2m & \frac{m^2}{2} & \frac{m(m+1)}{3} \\
      0 & 1 & -\frac{m}{2} & -\frac{m}{3} \\
      0 & 0 & 1 & 0 \\
      0 & 0 & 0 & 1
    \end{pmatrix}.
  \end{aligned} \tag{8}
$$

---

**[(9)](ch05.md#eq:compute-shell-channel-partition-sum)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-shell-channel-partition-sum`

$$
\begin{aligned}
    \mathbf{n}_k &= \mathbf{n}_1\,M_{\mathrm{chan}}^{\,k-1} = \bigl(12,\; 24m,\; 6m^2,\; 4m(m-1)\bigr),\\
    N_{\mathrm{shell}}(k) &= 12 + 24m + 6m^2 + 4m(m-1) = 10(m+1)^2 + 2 = 10k^2 + 2,
  \end{aligned} \tag{9}
$$

---

**[(10)](ch05.md#eq:compute-vortex-cascade-23)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-vortex-cascade-23`

$$
\bigl(N_{\mathrm{nil}}^2\bigr)_{V\to\triangle} = N_{V\to E}\,N_{E\to\triangle} = 2\times\frac{1}{3} = \frac{2}{3} = \frac{d-1}{d}, \tag{10}
$$

---

**[(11)](ch05.md#eq:compute-gas-gamma-prandtl)** · §5.2 — *Четырёхканальный нильпотентный каскад кубооктаэдра $M_{\mathrm{chan}} = I_4 + N_{\mathrm{nil}}$ ($N_{\mathrm{nil}}^3 \equiv 0$) в приборостроении и газовой динамике* · `eq:compute-gas-gamma-prandtl`

$$
\begin{aligned}
    \gamma(f) &= \frac{f + (d-1)}{f} \in \left\{\frac{5}{3},\; \frac{7}{5},\; \frac{4}{3},\; \frac{9}{7}\right\},\\
    \mathrm{Pr}(\gamma) &= \frac{d_{\mathrm{in}}(\square)\,\gamma}{\mathrm{mod\_bits}\,\gamma - d_{\mathrm{out}}(E)} = \frac{4\gamma}{9\gamma - 5}
    \in \left\{\frac{d-1}{d} = \frac{2}{3},\; \frac{2d_{\mathrm{out}}(V)}{N_\varphi + |\square|} = \frac{14}{19},\; \frac{2 N_{\mathrm{hier}} }{N_{\mathrm{shell}}(2)/2} = \frac{16}{21}\right\},
  \end{aligned} \tag{11}
$$

---

**[(12)](ch05.md#eq:compute-heisenberg-deadband-81)** · §5.3 — *Строгая локализация квантовой механики на $M$-слое: мёртвая зона затвора–Ньютона $81 = 3^4$, фазовое зеркало Паули $256$ тактов и демаркация границ применимости* · `eq:compute-heisenberg-deadband-81`

$$
\begin{aligned}
    N_{\mathrm{deadband}} &= 2\Delta\varphi_{\mathrm{disc}} - 1 = 2\times 41 - 1 = 81 = 3^4 = d^{\,d_{\mathrm{in}}(\square)},\\
    N_{\mathrm{active}} &=  N_{\mathrm{ring}} - N_{\mathrm{deadband}} = 512 - 81 = 431.
  \end{aligned} \tag{12}
$$

---

**[(13)](ch05.md#eq:compute-pauli-local-mirror)** · §5.3 — *Строгая локализация квантовой механики на $M$-слое: мёртвая зона затвора–Ньютона $81 = 3^4$, фазовое зеркало Паули $256$ тактов и демаркация границ применимости* · `eq:compute-pauli-local-mirror`

$$
Z_{\mathrm{next}}(x) = 2Z_{\mathrm{curr}}(x) - Z_{\mathrm{past}}(x) + \delta Z_{\mathrm{Pauli}}(x)
    = 2Z_{\mathrm{curr}}(x) - Z_{\mathrm{past}}(x) - 2Z_{\mathrm{curr}}(x) \equiv -Z_{\mathrm{past}}(x). \tag{13}
$$

---

**[(14)](ch05.md#eq:compute-cauchy-and-fqhe)** · §5.3 — *Строгая локализация квантовой механики на $M$-слое: мёртвая зона затвора–Ньютона $81 = 3^4$, фазовое зеркало Паули $256$ тактов и демаркация границ применимости* · `eq:compute-cauchy-and-fqhe`

$$
\nu_{\mathrm{FQHE}} = \frac{p}{2p+1} \in \left\{\frac{d_{\mathrm{in}}(V)}{d},\; \frac{d-1}{d_{\mathrm{out}}(E)},\; \frac{d}{d_{\mathrm{out}}(V)}\right\}
    = \left\{\frac{1}{3},\; \frac{2}{5},\; \frac{3}{7}\right\}. \tag{14}
$$

---

**[(15)](ch05.md#eq:compute-weyl-schwinger-pq)** · §5.4 — *Конструктивное разрешение пяти открытых проблем программы Г. ’т Хоофта (CAI/CAT) в модели ГЦК на кольце $\mathbb{Z}_{512}[i]^2$* · `eq:compute-weyl-schwinger-pq`

$$
\hat{U}_Q \hat{V}_P = e^{-2\pi i / K_P}\, \hat{V}_P \hat{U}_Q, \qquad K_P = 2^{\mathrm{frac\_bits}} = 64, \tag{15}
$$

---

## [Обработка результатов измерений](ch07.md)

**[(16)](ch07.md#eq:expanded-uncertainty)** · §7.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{16}
$$

---

**[(17)](ch07.md#eq:indirect-func-def)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{17}
$$

---

**[(18)](ch07.md#eq:gum-linear)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{18}
$$

---

**[(19)](ch07.md#eq:gum-relative)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{19}
$$

---

**[(20)](ch07.md#eq:para-ps-tau)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{20}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(21)](ch07.md#eq:tau-relative-unc)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{21}
$$

---

**[(22)](ch07.md#eq:student-ci)** · §7.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{22}
$$

---

**[(23)](ch07.md#eq:combined-unc)** · §7.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{23}
$$

---

**[(24)](ch07.md#eq:en-score)** · §7.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{24}
$$

---

**[(25)](ch07.md#eq:chi2-cov-metric)** · §7.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{25}
$$

---
