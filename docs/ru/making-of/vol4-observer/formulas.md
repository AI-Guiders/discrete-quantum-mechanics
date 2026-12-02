# Указатель формул

Полный указатель всех **13** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Физика когерентного макро-узла $(M, R_{\mathrm{eff}})$: системные кванты $(\Delta x_{\mathrm{sys}}, \Delta t_{\mathrm{sys}})$ и закон масштабирования](ch01.md)

**[(1)](ch01.md#eq:observer-fractal-quanta)** · Ch. 1 · `eq:observer-fractal-quanta`

$$
\Delta x_{\mathrm{sys}} := \frac{\hbar }{M c} = \frac{m_P}{M}\,\ell_P = \varepsilon\,\ell_P,
    \qquad
    \Delta t_{\mathrm{sys}} := \frac{\Delta x_{\mathrm{sys}}}{c_0 } = \frac{\hbar }{Mc_0 c} = \frac{m_P}{M}\,\Delta t = \varepsilon\,\Delta t . \tag{1}
$$

---

**[(2)](ch01.md#eq:observer-bekenstein-imax)** · Ch. 1 · `eq:observer-bekenstein-imax`

$$
I_{\max}(M, R_{\mathrm{eff}}) = \frac{2\pi\,M c\,R_{\mathrm{eff}}}{\hbar \ln 2} = B_V \,\frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}} = \frac{B_V }{\varepsilon}\,\frac{R_{\mathrm{eff}}}{\ell_P}. \tag{2}
$$

---

**[(3)](ch01.md#eq:observer-tau-frame)** · Ch. 1 · `eq:observer-tau-frame`

$$
\tau_{\mathrm{frame}} := I_{\max}\,\Delta t_{\mathrm{sys}}
    = B_V \,\frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}\,\frac{\Delta x_{\mathrm{sys}}}{c_0 }
    = B_V \,\kappa \,\frac{R_{\mathrm{eff}}}{c}
    = \frac{2\pi\,\kappa }{\ln 2}\,\frac{R_{\mathrm{eff}}}{c}. \tag{3}
$$

---

## [Межвидовой закон темпа восприятия $\tau_1/\tau_2 = R_1/R_2$ и порог слияния мельканий](ch02.md)

**[(4)](ch02.md#eq:observer-species-ratio)** · Ch. 2 · `eq:observer-species-ratio`

$$
\frac{\tau_{\mathrm{frame}}^{(1)}}{\tau_{\mathrm{frame}}^{(2)}}
  = \frac{N_{\mathrm{hops}}^{(1)}\,\tau_{\mathrm{syn}}^{(1)}}{N_{\mathrm{hops}}^{(2)}\,\tau_{\mathrm{syn}}^{(2)}}
  \approx \frac{R_{\mathrm{eff}}^{(1)}}{R_{\mathrm{eff}}^{(2)}},
  \qquad
  f_{\mathrm{CFF}} \propto \frac{1}{\tau_{\mathrm{frame}}} \sim \frac{1}{R_{\mathrm{eff}}}, \tag{4}
$$

---

## [Эпистемология наблюдателя внутри автомата: вычислительная несжимаемость и правило Борна](ch03.md)

**[(5)](ch03.md#eq:observer-born-rule)** · §3.1 — *Теорема о замке наблюдателя и вычислительной несжимаемости будущего* · `eq:observer-born-rule`

$$
P(x) = \frac{|\Phi(x)|^2}{\sum_{y} |\Phi(y)|^2}. \tag{5}
$$

---

## [Обработка результатов измерений](ch05.md)

**[(6)](ch05.md#eq:expanded-uncertainty)** · §5.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) = k\,u(x),\qquad k\approx 2 \tag{6}
$$

---

**[(7)](ch05.md#eq:gum-linear)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) = \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{7}
$$

---

**[(8)](ch05.md#eq:gum-relative)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \approx \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{8}
$$

---

**[(9)](ch05.md#eq:para-ps-tau)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau = \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{9}
$$

---

**[(10)](ch05.md#eq:tau-relative-unc)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \approx \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{10}
$$

---

**[(11)](ch05.md#eq:student-ci)** · §5.4 — *Выборка, стандартная ошибка и Стьюдент* · `eq:student-ci`

$$
\bar x \pm t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}, \tag{11}
$$

---

**[(12)](ch05.md#eq:combined-unc)** · §5.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} = \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{12}
$$

---

**[(13)](ch05.md#eq:en-score)** · §5.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n = \frac{|y_{\mathrm{mod}}-y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{13}
$$

---
