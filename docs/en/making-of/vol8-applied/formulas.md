# Указатель формул

Полный указатель всех **22** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Масштабная инвариантность кубооктаэдра $O_2$: что физически разрешено и что запрещено законами сохранения](ch01.md)

**[(1)](ch01.md#eq:applied-cuboctahedron-shell)** · Ch. 1 · `eq:applied-cuboctahedron-shell`

$$
O_2 \;=\; \bigl\{e = (e_z, e_y, e_x)\in\{-1,0,+1\}^3 : |e_z| + |e_y| + |e_x| = 2\bigr\},
  \qquad |O_2| = 12,\quad -O_2 = O_2. \tag{1}
$$

---

**[(2)](ch01.md#eq:applied-second-moment-L)** · §1.1 — *Теорема масштабного самоподобия кубооктаэдра от планковской ячейки до макрорезонатора* · `eq:applied-second-moment-L`

$$
E_L^{\mathsf{T}}E_L \;=\; \sum_{\mathbf{e}\in O_2(L)} \mathbf{e}\,\mathbf{e}^{\mathsf{T}} \;=\; 8L^2\,I_3 \;=\; |\triangle(3)|\,L^2\,I_3,
    \qquad
    \sum_{\mathbf{e}\in O_2(L)} \frac{\mathbf{e}\,\mathbf{e}^{\mathsf{T}}}{\|\mathbf{e}\|_2^2} \;=\; 4\,I_3 \;=\; d_{\mathrm{in}}(\square)\,I_3, \tag{2}
$$

---

## [Когерентное схлопывание импеданса барьера в 12-лучевом кубооктаэдре: решёточный синтез против теплового нагрева](ch02.md)

**[(3)](ch02.md#eq:applied-gate-law)** · Ch. 2 · `eq:applied-gate-law`

$$
\Phi(x,t) \;=\; \mathrm{wrap}_{512}\!\left(\left\lfloor \frac{64\,\bigl(\zeta_{\mathrm{imag}}(x) + \operatorname{sgn}(\zeta_{\mathrm{imag}}(x))\,\delta\zeta_{\mathrm{real}}(x)\bigr)}{D(x)} \right\rfloor\right), \tag{3}
$$

---

**[(4)](ch02.md#eq:applied-denominator-impedance)** · Ch. 2 · `eq:applied-denominator-impedance`

$$
D_{\mathrm{raw}}(x) \;=\; \zeta_{\mathrm{real}}(x) + 128\,\mu(x)^2 + \varepsilon,
  \qquad
  D(x) \;=\; \begin{cases}
    D_{\mathrm{raw}}(x), & \text{если } D_{\mathrm{raw}}(x) > 0,\\
    \varepsilon = 8\,192, & \text{если } D_{\mathrm{raw}}(x) \le 0,
  \end{cases} \tag{4}
$$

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
    \left\lfloor\frac{D_{\mathrm{thermal}}(13)}{\varepsilon}\right\rfloor &= \left\lfloor\frac{206\,260}{8\,192}\right\rfloor = \mathbf{25}, \\
    \frac{D_{\mathrm{thermal}}(64)}{\varepsilon} &= \frac{4\,808\,704}{8\,192} = \mathbf{587},
    \qquad
    \frac{D_{\max}(64)}{\varepsilon} = \frac{6\,823\,936}{8\,192} = \mathbf{833}.
  \end{aligned} \tag{7}
$$

---

## [Квантовый фазовый храповик на доменной стенке и топологический аккумулятор $B_f = 512\,n_f$](ch03.md)

**[(8)](ch03.md#eq:applied-floor-ratchet)** · §3.1 — *Киральный выпрямитель (храповик $-1$ тик) на целочисленном делении вниз `Int.fdiv`* · `eq:applied-floor-ratchet`

$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor \;=\; q + (-q - 1) \;=\; -1. \tag{8}
$$

---

**[(9)](ch03.md#eq:applied-plaquette-512-storage)** · §3.2 — *Топологический аккумулятор и квантованный сброс $512$ тиков при рекомбинации вихревых петель* · `eq:applied-plaquette-512-storage`

$$
B_f \;=\; (d_1 A)_f \;=\; A_{01} + A_{12} + A_{23} + A_{30} \;=\; 512\,n_f. \tag{9}
$$

---

## [Четырёхканальная голономная томография сред и фазовое геодинамо ядер планет](ch04.md)

**[(10)](ch04.md#eq:applied-bohm-tomography)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-bohm-tomography`

$$
\delta K_{xy} \;=\; 128\,\mu_x\mu_y - \mu_x\mu_y C(A_{xy}) \;=\; \mu_x\mu_y\,|A_{xy}| \;\ge\; 0; \tag{10}
$$

---

**[(11)](ch04.md#eq:applied-refraction-tomography)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-refraction-tomography`

$$
n_{\mathrm{opt}}^{(N)}(x,t) \;=\; \frac{1}{D_{\mathrm{vac}}}\sum_{y} W_N(x-y)\,\bigl(\zeta_{\mathrm{real}}(y,t) + 128\mu(y)^2 + 8\,192\bigr) \;>\; 0. \tag{11}
$$

---

**[(12)](ch04.md#eq:applied-zero-dark-residual)** · §4.1 — *Безынтегральная голономная дефектоскопия и геофизическая томография* · `eq:applied-zero-dark-residual`

$$
D(x) \;=\; \underbrace{\varepsilon + 128\,\mu_x^2 + 128\sum_{y\in x+O_2}\mu_x\mu_y}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{y\in x+O_2}\mu_x\mu_y\,|A_{xy}|}_{\delta K(x)},
  \qquad
  D_{\mathrm{dark}}(x) \;\equiv\; 0. \tag{12}
$$

---

## [Аналитические операторы химических реакций, седловая точка переходного состояния $|A^\ddagger|=128$, селективность Вудворда–Хоффмана и гетерогенный катализ на кубооктаэдре $O_2$](ch05.md)

**[(13)](ch05.md#eq:applied-chem-bond-ops)** · §5.1 — *Замкнутая алгебра ковалентной связи, реакционного тока и седловой точки переходного состояния* · `eq:applied-chem-bond-ops, eq:applied-chem-current-enthalpy-ops`

$$
\begin{aligned}
\mathcal{E}_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,C(d\varphi), &
  \delta K_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,|\mathrm{wrap}_{512}(d\varphi)|, \\
\mathcal{J}_{\mathrm{rxn}}(b,\mu_x,\mu_y,d\varphi) &\;:=\; b\,(\mu_x\mu_y)\,S(d\varphi), &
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
U(x) = k\,u(x),\qquad k\approx 2 \tag{15}
$$

---

**[(16)](ch11.md#eq:gum-linear)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) = \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{16}
$$

---

**[(17)](ch11.md#eq:gum-relative)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \approx \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{17}
$$

---

**[(18)](ch11.md#eq:para-ps-tau)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau = \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{18}
$$

---

**[(19)](ch11.md#eq:tau-relative-unc)** · §11.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \approx \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{19}
$$

---

**[(20)](ch11.md#eq:student-ci)** · §11.4 — *Выборка, стандартная ошибка и Стьюдент* · `eq:student-ci`

$$
\bar x \pm t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}, \tag{20}
$$

---

**[(21)](ch11.md#eq:combined-unc)** · §11.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} = \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{21}
$$

---

**[(22)](ch11.md#eq:en-score)** · §11.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n = \frac{|y_{\mathrm{mod}}-y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{22}
$$

---
