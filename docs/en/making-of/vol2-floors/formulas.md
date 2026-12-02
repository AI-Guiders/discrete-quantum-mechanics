# Указатель формул

Полный указатель всех **13** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Этаж 1. Чуть выше: облако и $\varepsilon$-оболочки](ch03.md)

**[(1)](ch03.md#eq:floor1-channel-ceiling)** · §3.7 — *Возбуждённые состояния и релаксация* · `eq:floor1-channel-ceiling`

$$
n_{\mathrm{ticks}}^{\max}(d_{\mathrm{out}})
  = \left\lceil\frac{ N_{12} }{d_{\mathrm{out}}}\cdot\frac{N_{\mathrm{ring}}/2}{\Delta\varphi_{\mathrm{disc}}}\right\rceil
  = \left\lceil\frac{12}{d_{\mathrm{out}}}\cdot\frac{256}{41}\right\rceil
  =
  \begin{cases}
    11, & V\ (d_{\mathrm{out}}=7),\\
    15, & E\ (d_{\mathrm{out}}=5),\\
    19, & \square\ (d_{\mathrm{out}}=4),\\
    25, & \triangle\ (d_{\mathrm{out}}=3).
  \end{cases} \tag{1}
$$

---

## [Этаж 2. Составной узел: кварки и квантовые числа](ch04.md)

**[(2)](ch04.md#eq:floor2-pmns-exact-fractions)** · §4.6 — *Единый вихревой атлас частиц, матриц смешивания CKM/PMNS и каналов распада Стандартной модели на кликах кубооктаэдра* · `eq:floor2-pmns-exact-fractions`

$$
\begin{aligned}
    \sin^2\theta_{12}^{\mathrm{PMNS}} &= \frac{d_{\mathrm{same}}(V)}{N_\varphi} = \frac{4}{13},\qquad
    \sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{d_{\mathrm{out}}(V)}{N_\varphi} = \frac{7}{13},\\
    \sin^2\theta_{13}^{\mathrm{PMNS}} &= \frac{1 + d_{\mathrm{in}}(V)}{N_{\mathrm{shell}}(3)} = \frac{2}{92} = \frac{1}{46}.
  \end{aligned} \tag{2}
$$

---

**[(3)](ch04.md#eq:floor2-ckm-gaussian-97)** · §4.6 — *Единый вихревой атлас частиц, матриц смешивания CKM/PMNS и каналов распада Стандартной модели на кликах кубооктаэдра* · `eq:floor2-ckm-gaussian-97`

$$
\begin{aligned}
    \lambda &= \frac{d}{N_\varphi}\!\left(1 - \frac{d-1}{d}\delta_{\mathrm{pack}}\right) = \frac{35}{156},\qquad
    A = \frac{ N_{12} - 2}{ N_{12} } = \frac{5}{6},\\
    \bar\rho + i\bar\eta &= \frac{d_{\mathrm{in}}(\square) + i\,\mathrm{mod\_bits}}{2N_\varphi} = \frac{4 + 9i}{26},\qquad
    \eta_B = \bar\eta\,\frac{d_{\mathrm{out}}(E)}{ N_{\mathrm{hier}} }\,\alpha_{\mathrm{fs}}^4 = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4.
  \end{aligned} \tag{3}
$$

---

## [Обработка результатов измерений](ch06.md)

**[(4)](ch06.md#eq:expanded-uncertainty)** · §6.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{4}
$$

---

**[(5)](ch06.md#eq:indirect-func-def)** · §6.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{5}
$$

---

**[(6)](ch06.md#eq:gum-linear)** · §6.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{6}
$$

---

**[(7)](ch06.md#eq:gum-relative)** · §6.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{7}
$$

---

**[(8)](ch06.md#eq:para-ps-tau)** · §6.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{8}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(9)](ch06.md#eq:tau-relative-unc)** · §6.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{9}
$$

---

**[(10)](ch06.md#eq:student-ci)** · §6.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{10}
$$

---

**[(11)](ch06.md#eq:combined-unc)** · §6.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{11}
$$

---

**[(12)](ch06.md#eq:en-score)** · §6.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{12}
$$

---

**[(13)](ch06.md#eq:chi2-cov-metric)** · §6.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{13}
$$

---
