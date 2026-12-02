# Указатель формул

Полный указатель всех **25** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Теоретическая электротехника фазовой эстафеты на ГЦК-кубооктаэдрах ($V=\mathcal{C}_3,\ I=\mathcal{S}_3$)](ch02.md)

**[(1)](ch02.md#eq:eng-dc-ohm-mppt)** · Ch. 2 · `eq:eng-dc-ohm-mppt`

$$
V(k) + I(k) \;\equiv\; 128, \qquad
  P(k) \;=\; V(k)\,I(k) \;=\; 64^2 - (64 - k)^2 \;\le\; 4\,096 \;=\; K_P(3)^2, \tag{1}
$$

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

## [Масштабная инвариантность кубооктаэдра $O_2$: что физически разрешено и что запрещено законами сохранения](ch04.md)

**[(4)](ch04.md#eq:applied-cuboctahedron-shell)** · Ch. 4 · `eq:applied-cuboctahedron-shell`

$$
O_2 \;=\; \bigl\{e = (e_z, e_y, e_x)\in\{-1,0,+1\}^3 : |e_z| + |e_y| + |e_x| = 2\bigr\},
  \qquad |O_2| = 12,\quad -O_2 = O_2. \tag{4}
$$

---

**[(5)](ch04.md#eq:applied-second-moment-L)** · §4.1 — *Теорема масштабного самоподобия кубооктаэдра от планковской ячейки до макрорезонатора* · `eq:applied-second-moment-L`

$$
E_L^{\mathsf{T}}E_L \;=\; \sum_{\mathbf{e}\in O_2(L)} \mathbf{e}\,\mathbf{e}^{\mathsf{T}} \;=\; 8L^2\,I_3 \;=\; |\triangle(3)|\,L^2\,I_3,
    \qquad
    \sum_{\mathbf{e}\in O_2(L)} \frac{\mathbf{e}\,\mathbf{e}^{\mathsf{T}}}{\|\mathbf{e}\|_2^2} \;=\; 4\,I_3 \;=\; d_{\mathrm{in}}(\square)\,I_3, \tag{5}
$$

---

## [Когерентное схлопывание импеданса барьера в 12-лучевом кубооктаэдре: решёточный синтез против теплового нагрева](ch05.md)

**[(6)](ch05.md#eq:applied-gate-law)** · Ch. 5 · `eq:applied-gate-law`

$$
\Phi(x,t) \;=\; \mathrm{wrap}_{512}\!\left(\left\lfloor \frac{64\,\bigl(\zeta_{\mathrm{imag}}(x) + \operatorname{sgn}(\zeta_{\mathrm{imag}}(x))\,\delta\zeta_{\mathrm{real}}(x)\bigr)}{D(x)} \right\rfloor\right), \tag{6}
$$

---

**[(7)](ch05.md#eq:applied-denominator-impedance)** · Ch. 5 · `eq:applied-denominator-impedance`

$$
D_{\mathrm{raw}}(x) \;=\; \zeta_{\mathrm{real}}(x) + 128\,\mu(x)^2 + \varepsilon,
  \qquad
  D(x) \;=\; \begin{cases}
    D_{\mathrm{raw}}(x), & \text{если } D_{\mathrm{raw}}(x) > 0,\\
    \varepsilon = 8\,192, & \text{если } D_{\mathrm{raw}}(x) \le 0,
  \end{cases} \tag{7}
$$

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
    \left\lfloor\frac{D_{\mathrm{thermal}}(13)}{\varepsilon}\right\rfloor &= \left\lfloor\frac{206\,260}{8\,192}\right\rfloor = \mathbf{25}, \\
    \frac{D_{\mathrm{thermal}}(64)}{\varepsilon} &= \frac{4\,808\,704}{8\,192} = \mathbf{587},
    \qquad
    \frac{D_{\max}(64)}{\varepsilon} = \frac{6\,823\,936}{8\,192} = \mathbf{833}.
  \end{aligned} \tag{10}
$$

---

## [Квантовый фазовый храповик на доменной стенке и топологический аккумулятор $B_f = 512\,n_f$](ch06.md)

**[(11)](ch06.md#eq:applied-floor-ratchet)** · §6.1 — *Киральный выпрямитель (храповик $-1$ тик) на целочисленном делении вниз `Int.fdiv`* · `eq:applied-floor-ratchet`

$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor \;=\; q + (-q - 1) \;=\; -1. \tag{11}
$$

---

**[(12)](ch06.md#eq:applied-plaquette-512-storage)** · §6.2 — *Топологический аккумулятор и квантованный сброс $512$ тиков при рекомбинации вихревых петель* · `eq:applied-plaquette-512-storage`

$$
B_f \;=\; (d_1 A)_f \;=\; A_{01} + A_{12} + A_{23} + A_{30} \;=\; 512\,n_f. \tag{12}
$$

---

## [Четырёхканальная голономная томография сред и фазовое геодинамо ядер планет](ch07.md)

**[(13)](ch07.md#eq:applied-bohm-tomography)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-bohm-tomography`

$$
\delta K_{xy} \;=\; 128\,\mu_x\mu_y - \mu_x\mu_y C(A_{xy}) \;=\; \mu_x\mu_y\,|A_{xy}| \;\ge\; 0; \tag{13}
$$

---

**[(14)](ch07.md#eq:applied-refraction-tomography)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-refraction-tomography`

$$
n_{\mathrm{opt}}^{(N)}(x,t) \;=\; \frac{1}{D_{\mathrm{vac}}}\sum_{y} W_N(x-y)\,\bigl(\zeta_{\mathrm{real}}(y,t) + 128\mu(y)^2 + 8\,192\bigr) \;>\; 0. \tag{14}
$$

---

**[(15)](ch07.md#eq:applied-zero-dark-residual)** · §7.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-zero-dark-residual`

$$
D(x) \;=\; \underbrace{\varepsilon + 128\,\mu_x^2 + 128\sum_{y\in x+O_2}\mu_x\mu_y}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{y\in x+O_2}\mu_x\mu_y\,|A_{xy}|}_{\delta K(x)},
  \qquad
  D_{\mathrm{dark}}(x) \;\equiv\; 0. \tag{15}
$$

---

## [Аналитические операторы химических реакций, седловая точка переходного состояния $|A^\ddagger|=128$, селективность Вудворда–Хоффмана и гетерогенный катализ на кубооктаэдре $O_2$](ch08.md)

**[(16)](ch08.md#eq:applied-chem-bond-ops)** · §8.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-chem-bond-ops, eq:applied-chem-current-enthalpy-ops`

$$
\begin{aligned}
\mathcal{E}_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,C(d\varphi), &
  \delta K_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,|\mathrm{wrap}_{512}(d\varphi)|, \\
\mathcal{J}_{\mathrm{rxn}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,S(d\varphi), &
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
U(x) = k\,u(x),\qquad k\approx 2 \tag{18}
$$

---

**[(19)](ch14.md#eq:gum-linear)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) = \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{19}
$$

---

**[(20)](ch14.md#eq:gum-relative)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \approx \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{20}
$$

---

**[(21)](ch14.md#eq:para-ps-tau)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau = \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{21}
$$

---

**[(22)](ch14.md#eq:tau-relative-unc)** · §14.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \approx \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{22}
$$

---

**[(23)](ch14.md#eq:student-ci)** · §14.4 — *Выборка, стандартная ошибка и Стьюдент* · `eq:student-ci`

$$
\bar x \pm t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}, \tag{23}
$$

---

**[(24)](ch14.md#eq:combined-unc)** · §14.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} = \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{24}
$$

---

**[(25)](ch14.md#eq:en-score)** · §14.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n = \frac{|y_{\mathrm{mod}}-y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{25}
$$

---
