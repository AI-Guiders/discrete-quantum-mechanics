# Указатель формул

Полный указатель всех **27** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Теоретическая электротехника фазовой эстафеты на кубооктаэдрах $O_2(3)$](ch02.md)

**[(1)](ch02.md#eq:eng-dc-ohm-mppt)** · Ch. 2 · `eq:eng-dc-ohm-mppt`

$$
V(k) + I(k) \;\equiv\; 128, \qquad
  P(k) \;=\; V(k)\,I(k) \;=\; 64^2 - (64 - k)^2 \;\le\; 4\,096 \;=\; K_P(3)^2, \tag{1}
$$

*где:*

- $Q_\square$ — четверть-период фазового кольца (суммарный бюджет грани 128) `[1, шаг фазы]`

- $K_P$ — биссектриса согласования импеданса (64) `[1, шаг фазы]`

---

**[(2)](ch02.md#eq:eng-ac-rlc)** · Ch. 2 · `eq:eng-ac-rlc`

$$
\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) = 0, \qquad
  \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)^2 = 2\,796\,288, \qquad
  \mathcal{C}_3(\varphi + 128) + \mathcal{C}_3(\varphi + 384) \;\equiv\; 0 \quad (\forall\varphi\in\mathbb{Z}_{512}), \tag{2}
$$

---

