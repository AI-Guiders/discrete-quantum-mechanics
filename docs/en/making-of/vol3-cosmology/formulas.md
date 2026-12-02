# Указатель формул

Полный указатель всех **26** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Два времени: вечно кипящий океан микроуровня $M$ и эволюция каузального пузыря на макроуровне $T$](ch01.md)

**[(1)](ch01.md#eq:cosmo-exact-tick-time)** · Ch. 1 · `eq:cosmo-exact-tick-time`

$$
t_{\mathrm{SI}}(\tau) = \tau\, \Delta t = \tau\, \kappa \,t_P,
    \qquad
     \Delta t = \frac{ a }{ c_0 } = \frac{t_P}{\sqrt{2}} \approx 3{,}812\times 10^{-44}\ \mathrm{с}. \tag{1}
$$

---

## [Девятибитный начальный вектор Вселенной ($\mathrm{IV}\in\mathbb{Z}_{512}$), механизм Киббла–Зурека и барионная асимметрия](ch02.md)

**[(2)](ch02.md#eq:cosmo-9bit-iv-def)** · §2.2 — *Теорема о 9-битном начальном векторе зародыша ($\mathrm{IV}=263$) и барионной асимметрии $\eta_B$* · `eq:cosmo-9bit-iv-def`

$$
\begin{aligned}
    \mathrm{IV} &= (b_{\mathrm{chir}} \ll 8) \;\big|\; \mathrm{mask}_8 \;\in\; \bigl\{0, 1, \ldots,  N_{\mathrm{ring}} - 1\bigr\},\\
    1_{\mathrm{chir}} + 2^d_{\mathrm{octants}} &= 1 +  N_{\mathrm{hier}} = \lfloor B_V \rfloor = 9\text{ бит}\quad( N_{\mathrm{ring}} = 2^9 = 512).
  \end{aligned} \tag{2}
$$

---

**[(3)](ch02.md#eq:cosmo-canonical-seed-263)** · §2.2 — *Теорема о 9-битном начальном векторе зародыша ($\mathrm{IV}=263$) и барионной асимметрии $\eta_B$* · `eq:cosmo-canonical-seed-263`

$$
\mathrm{IV}_{\mathrm{bubble}} = 2^{ N_{\mathrm{hier}} } + d_{\mathrm{soft}} = 256 + 7 = 263 = \texttt{0b1\_00000111}. \tag{3}
$$

---

**[(4)](ch02.md#eq:cosmo-baryon-to-photon)** · §2.2 — *Теорема о 9-битном начальном векторе зародыша ($\mathrm{IV}=263$) и барионной асимметрии $\eta_B$* · `eq:cosmo-baryon-to-photon`

$$
\eta_B := \frac{n_B}{n_\gamma}
    = \bar\eta\,\frac{d_{\mathrm{out}}(E)}{ N_{\mathrm{hier}} }\,\alpha_{\mathrm{fs}}^4
    = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4
    \approx 6{,}135\times 10^{-10} \tag{4}
$$

---

## [Структура космологического горизонта: $\Lambda_{\mathrm{bubble}}$, отношение тёмного ореола к барионам $\Omega_{\mathrm{DM}}/\Omega_b = 16/3$ и тепловой спектр пузыря](ch03.md)

**[(5)](ch03.md#eq:cosmo-lambda-bubble)** · §3.1 — *Решение проблемы космологической постоянной: $\Lambda_{ M} \equiv 0$ и кривизна горизонта $\Lambda_{\mathrm{bubble}}$* · `eq:cosmo-lambda-bubble`

$$
\Lambda_{\mathrm{bubble}}\,\ell_P^2
    = \eta_{\mathrm{surf}}\,\frac{|\square|}{N_{\mathrm{today}}^2}
    = \frac{3 - \sqrt{3}}{2}\,\frac{2\pi}{N_{\mathrm{today}}^2}
    \approx 3{,}06\times 10^{-122} \tag{5}
$$

---

**[(6)](ch03.md#eq:cosmo-zero-dark-residual)** · §3.2 — *Запрет частиц «тёмной материи» ($D_{\mathrm{dark}} \equiv 0$) и вакуумно-голономный ореол $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$* · `eq:cosmo-zero-dark-residual`

$$
D(x) \;-\; \Bigl(\underbrace{8192 + 128\,\mu_x^2 + 128\,\mu_x\sum_{y\in x+O_2}\mu_y}_{D_{\mathrm{baryon}}(\mu)} \;-\; \underbrace{\sum_{y\in x+O_2}\mu_x\mu_y\,|A_{xy}|}_{\delta K(x)}\Bigr) \;\equiv\; 0. \tag{6}
$$

---

**[(7)](ch03.md#eq:cosmo-vacuum-halo-impedance)** · §3.2 — *Запрет частиц «тёмной материи» ($D_{\mathrm{dark}} \equiv 0$) и вакуумно-голономный ореол $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$* · `eq:cosmo-vacuum-halo-impedance`

$$
D_{\mathrm{vac}}(x) \;=\; 9856 \;-\; \sum_{y\in x+O_2} |A_{xy}|,
    \qquad
    D_{\mathrm{vac}}(x) \ne 9856 \;\Longleftrightarrow\; \sum_{y\in x+O_2} |A_{xy}| > 0. \tag{7}
$$

---

**[(8)](ch03.md#eq:cosmo-dm-baryon-16-over-3)** · §3.2 — *Запрет частиц «тёмной материи» ($D_{\mathrm{dark}} \equiv 0$) и вакуумно-голономный ореол $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$* · `eq:cosmo-dm-baryon-16-over-3`

$$
\frac{\Omega_{\mathrm{DM}}}{\Omega_b}
    = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}}
    = \frac{2048}{384}
    = \frac{V_{\mathrm{cuboct}}}{dV_{\mathrm{Voronoi}}}
    = \frac{2\, N_{\mathrm{hier}} }{d}
    = \frac{16}{3} \approx 5{,}3333 \tag{8}
$$

---

**[(9)](ch03.md#eq:cosmo-theta-rec-natural)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-theta-rec-natural`

$$
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ly}\alpha}}
    = \frac{1}{d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} }
    \quad\Longleftrightarrow\quad
    \frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}}
    = \frac{d}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} }
    \approx 0{,}01875 \tag{9}
