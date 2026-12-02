# Указатель формул

Полный указатель всех **31** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [От кубооктаэдра ГЦК к атому, экранированию и ковалентной связи](ch01.md)

**[(1)](ch01.md#eq:chem-electron-13node-partition)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-electron-13node-partition`

$$
N_\varphi
    = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V)
    = 1 + 1 + 4 + 7 = 13,
    \qquad
    m_e = \frac{\alpha_{\mathrm{fs}}^{d-1}}{N_\varphi}\,m_H. \tag{1}
$$

---

**[(2)](ch01.md#eq:chem-madelung-periods)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-madelung-periods`

$$
\begin{aligned}
    L_p &= (d-1)\!\left\lfloor\frac{p + (d-1)}{d-1}\right\rfloor^{\!d-1} \in \bigl\{2,\; 8,\; 8,\; 18,\; 18,\; 32,\; 32\bigr\},\\
    Z_{\mathrm{noble}}(p) &= \sum_{m=1}^p L_m \in \bigl\{2,\; 10,\; 18,\; 36,\; 54,\; 86,\; 118\bigr\}.
  \end{aligned} \tag{2}
$$

---

**[(3)](ch01.md#eq:chem-nuclear-magic-polynomials)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-nuclear-magic-polynomials`

$$
\begin{aligned}
    M_{\mathrm{magic}}^{(\mathrm{low})}(k) &= \frac{k(k+1)(k+2)}{d} \in \bigl\{2,\; 8,\; 20\bigr\} &&(k = 1,2,3),\\
    M_{\mathrm{magic}}^{(\mathrm{high})}(k) &= \frac{k\bigl(k^2 + d_{\mathrm{out}}(E)\bigr)}{d} \in \bigl\{28,\; 50,\; 82,\; 126\bigr\} &&(k = 4,5,6,7),
  \end{aligned} \tag{3}
$$

---

**[(4)](ch01.md#eq:chem-island-of-stability-184)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-island-of-stability-184`

$$
N_{\mathrm{island}} = M_{\mathrm{magic}}^{(\mathrm{high})}( N_{\mathrm{hier}} ) = \frac{ N_{\mathrm{hier}} \bigl( N_{\mathrm{hier}} ^2 + d_{\mathrm{out}}(E)\bigr)}{d} = \frac{8(64 + 5)}{3} = 184, \tag{4}
$$

---

**[(5)](ch01.md#eq:chem-lead208-terminal-identity)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-lead208-terminal-identity`

$$
\begin{aligned}
    Z_{\max}^{\mathrm{stable}} &= (d-1)\Delta\varphi_{\mathrm{disc}} = 82,\qquad
    N_{\max}^{\mathrm{stable}} = (d-1)N_{\mathrm{HB}} = 126,\\
    A_{\max}^{\mathrm{stable}} &= Z_{\max}^{\mathrm{stable}} + N_{\max}^{\mathrm{stable}} = (d-1) N_{\mathrm{hier}} N_\varphi = 208
  \end{aligned} \tag{5}
$$

---

**[(6)](ch01.md#eq:chem-period8-19-partition)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-period8-19-partition`

$$
\begin{aligned}
    \Delta Z_{\mathrm{rem}} &= Z_{\mathrm{point}}^{\mathrm{EM}} - Z_{\mathrm{noble}}(7) = 137 - 118 = 19\\
    &= N_\varphi + |\square| =  N_{12} + d_{\mathrm{out}}(V) = \underbrace{2}_{C_0(V)} + \underbrace{14}_{C_3(\triangle)} + \underbrace{3}_{d(\square)}\ \text{элементов}:
  \end{aligned} \tag{6}
$$

---

**[(7)](ch01.md#eq:chem-finite-nucleus-qed-diving)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-finite-nucleus-qed-diving`

$$
Z_{\mathrm{crit}}^{\mathrm{QED}} \in \bigl\{Z_{\mathrm{point}}^{\mathrm{EM}} + d_{\mathrm{out}}(E)d_{\mathrm{out}}(V),\; Z_{\mathrm{point}}^{\mathrm{EM}} + |\square|^2\bigr\} = \bigl\{172,\; 173\bigr\}, \tag{7}
$$

---

**[(8)](ch01.md#eq:chem-fcc-discrete-gauss-edges)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-fcc-discrete-gauss-edges`

$$
\begin{aligned}
    E(k-1 \leftrightarrow k) &= \sum_{x\in S_k} d_{\mathrm{in}}(x) =  N_{12} \,\bigl(k^d - (k-1)^d\bigr) = 12(3k^2 - 3k + 1),\\
    E(k \leftrightarrow k) &= \sum_{x\in S_k} d_{\mathrm{same}}(x) = d_{\mathrm{in}}(\square)\, N_{12} \,k^2 = 48k^2.
  \end{aligned} \tag{8}
$$

---

**[(9)](ch01.md#eq:chem-fcc-harmonic-green)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-fcc-harmonic-green`

$$
G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{d}{m^d - (m-1)^d} = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}, \tag{9}
$$

---

**[(10)](ch01.md#eq:chem-fcc-graph-dirac-matrix)** · §1.2 — *Внутренняя структура 13-узлового электрона и комбинаторный вывод всей периодической системы Менделеева и ядерных магических чисел* · `eq:chem-fcc-graph-dirac-matrix`

$$
\begin{aligned}
    D_{k,k} &= \sqrt{\frac{ N_{12} - 2}{d}\,\frac{k^d - (k-1)^d}{N_{\mathrm{shell}}(k)}},\qquad
    D_{k,k-1} = -\sqrt{\frac{ N_{12} - 2}{d}\,\frac{k^d - (k-1)^d}{N_{\mathrm{shell}}(k-1)}},\\
    \mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z) &=
    \begin{pmatrix}
      I - Z\alpha_{\mathrm{fs}}\,G_{\mathrm{FCC}} & D^\dagger \\
      D & -I - Z\alpha_{\mathrm{fs}}\,\overline{G}_{\mathrm{FCC}}
    \end{pmatrix}.
  \end{aligned} \tag{10}
$$

---

**[(11)](ch01.md#eq:chem-lone-pair-angle)** · §1.5 — *Правило октета и геометрия органических углов $sp^3$ и $sp^2$ на ГЦК* · `eq:chem-lone-pair-angle`

$$
\cos\theta(m_{\mathrm{LP}})
    = -\frac{1}{d} + m_{\mathrm{LP}}\,\delta_{\mathrm{pack}}
    = -\frac{8 - m_{\mathrm{LP}}}{24}, \tag{11}
$$

---

## [Второй период ($\text{Li}\ldots\text{Ne}$), ковалентные радиусы и четвёрка жизни $\text{H, C, N, O}$](ch02.md)

**[(12)](ch02.md#eq:chem-covalent-radius-law)** · §2.2 — *Линейный закон ковалентных радиусов второго периода и длина пептидной связи* · `eq:chem-covalent-radius-law`

$$
r_{\mathrm{cov}}(Z)
  = \left(d - \frac{2Z}{N_\varphi}\right) \kappa \,a_0
  = \frac{39 - 2Z}{13}\, \kappa \,a_0,
  \qquad Z\in\{4,5,6,7,8,9\}. \tag{12}
$$

---

**[(13)](ch02.md#eq:chem-multiple-bond-radius)** · §2.2 — *Линейный закон ковалентных радиусов второго периода и длина пептидной связи* · `eq:chem-multiple-bond-radius`

$$
r_{\mathrm{cov}}^{(b)}(Z) =  \kappa _{\mathrm{hex}}^{b-1}\,r_{\mathrm{cov}}^{(1)}(Z),
  \qquad b\in\bigl\{1,\ \tfrac{3}{2},\ 2,\ 3\bigr\}. \tag{13}
$$

---

**[(14)](ch02.md#eq:chem-period3-covalent-radius)** · §2.3 — *Переход к третьему периоду ($\text{Si, P, S}$): фосфатный хребет ДНК и дисульфидные мосты* · `eq:chem-period3-covalent-radius`

$$
r_{\mathrm{cov}}^{(n=3)}(Z_3)
  = r_{\mathrm{cov}}^{(n=2)}(Z_3- N_{\mathrm{hier}} ) + \frac{ N_{12} }{N_\varphi}\, \kappa \,a_0
  = \frac{39 - 2(Z_3- N_{\mathrm{hier}} ) +  N_{12} }{N_\varphi}\, \kappa \,a_0,
  \qquad Z_3\in\{14,15,16\}. \tag{14}
$$

---

**[(15)](ch02.md#eq:chem-pi-suppression-si)** · §2.3 — *Переход к третьему периоду ($\text{Si, P, S}$): фосфатный хребет ДНК и дисульфидные мосты* · `eq:chem-pi-suppression-si`

$$
\frac{E_\pi(\text{Si}) / E_\sigma(\text{Si})}{E_\pi(\text{C}) / E_\sigma(\text{C})}
    = \left(\frac{r_{\mathrm{cov}}^{(1)}(\text{C})}{r_{\mathrm{cov}}^{(1)}(\text{Si})}\right)^{\!2}
    = \left(\frac{27}{39}\right)^{\!2}
    = \left(\frac{9}{13}\right)^{\!2}
    = \frac{81}{169} \approx 0{,}479 < \frac{1}{2}. \tag{15}
$$

---

**[(16)](ch02.md#eq:chem-diophantine-backbone-13)** · §2.3 — *Переход к третьему периоду ($\text{Si, P, S}$): фосфатный хребет ДНК и дисульфидные мосты* · `eq:chem-diophantine-backbone-13`

$$
\frac{r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)}{r_{\mathrm{cov}}(\text{H})}
  = \frac{78 - 2(Z_1 + Z_2)}{13}
  = 6 - \frac{2(Z_1 + Z_2)}{13} \in \mathbb{Z}
  \quad\Longleftrightarrow\quad
  Z_1 + Z_2 = N_\varphi = 13. \tag{16}
$$

---

## [Водородная связь, вода $\text{H}_2\text{O}$, замок Уотсона–Крика и ключ к геному](ch03.md)

**[(17)](ch03.md#eq:chem-hbond-quantum)** · §3.1 — *Изоэнергетический резонанс кислорода и водорода и квант водородной связи* · `eq:chem-hbond-quantum`

$$
E_{\mathrm{HB}}
  = \frac{D_0(\text{H}_2)}{ \kappa ^2 N_{\mathrm{shell}}(2)}
  = \frac{BE_H}{d\, \kappa ^2 N_{\mathrm{shell}}(2)}
  = \frac{BE_H}{2^{\mathrm{frac\_bits}}-1}
  \approx 0{,}2160\ \mathrm{эВ}
  \approx 20{,}84\ \frac{\mathrm{кДж}}{\mathrm{моль}} \tag{17}
$$

---

**[(18)](ch03.md#eq:chem-hard-soft-hierarchy-12)** · §3.1 — *Изоэнергетический резонанс кислорода и водорода и квант водородной связи* · `eq:chem-hard-soft-hierarchy-12`

$$
\frac{E_{\mathrm{hard}}}{E_{\mathrm{soft}}} \;\ge\;  N_{12} = 12. \tag{18}
$$

---

**[(19)](ch03.md#eq:chem-universal-mobility-window)** · §3.1 — *Изоэнергетический резонанс кислорода и водорода и квант водородной связи* · `eq:chem-universal-mobility-window`

$$
\frac{1}{\lfloor B_V \rfloor} = \frac{1}{9}
    \;\le\; \frac{k_{\mathrm{B}}T}{E_{\mathrm{soft}}}
    \;\le\; \frac{d_{\mathrm{in}}(\square)}{d^3} = \frac{4}{27}. \tag{19}
$$

---

**[(20)](ch03.md#eq:chem-three-soft-quanta-ladder)** · §3.1 — *Изоэнергетический резонанс кислорода и водорода и квант водородной связи* · `eq:chem-three-soft-quanta-ladder`

$$
E_{\mathrm{soft}}^{(m)} \in \left\{
      \frac{d-1}{d_{\mathrm{soft}}}\,E_{\mathrm{HB}},\quad
      1\cdot E_{\mathrm{HB}},\quad
      (d-1)\,E_{\mathrm{HB}}
    \right\}
    = \left\{\frac{2}{7},\ 1,\ 2\right\}E_{\mathrm{HB}}. \tag{20}
$$

---

**[(21)](ch03.md#eq:planetogenesis-reaction-identities)** · §3.4 — *Универсальный оператор планетогенеза, реакций дифференциации всех типов планетных ядер и межэтажного изоморфизма замкнутых оболочек* · `eq:planetogenesis-reaction-identities`

$$
\begin{aligned}
    \mathrm{zSiliconCarbideCoreOp}(d) &= \mathrm{zCalciumOp}(d) = \mathrm{nuclearMagicLowOp}(d,d) = d_{\mathrm{in}}(\square)\cdot d_{\mathrm{out}}(E)(d),\\
    \mathrm{clusterChargeSumOp}\bigl([(1,\mathrm{zMagnesiumOp}(d)),(1,\mathrm{zSiliconOp}(d))]\bigr)
    &= \mathrm{clusterChargeSumOp}\bigl([(\mathrm{c0OverCSqOp}(d),\mathrm{zAluminumOp}(d))]\bigr)
    = \mathrm{zIronOp}(d) = \mathrm{c0OverCSqOp}(d)\cdot N_\varphi(d),\\
    \mathrm{clusterChargeSumOp}\bigl([(\mathrm{c0OverCSqOp}(d),\mathrm{zSiliconOp}(d))]\bigr)
    &= \mathrm{clusterChargeSumOp}\bigl([(1,\mathrm{zMagnesiumOp}(d)),(1,\mathrm{zSulfurOp}(d))]\bigr)
    = \mathrm{zNickelOp}(d) = \mathrm{nuclearMagicHighOp}\bigl(d,d_{\mathrm{in}}(\square)\bigr),\\
    \mathrm{zIronSulfideCoreOp}(d) &= \mathrm{zNickelSilicideCoreOp}(d) = \mathrm{zMagnesiteCarbonateMantleOp}(d)
    = \mathrm{cuboctShellSizeOp}\bigl(d,\mathrm{c0OverCSqOp}(d)\bigr).
  \end{aligned} \tag{21}
$$

---

## [Обработка результатов измерений](ch05.md)

**[(22)](ch05.md#eq:expanded-uncertainty)** · §5.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{22}
$$

---

**[(23)](ch05.md#eq:indirect-func-def)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{23}
$$

---

**[(24)](ch05.md#eq:gum-linear)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{24}
$$

---

**[(25)](ch05.md#eq:gum-relative)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{25}
$$

---

**[(26)](ch05.md#eq:para-ps-tau)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{26}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(27)](ch05.md#eq:tau-relative-unc)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{27}
$$

---

**[(28)](ch05.md#eq:student-ci)** · §5.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{28}
$$

---

**[(29)](ch05.md#eq:combined-unc)** · §5.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{29}
$$

---

**[(30)](ch05.md#eq:en-score)** · §5.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{30}
$$

---

**[(31)](ch05.md#eq:chi2-cov-metric)** · §5.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{31}
$$

---