**[(3)](ch02.md#eq:eng-rectifiers)** · Ch. 2 · `eq:eng-rectifiers`

$$
\sum_{\varphi=0}^{511}\mathrm{rect}_{1/2}\bigl(\mathcal{S}_3(\varphi)\bigr) = 16\,384 = 128^2 \;\;(\bar{I}_{1/2} = 32), \qquad
  \sum_{\varphi=0}^{511}\bigl|\mathcal{S}_3(\varphi)\bigr| = 32\,768 = 2\times 128^2 \;\;(\bar{I}_{\mathrm{Graetz}} = 64 = K_P), \tag{3}
$$

---

## [Масштабная инвариантность кубооктаэдра $O_2(3)$: что физически разрешено и что запрещено законами сохранения](ch04.md)

**[(4)](ch04.md#eq:applied-cuboctahedron-shell)** · Ch. 4 · `eq:applied-cuboctahedron-shell`

$$
O_2(3) \;=\; \bigl\{\mathbf{e} = (e_z, e_y, e_x)\in\{-1,0,+1\}^3 : |e_z| + |e_y| + |e_x| = 2\bigr\},
  \qquad |O_2(3)| = 12,\quad -O_2(3) = O_2(3). \tag{4}
$$

---

**[(5)](ch04.md#eq:applied-second-moment-L)** · §4.1 — *Теорема масштабного самоподобия кубооктаэдра от элементарной ячейки до макрорезонатора* · `eq:applied-second-moment-L`

$$
E_L^{\mathsf{T}}E_L \;=\; \sum_{\mathbf{e}\in O_2(L)} \mathbf{e}\,\mathbf{e}^{\mathsf{T}} \;=\; 8L^2\,I_3 \;=\; |\triangle(3)|\,L^2\,I_3,
    \qquad
    \sum_{\mathbf{e}\in O_2(L)} \frac{\mathbf{e}\,\mathbf{e}^{\mathsf{T}}}{\|\mathbf{e}\|_2^2} \;=\; 4\,I_3 \;=\; d_{\mathrm{in}}(\square)\,I_3, \tag{5}
$$

---

## [Когерентное схлопывание импеданса барьера в двенадцатилучевом кубооктаэдре: решёточный синтез против теплового нагрева](ch05.md)

**[(6)](ch05.md#eq:applied-gate-law)** · Ch. 5 · `eq:applied-gate-law`

$$
\Phi(\mathbf{x},t) \;=\; \mathrm{wrap}_{512}\!\left(\left\lfloor \frac{64\,\bigl(\zeta_{\mathrm{imag}}(\mathbf{x}) + \operatorname{sgn}(\zeta_{\mathrm{imag}}(\mathbf{x}))\,\delta\zeta_{\mathrm{real}}(\mathbf{x})\bigr)}{D(\mathbf{x})} \right\rfloor\right), \tag{6}
$$

---

**[(7)](ch05.md#eq:applied-denominator-impedance)** · Ch. 5 · `eq:applied-denominator-impedance`

$$
D_{\mathrm{raw}}(\mathbf{x}) \;=\; \zeta_{\mathrm{real}}(\mathbf{x}) + 128\,\mu(\mathbf{x})^2 + \varepsilon(3),
  \qquad
  D(\mathbf{x}) \;=\; \begin{cases}
    D_{\mathrm{raw}}(\mathbf{x}), & \text{если } D_{\mathrm{raw}}(\mathbf{x}) > 0,\\
    \varepsilon(3) = 8\,192, & \text{если } D_{\mathrm{raw}}(\mathbf{x}) \le 0,
  \end{cases} \tag{7}
$$

*где:*

- $\varepsilon(3)$ — защитный вакуумный пол знаменателя импеданса (8192) `[1, безразм.]`

- $Q_\square$ — четверть-период фазового кольца (128) `[1, шаг фазы]`

---

**[(8)](ch05.md#eq:applied-d-thermal)** · §5.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-d-thermal`

$$
D_{\mathrm{thermal}}(\mu) \;=\; 12\cdot 87\,\mu^2 + 128\,\mu^2 + 8\,192 \;=\; 1\,172\,\mu^2 + 8\,192. \tag{8}
$$

---

**[(9)](ch05.md#eq:applied-d-coherent)** · §5.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-d-coherent`

$$
D_{\mathrm{raw,coh}}(\mu) \;\le\; -132\,\mu^2 + 128\,\mu^2 + 8\,192 \;=\; 8\,192 - 4\,\mu^2, \tag{9}
$$

---

**[(10)](ch05.md#eq:applied-barrier-ratio)** · §5.1 — *Тепловой (некогерентный) режим против когерентного противофазного режима второго квадранта* · `eq:applied-barrier-ratio`

$$
\begin{aligned}
    \left\lfloor\frac{D_{\mathrm{thermal}}(13)}{\varepsilon(3)}\right\rfloor &= \left\lfloor\frac{206\,260}{8\,192}\right\rfloor = 25, \\
    \frac{D_{\mathrm{thermal}}(64)}{\varepsilon(3)} &= \frac{4\,808\,704}{8\,192} = 587,
    \qquad
    \frac{D_{\max}(64)}{\varepsilon(3)} = \frac{6\,823\,936}{8\,192} = 833.
  \end{aligned} \tag{10}
$$

---

## [Квантовый фазовый храповик на доменной стенке и топологический аккумулятор](ch06.md)

**[(11)](ch06.md#eq:applied-floor-ratchet)** · §6.1 — *Киральный выпрямитель (храповик в один шаг фазы) на целочисленном делении с округлением вниз* · `eq:applied-floor-ratchet`

$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor \;=\; q + (-q - 1) \;=\; -1. \tag{11}
$$

---

**[(12)](ch06.md#eq:applied-plaquette-512-storage)** · §6.2 — *Топологический аккумулятор и квантованный сброс 512 шагов фазы при рекомбинации вихревых петель* · `eq:applied-plaquette-512-storage`

$$
B_f \;=\; (D_1 \mathbf{A})_f \;=\; A_{01} + A_{12} + A_{23} + A_{30} \;=\; 512\,n_f. \tag{12}
$$

*где:*

- $D_1$ — матричный кограничный оператор ротора на четырёхугольной грани `[1, безразм.]`

- $N_{\mathrm{ring}}$ — полный период фазового кольца (квант потока 512) `[1, шаг фазы]`

---

## [Четырёхканальная голономная томография сред и фазовое геодинамо ядер планет](ch07.md)

**[(13)](ch07.md#eq:applied-bohm-tomography)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-bohm-tomography`

$$
\delta K_{\mathbf{x}\mathbf{y}} \;=\; 128\,\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \mu_{\mathbf{x}}\mu_{\mathbf{y}}\,\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) \;=\; \mu_{\mathbf{x}}\mu_{\mathbf{y}}\,|A_{\mathbf{x}\mathbf{y}}| \;\ge\; 0; \tag{13}
$$

---

**[(14)](ch07.md#eq:applied-refraction-tomography)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-refraction-tomography`

$$
n_{\mathrm{opt}}^{(N)}(\mathbf{x},t) \;=\; \frac{1}{D_{\mathrm{vac}}}\sum_{\mathbf{y}} W_N(\mathbf{x}-\mathbf{y})\,\bigl(\zeta_{\mathrm{real}}(\mathbf{y},t) + 128\,\mu(\mathbf{y})^2 + 8\,192\bigr) \;>\; 0. \tag{14}
$$

---

**[(15)](ch07.md#eq:applied-zero-dark-residual)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-zero-dark-residual`

$$
D(\mathbf{x}) \;=\; \underbrace{\varepsilon(3) + 128\,\mu_{\mathbf{x}}^2 + 128\sum_{\mathbf{y}\in \mathbf{x}+O_2(3)}\mu_{\mathbf{x}}\mu_{\mathbf{y}}}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{\mathbf{y}\in \mathbf{x}+O_2(3)}\mu_{\mathbf{x}}\mu_{\mathbf{y}}\,|A_{\mathbf{x}\mathbf{y}}|}_{\delta K(\mathbf{x})},
  \qquad
  D_{\mathrm{dark}}(\mathbf{x}) \;\equiv\; 0. \tag{15}
$$

---

## [Аналитические операторы химических реакций, седловая точка переходного состояния, селективность Вудворда–Хоффмана и гетерогенный катализ на кубооктаэдре $O_2(3)$](ch08.md)

**[(16)](ch08.md#eq:applied-chem-bond-ops)** · §8.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-chem-bond-ops, eq:applied-chem-current-enthalpy-ops`

$$
\begin{aligned}
\mathcal{E}_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,\mathcal{C}_3(d\varphi), &
  \delta K_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,|\mathrm{wrap}_{512}(d\varphi)|, \\
\mathcal{J}_{\mathrm{rxn}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,\mathcal{S}_3(d\varphi), &
  \Delta H_{\mathrm{rxn}}(H_{\mathrm{R}}, H_{\mathrm{P}}) &\;:=\; H_{\mathrm{R}} - H_{\mathrm{P}}.
\end{aligned} \tag{16}
$$

---

**[(17)](ch08.md#eq:applied-bond-budget-and-l1)** · §8.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-bond-budget-and-l1`

$$
\mathcal{E}_{\mathrm{bond}} + \delta K_{\mathrm{bond}} \;=\; 128\,b\,\mu_x\mu_y,
    \qquad
    |\mathcal{E}_{\mathrm{bond}}(1,1,1,d\varphi)| + |\mathcal{J}_{\mathrm{rxn}}(1,1,1,d\varphi)| \;=\; 128. \tag{17}
$$

---

## [Обработка результатов измерений](ch14.md)

**[(18)](ch14.md#eq:expanded-uncertainty)** · §14.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{18}
$$

---

**[(19)](ch14.md#eq:indirect-func-def)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{19}
$$

---

**[(20)](ch14.md#eq:gum-linear)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{20}
$$

---

**[(21)](ch14.md#eq:gum-relative)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{21}
$$

---

**[(22)](ch14.md#eq:para-ps-tau)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{22}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(23)](ch14.md#eq:tau-relative-unc)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{23}
$$

---

**[(24)](ch14.md#eq:student-ci)** · §14.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{24}
$$

---

**[(25)](ch14.md#eq:combined-unc)** · §14.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{25}
$$

---

**[(26)](ch14.md#eq:en-score)** · §14.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{26}
$$

---

**[(27)](ch14.md#eq:chi2-cov-metric)** · §14.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{27}
$$

---