$$

---

**[(10)](ch03.md#eq:cosmo-redshift-dilation)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-redshift-dilation`

$$
1 + z_{\mathrm{CMB}}
    = \left(\frac{N_{\mathrm{today}}}{N_{\mathrm{CMB}}}\right)^{(d-1)/d}
    \approx 1095{,}95
    \;\longleftrightarrow\;
    \frac{ N_{\mathrm{hier}} }{\alpha_{\mathrm{fs}}}
    \approx 1096{,}29 \tag{10}
$$

---

**[(11)](ch03.md#eq:cosmo-theta-cmb-natural)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-theta-cmb-natural`

$$
\begin{aligned}
    \frac{\Theta_{\mathrm{CMB}}}{E_{\mathrm{Ry}}}
    &= \frac{d\,\alpha_{\mathrm{fs}}}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} ^{d-1}},\\
    \frac{\Theta_{\mathrm{CMB}}}{m_e c^2}
    &= \frac{d\,\alpha_{\mathrm{fs}}^{d}}{(d-1)\,d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} ^{d-1}},
    \qquad
    \frac{\Theta_{\mathrm{CMB}}}{E_{\mathrm{HI}}}
    \approx d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} .
  \end{aligned} \tag{11}
$$

---

**[(12)](ch03.md#eq:cosmo-rdisc-geometric)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-rdisc-geometric`

$$
\begin{aligned}
    \Delta\varphi_{\mathrm{disc}}
    &= 1 + d_{\mathrm{out}}(E)\,|\triangle|
    = d_{\mathrm{in}}(\square)^2 + d_{\mathrm{out}}(E)^2
    = N_{\mathrm{shell}}(2) - 1
    = \frac{ N_{\mathrm{ring}} + N_\varphi + |\triangle|}{N_\varphi}
    = 41,\\
    r_{\mathrm{disc}}
    &= \frac{\Delta\varphi_{\mathrm{disc}}}{ N_{\mathrm{ring}} }
    = \frac{1 + d_{\mathrm{out}}(E)\,|\triangle|}{|\triangle|^d}
    = \frac{41}{512} \approx 0{,}0800781
  \end{aligned} \tag{12}
$$

---

**[(13)](ch03.md#eq:cosmo-theta-cmb-in-e0)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-theta-cmb-in-e0`

$$
\begin{aligned}
    \frac{\Theta_{\mathrm{rec}}}{E_0}
    &= \frac{d\,\alpha_{\mathrm{fs}}^{|\mathrm{N12}|}}{(d-1)\,d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} \,N_\varphi}\sqrt{\frac{(d-1)\lambda_H}{r_{\mathrm{disc}}}}
    \approx 2{,}959\times 10^{-29},\\
    \frac{\Theta_{\mathrm{CMB}}}{E_0}
    &= \frac{d\,\alpha_{\mathrm{fs}}^{N_\varphi}}{(d-1)\,d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\, N_{\mathrm{hier}} ^{d}\,N_\varphi}\sqrt{\frac{(d-1)\lambda_H}{r_{\mathrm{disc}}}}
    \approx 2{,}699\times 10^{-32}.
  \end{aligned} \tag{13}
$$

---

**[(14)](ch03.md#eq:cosmo-five-splitting-primes-zi)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-five-splitting-primes-zi`

$$
\begin{aligned}
  d_{\mathrm{out}}(E) &= 5 = (1+2i)(1-2i) = d_{\mathrm{in}}(V)^2 + d_{\mathrm{in}}(E)^2,\\
  N_\varphi &= 13 = (2+3i)(2-3i) = d_{\mathrm{in}}(E)^2 + d_{\mathrm{in}}(\triangle)^2,\\
  \Delta\varphi_{\mathrm{disc}} &= 41 = (4+5i)(4-5i) = d_{\mathrm{in}}(\square)^2 + d_{\mathrm{out}}(E)^2,\\
  \hat M &= 97 = (4+9i)(4-9i) = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2,\\
  \alpha_{\mathrm{geom}}^{-1} &= 137 = (4+11i)(4-11i) = d_{\mathrm{in}}(\square)^2 + \bigl(|\mathrm{N12}| - 1\bigr)^2.
\end{aligned} \tag{14}
$$

---

**[(15)](ch03.md#eq:cosmo-brahmagupta-65)** · §3.3 — *Две тепловые ванны и замкнутый вывод теплового кванта реликтового излучения в естественной шкале (без $k_{\mathrm{B}}$)* · `eq:cosmo-brahmagupta-65`

$$
d_{\mathrm{out}}(E)\,N_\varphi
  = d_{\mathrm{in}}(\square)^2 + d_{\mathrm{out}}(V)^2
  =  N_{\mathrm{hier}} ^2 + d_{\mathrm{in}}(V)^2
  = 65. \tag{15}
$$

---

**[(16)](ch03.md#eq:cosmo-bbn-yp-dh)** · §3.4 — *Двухкаскадная эволюция сида $\mathrm{IV}=263$ через полупериодное горлышко $\tau_{\mathrm{neck}} = N_{\mathrm{ring}}/2 = 256$ и природа ранних ядер JWST* · `eq:cosmo-bbn-yp-dh`

$$
Y_p = \frac{1}{d_{\mathrm{in}}(\square)}\!\left(1 - \frac{1}{d_{\mathrm{in}}(\square)\,N_\varphi}\right) \approx 0{,}24519,
    \qquad
    \frac{n_{\mathrm{D}}}{n_{\mathrm{H}}} = \frac{d_{\mathrm{out}}(E)^{d-1}}{d_{\mathrm{in}}(\square)\,N_\varphi}\,\alpha_{\mathrm{fs}}^{d-1} \approx 2{,}560\times 10^{-5} \tag{16}
$$

---

## [Обработка результатов измерений](ch05.md)

**[(17)](ch05.md#eq:expanded-uncertainty)** · §5.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{17}
$$

---

**[(18)](ch05.md#eq:indirect-func-def)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{18}
$$

---

**[(19)](ch05.md#eq:gum-linear)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{19}
$$

---

**[(20)](ch05.md#eq:gum-relative)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{20}
$$

---

**[(21)](ch05.md#eq:para-ps-tau)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{21}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(22)](ch05.md#eq:tau-relative-unc)** · §5.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{22}
$$

---

**[(23)](ch05.md#eq:student-ci)** · §5.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{23}
$$

---

**[(24)](ch05.md#eq:combined-unc)** · §5.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{24}
$$

---

**[(25)](ch05.md#eq:en-score)** · §5.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{25}
$$

---

**[(26)](ch05.md#eq:chi2-cov-metric)** · §5.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{26}
$$

---
