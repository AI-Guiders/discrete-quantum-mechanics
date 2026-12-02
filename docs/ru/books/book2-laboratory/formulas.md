# Указатель формул

Полный указатель всех **14** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Бесфононная кремниевая фотовольтаика: протокол чистой комнаты и матрица диагностики](ch02.md)

**[(1)](ch02.md#eq:lab-si-bandgap)** · §2.1 — *Физическая причина стагнации однопороговой солнечной энергетики: несогласованная фононная термализация* · `eq:lab-si-bandgap`

$$
\lambda_{\mathrm{Si}}(3) \;=\; d^d \cdot \Delta\varphi_{\mathrm{disc}}(3) \;=\; 27 \times 41 \;=\; 1\,107\text{ нм} \qquad (E_g \approx 1{,}12\text{ эВ}). \tag{1}
$$

*где:*

-   $d$ — пространственная размерность решётки (3) `[1, безразм.]`

-   $\Delta\varphi_{\mathrm{disc}}$ — целочисленный порог квантования (41) `[1, шаг фазы]`

---

**[(2)](ch02.md#eq:lab-sf-882)** · §2.2 — *Бесфононное деление синего кванта (Singlet Fission)* · `eq:lab-sf-882`

$$
\lambda_{\mathrm{triplet}}(3) \;=\; \left(\frac{c_0}{c}\right)^2 \lambda_{\mathrm{blue}}(3) \;=\; 2 \times 441 \;=\; 882\text{ нм} \;=\; |\square(3)|\cdot |B_3(3)| \;=\; 6 \times 147, \tag{2}
$$

---

**[(3)](ch02.md#eq:lab-sf-margin)** · §2.2 — *Бесфононное деление синего кванта (Singlet Fission)* · `eq:lab-sf-margin`

$$
\Delta\lambda_{\mathrm{Si - SF}}(3) \;=\; \lambda_{\mathrm{Si}}(3) - \lambda_{\mathrm{triplet}}(3) \;=\; 1\,107 - 882 \;=\; 225\text{ нм} \;=\; 15^2. \tag{3}
$$

*где:*

-   $c_0$ — тактовая скорость связи вдоль диагонального ребра кубооктаэдра `[м/с]`

-   $c$ — скорость света вдоль координатных осей `[м/с]`

---

**[(4)](ch02.md#eq:lab-pauli-passivation)** · §2.3 — *Согласование оболочечного и фазового импеданса на границе «Тетрацен – Пассивирующий оксид – Кремний»* · `eq:lab-pauli-passivation`

$$
Z(\mathrm{AlO_4})^2 = 45^2 = 2\,025 \;<\; 2\,048 \;<\; 2\,116 = 46^2 = Z(\mathrm{SiO_4})^2 = Z([\mathrm{AlO_4H}])^2. \tag{4}
$$

---

## [Обработка результатов измерений](ch04.md)

**[(5)](ch04.md#eq:expanded-uncertainty)** · §4.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{5}
$$

---

**[(6)](ch04.md#eq:indirect-func-def)** · §4.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{6}
$$

---

**[(7)](ch04.md#eq:gum-linear)** · §4.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
 + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{7}
$$

---

**[(8)](ch04.md#eq:gum-relative)** · §4.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
 \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
 + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{8}
$$

---

**[(9)](ch04.md#eq:para-ps-tau)** · §4.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{9}
$$

*где:*

-   $\hbar$ — приведённая постоянная Планка `[Дж·с]`

-   $m_e$ — масса покоя электрона `[кг]`

-   $c$ — скорость света в вакууме `[м/с]`

-   $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(10)](ch04.md#eq:tau-relative-unc)** · §4.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
 \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{10}
$$

---

**[(11)](ch04.md#eq:student-ci)** · §4.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{11}
$$

---

**[(12)](ch04.md#eq:combined-unc)** · §4.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{12}
$$

---

**[(13)](ch04.md#eq:en-score)** · §4.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{13}
$$

---

**[(14)](ch04.md#eq:chi2-cov-metric)** · §4.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
 \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{14}
$$

---
