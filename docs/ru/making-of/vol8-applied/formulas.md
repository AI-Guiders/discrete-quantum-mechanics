# Указатель формул

Полный указатель всех **24** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Масштабная инвариантность кубооктаэдра $O_2(3)$: что физически разрешено и что запрещено законами сохранения](ch01.md)

**[(1)](ch01.md#eq:applied-cuboctahedron-shell)** · Ch. 1 · `eq:applied-cuboctahedron-shell`

$$
O_2(3) \;=\; \bigl\{\mathbf{e} = (e_z, e_y, e_x)\in\{-1,0,+1\}^3 : |e_z| + |e_y| + |e_x| = 2\bigr\},
  \qquad |O_2(3)| = 12,\quad -O_2(3) = O_2(3). \tag{1}
$$

---

**[(2)](ch01.md#eq:applied-second-moment-L)** · §1.1 — *Теорема масштабного самоподобия кубооктаэдра от элементарной ячейки до макрорезонатора* · `eq:applied-second-moment-L`

$$
E_L^{\mathsf{T}}E_L \;=\; \sum_{\mathbf{e}\in O_2(L)} \mathbf{e}\,\mathbf{e}^{\mathsf{T}} \;=\; 8L^2\,I_3 \;=\; |\triangle(3)|\,L^2\,I_3,
    \qquad
    \sum_{\mathbf{e}\in O_2(L)} \frac{\mathbf{e}\,\mathbf{e}^{\mathsf{T}}}{\|\mathbf{e}\|_2^2} \;=\; 4\,I_3 \;=\; d_{\mathrm{in}}(\square)\,I_3, \tag{2}
$$

---

## [Когерентное схлопывание импеданса барьера в двенадцатилучевом кубооктаэдре: решёточный синтез против теплового нагрева](ch02.md)

**[(3)](ch02.md#eq:applied-gate-law)** · Ch. 2 · `eq:applied-gate-law`

$$
\Phi(\mathbf{x},t) \;=\; \mathrm{wrap}_{512}\!\left(\left\lfloor \frac{64\,\bigl(\zeta_{\mathrm{imag}}(\mathbf{x}) + \operatorname{sgn}(\zeta_{\mathrm{imag}}(\mathbf{x}))\,\delta\zeta_{\mathrm{real}}(\mathbf{x})\bigr)}{D(\mathbf{x})} \right\rfloor\right), \tag{3}
$$

---

**[(4)](ch02.md#eq:applied-denominator-impedance)** · Ch. 2 · `eq:applied-denominator-impedance`

$$
D_{\mathrm{raw}}(\mathbf{x}) \;=\; \zeta_{\mathrm{real}}(\mathbf{x}) + 128\,\mu(\mathbf{x})^2 + \varepsilon(3),
  \qquad
  D(\mathbf{x}) \;=\; \begin{cases}
    D_{\mathrm{raw}}(\mathbf{x}), & \text{если } D_{\mathrm{raw}}(\mathbf{x}) > 0,\\
    \varepsilon(3) = 8\,192, & \text{если } D_{\mathrm{raw}}(\mathbf{x}) \le 0,
  \end{cases} \tag{4}
$$

*где:*

- $\varepsilon(3)$ — защитный вакуумный пол знаменателя импеданса (8192) `[1, безразм.]`

- $Q_\square$ — четверть-период фазового кольца (128) `[1, шаг фазы]`

---

**[(5)](ch02.md#eq:applied-d-thermal)** · §2.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-d-thermal`

$$
D_{\mathrm{thermal}}(\mu) \;=\; 12\cdot 87\,\mu^2 + 128\,\mu^2 + 8\,192 \;=\; 1\,172\,\mu^2 + 8\,192. \tag{5}
$$

---

**[(6)](ch02.md#eq:applied-d-coherent)** · §2.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-d-coherent`

$$
D_{\mathrm{raw,coh}}(\mu) \;\le\; -132\,\mu^2 + 128\,\mu^2 + 8\,192 \;=\; 8\,192 - 4\,\mu^2, \tag{6}
$$

---

**[(7)](ch02.md#eq:applied-barrier-ratio)** · §2.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-barrier-ratio`

$$
\begin{aligned}
    \left\lfloor\frac{D_{\mathrm{thermal}}(13)}{\varepsilon(3)}\right\rfloor &= \left\lfloor\frac{206\,260}{8\,192}\right\rfloor = 25, \\
    \frac{D_{\mathrm{thermal}}(64)}{\varepsilon(3)} &= \frac{4\,808\,704}{8\,192} = 587,
    \qquad
    \frac{D_{\max}(64)}{\varepsilon(3)} = \frac{6\,823\,936}{8\,192} = 833.
  \end{aligned} \tag{7}
$$

---

## [Квантовый фазовый храповик на доменной стенке и топологический аккумулятор](ch03.md)

**[(8)](ch03.md#eq:applied-floor-ratchet)** · §3.1 — *Киральный выпрямитель (храповик в один шаг фазы) на целочисленном делении с округлением вниз* · `eq:applied-floor-ratchet`

$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor \;=\; q + (-q - 1) \;=\; -1. \tag{8}
$$

---

**[(9)](ch03.md#eq:applied-plaquette-512-storage)** · §3.2 — *Топологический аккумулятор и квантованный сброс 512 шагов фазы при рекомбинации вихревых петель* · `eq:applied-plaquette-512-storage`

$$
B_f \;=\; (D_1 \mathbf{A})_f \;=\; A_{01} + A_{12} + A_{23} + A_{30} \;=\; 512\,n_f. \tag{9}
$$

*где:*

- $D_1$ — матричный кограничный оператор ротора на четырёхугольной грани `[1, безразм.]`

- $N_{\mathrm{ring}}$ — полный период фазового кольца (квант потока 512) `[1, шаг фазы]`

---

## [Четырёхканальная голономная томография сред и фазовое геодинамо ядер планет](ch04.md)

**[(10)](ch04.md#eq:applied-bohm-tomography)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-bohm-tomography`

$$
\delta K_{\mathbf{x}\mathbf{y}} \;=\; 128\,\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \mu_{\mathbf{x}}\mu_{\mathbf{y}}\,\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) \;=\; \mu_{\mathbf{x}}\mu_{\mathbf{y}}\,|A_{\mathbf{x}\mathbf{y}}| \;\ge\; 0; \tag{10}
$$

---

**[(11)](ch04.md#eq:applied-refraction-tomography)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-refraction-tomography`

$$
n_{\mathrm{opt}}^{(N)}(\mathbf{x},t) \;=\; \frac{1}{D_{\mathrm{vac}}}\sum_{\mathbf{y}} W_N(\mathbf{x}-\mathbf{y})\,\bigl(\zeta_{\mathrm{real}}(\mathbf{y},t) + 128\,\mu(\mathbf{y})^2 + 8\,192\bigr) \;>\; 0. \tag{11}
$$

---

**[(12)](ch04.md#eq:applied-zero-dark-residual)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-zero-dark-residual`

$$
D(\mathbf{x}) \;=\; \underbrace{\varepsilon(3) + 128\,\mu_{\mathbf{x}}^2 + 128\sum_{\mathbf{y}\in \mathbf{x}+O_2(3)}\mu_{\mathbf{x}}\mu_{\mathbf{y}}}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{\mathbf{y}\in \mathbf{x}+O_2(3)}\mu_{\mathbf{x}}\mu_{\mathbf{y}}\,|A_{\mathbf{x}\mathbf{y}}|}_{\delta K(\mathbf{x})},
  \qquad
  D_{\mathrm{dark}}(\mathbf{x}) \;\equiv\; 0. \tag{12}
$$

---

## [Аналитические операторы химических реакций, седловая точка переходного состояния, селективность Вудворда–Хоффмана и гетерогенный катализ на кубооктаэдре $O_2(3)$](ch05.md)

**[(13)](ch05.md#eq:applied-chem-bond-ops)** · §5.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-chem-bond-ops, eq:applied-chem-current-enthalpy-ops`

$$
\begin{aligned}
\mathcal{E}_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,\mathcal{C}_3(d\varphi), &
  \delta K_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,|\mathrm{wrap}_{512}(d\varphi)|, \\
\mathcal{J}_{\mathrm{rxn}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,\mathcal{S}_3(d\varphi), &
  \Delta H_{\mathrm{rxn}}(H_{\mathrm{R}}, H_{\mathrm{P}}) &\;:=\; H_{\mathrm{R}} - H_{\mathrm{P}}.
\end{aligned} \tag{13}
$$

---

**[(14)](ch05.md#eq:applied-bond-budget-and-l1)** · §5.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-bond-budget-and-l1`

$$
\mathcal{E}_{\mathrm{bond}} + \delta K_{\mathrm{bond}} \;=\; 128\,b\,\mu_x\mu_y,
    \qquad
    |\mathcal{E}_{\mathrm{bond}}(1,1,1,d\varphi)| + |\mathcal{J}_{\mathrm{rxn}}(1,1,1,d\varphi)| \;=\; 128. \tag{14}
$$

---

## [Обработка результатов измерений](ch11.md)

**[(15)](ch11.md#eq:expanded-uncertainty)** · §11.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{15}
$$

---

**[(16)](ch11.md#eq:indirect-func-def)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{16}
$$

---

**[(17)](ch11.md#eq:gum-linear)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{17}
$$

---

**[(18)](ch11.md#eq:gum-relative)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{18}
$$

---

**[(19)](ch11.md#eq:para-ps-tau)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{19}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(20)](ch11.md#eq:tau-relative-unc)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{20}
$$

---

**[(21)](ch11.md#eq:student-ci)** · §11.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{21}
$$

---

**[(22)](ch11.md#eq:combined-unc)** · §11.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{22}
$$

---

**[(23)](ch11.md#eq:en-score)** · §11.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{23}
$$

---

**[(24)](ch11.md#eq:chi2-cov-metric)** · §11.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{24}
$$

---
