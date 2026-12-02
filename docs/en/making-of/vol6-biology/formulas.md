# Указатель формул

Полный указатель всех **51** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Цифровая геометрия ДНК/РНК, замок Уотсона–Крика и штрихкод большой бороздки](ch01.md)

**[(1)](ch01.md#eq:bio-hbond-quantum)** · §1.1 — *Вход из тома химии: изоэнергетический резонанс воды и соизмеримость пептидного шага* · `eq:bio-hbond-quantum`

$$
E_{\mathrm{HB}}
    = \frac{D_0(\text{H}_2)}{ \kappa ^2 N_{\mathrm{shell}}(2)}
    = \frac{BE_H}{d\, \kappa ^2 N_{\mathrm{shell}}(2)}
    = \frac{BE_H}{2^{\mathrm{frac\_bits}}-1}
    \approx 0{,}2160\ \mathrm{эВ}
    \approx 20{,}84\ \frac{\mathrm{кДж}}{\mathrm{моль}} \tag{1}
$$

---

**[(2)](ch01.md#eq:bio-peptide-commensurability)** · §1.1 — *Вход из тома химии: изоэнергетический резонанс воды и соизмеримость пептидного шага* · `eq:bio-peptide-commensurability`

$$
R(\text{C--N})
    = r_{\mathrm{cov}}(6) + r_{\mathrm{cov}}(7)
    = \frac{27 + 25}{13}\, \kappa \,a_0
    = \frac{52}{13}\, \kappa \,a_0
    = 4 \kappa \,a_0
    = 2 R_e(\text{H}_2)
    \approx 1{,}497\ \text{\normalfont\AA}. \tag{2}
$$

---

**[(3)](ch01.md#eq:bio-dna-stacking-step)** · §1.2 — *Трёхдорожечный замок Уотсона–Крика в гексагональном срезе $\{111\}$* · `eq:bio-dna-stacking-step`

$$
h_{\mathrm{stack}}(\text{B-DNA})
  = \lfloor B_V \rfloor\, \kappa \,a_0
  = 9 \kappa \,a_0
  \approx 3{,}368\ \text{\normalfont\AA} \tag{3}
$$

---

**[(4)](ch01.md#eq:bio-major-groove-code)** · §1.3 — *Четырёхслотовый штрихкод большой бороздки: чтение генома без расплетания спирали* · `eq:bio-major-groove-code`

$$
\begin{aligned}
  \text{A--T} &\longrightarrow [-,\ +,\ -,\ M], &\qquad
  \text{T--A} &\longrightarrow [M,\ -,\ +,\ -], \\
  \text{G--C} &\longrightarrow [-,\ -,\ +,\ 0], &\qquad
  \text{C--G} &\longrightarrow [0,\ +,\ -,\ -].
\end{aligned} \tag{4}
$$

---

**[(5)](ch01.md#eq:bio-nucleosome-147)** · §1.5 — *Почему основание — жёсткая плитка, а хромосома квантуется катушками по $N_{\mathrm{ball}}(d)=147$ пар оснований на $N_{\mathrm{hier}}=8$ гистонах* · `eq:bio-nucleosome-147`

$$
N_{\mathrm{nuc}}
    = N_{\mathrm{ball}}(d)
    = \sum_{k=0}^{d} N_{\mathrm{shell}}(k)
    = 1 +  N_{12} + N_{\mathrm{shell}}(2) + N_{\mathrm{shell}}(3)
    = 147\text{ пар оснований} \tag{5}
$$

---

## [Геометрический вывод генетического кода: почему $64\to 20+1=21$](ch02.md)

**[(6)](ch02.md#eq:bio-21-classes)** · §2.1 — *Откуда берутся $64$ кодона и $21$ смысловой класс* · `eq:bio-21-classes`

$$
\frac{N_{\mathrm{shell}}(2)}{2}
    = \frac{42}{2}
    = 21\text{ спиновую пару}
    = 6_V + 12_E + 3_\square, \tag{6}
$$

---

**[(7)](ch02.md#eq:bio-rumer-identity)** · §2.2 — *Симметрия Румера и тождество $N_{\mathrm{hier}} + N_\varphi = 8 + (12+1) = 21$* · `eq:bio-rumer-identity`

$$
\underbrace{ N_{\mathrm{hier}} }_{\text{8 семейных АК}}
  + \underbrace{\bigl( N_{12} + 1\bigr)}_{N_\varphi\,=\,12\text{ расщеплённых АК}\,+\,1\text{ Stop}}
  = 8 + (12 + 1)
  = 20 + 1
  = 21
  = \frac{N_{\mathrm{shell}}(2)}{2}. \tag{7}
$$

---

**[(8)](ch02.md#eq:bio-z4-register)** · §2.2 — *Симметрия Румера и тождество $N_{\mathrm{hier}} + N_\varphi = 8 + (12+1) = 21$* · `eq:bio-z4-register`

$$
b = (b_{\mathrm{ring}} \ll 1) \;\big|\; b_{\mathrm{keto}} \;\in\; \mathbb{Z}_4 = \{0, 1, 2, 3\}, \tag{8}
$$

---

**[(9)](ch02.md#eq:bio-rumer-bitwise-xor)** · §2.2 — *Симметрия Румера и тождество $N_{\mathrm{hier}} + N_\varphi = 8 + (12+1) = 21$* · `eq:bio-rumer-bitwise-xor`

$$
\mathcal{R}(s) = s \oplus \texttt{0b1111} = 15 - s, \tag{9}
$$

---

**[(10)](ch02.md#eq:bio-splicing-shell-window)** · §2.2 — *Симметрия Румера и тождество $N_{\mathrm{hier}} + N_\varphi = 8 + (12+1) = 21$* · `eq:bio-splicing-shell-window`

$$
j - N_{\mathrm{shell}}(2) \;\le\; i_{\mathrm{branch}} \;\le\; j - N_{\mathrm{shell}}(1)
    \qquad\bigl([j - 42,\ j - 12]\bigr), \tag{10}
$$

---

## [Ко-трансляционный фолдинг белка за $O(1)$ на шаг без парадокса Левинталя](ch03.md)

**[(11)](ch03.md#eq:bio-inverse-groove-reader)** · §3.4 — *Теорема об обратимости фолдинга и конструктивном синтезе белка и гена за $O(L)\in\mathrm{P}$* · `eq:bio-inverse-groove-reader`

$$
\mathrm{synth}(3) = 2\ (\text{Arg}),\quad
    \mathrm{synth}(2) = 15\ (\text{Gln}),\quad
    \mathrm{synth}(1) = 19\ (\text{Glu}),\quad
    \mathrm{synth}(0) = 3\ (\text{Ala}), \tag{11}
$$

---

## [От молекулярных замков к клеточному автомату и 3D-онтогенезу](ch04.md)

**[(12)](ch04.md#eq:bio-vesicle-24-contacts)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-vesicle-24-contacts`

$$
N_{\mathrm{contacts}}(S_1) = \frac{1}{2}\, N_{12} \,d_{\mathrm{lat}}(V) = \frac{12\times 4}{2} = 24 = |E_{\mathrm{cuboct}}| \tag{12}
$$

---

**[(13)](ch04.md#eq:bio-cortex-42-neurons)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-cortex-42-neurons`

$$
N_{\mathrm{col}} = |\square|\cdot d_{\mathrm{soft}} = 6 \times 7 = 42 = N_{\mathrm{shell}}(2)\text{ нейронов}, \tag{13}
$$

---

**[(14)](ch04.md#eq:bio-cortex-41-divisions)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-cortex-41-divisions`

$$
N_{\mathrm{div}} = N_{\mathrm{col}} - 1 = N_{\mathrm{shell}}(2) - 1 = 41 = \Delta\varphi_{\mathrm{disc}}, \tag{14}
$$

---

**[(15)](ch04.md#eq:bio-cortex-147-contacts)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-cortex-147-contacts`

$$
N_{\mathrm{contacts}}(\text{col})
    = |\square|\cdot N_{12} + \bigl(|\square| - 1\bigr)\cdot d\,d_{\mathrm{out}}(E)
    = 6\times 12 + 5\times 15
    = 72 + 75
    = 147
    = N_{\mathrm{ball}}(d)! \tag{15}
$$

---

**[(16)](ch04.md#eq:bio-euler-vesicle-2)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-euler-vesicle-2`

$$
\chi_{\mathrm{2D}}(S_1) = V - E + \bigl(F_\triangle + F_\square^{\mathrm{surf}}\bigr) = 12 - 24 + (8 + 6) = 2 = \chi(S^2),\qquad
    (\beta_0,\beta_1,\beta_2) = (1,0,1). \tag{16}
$$

---

**[(17)](ch04.md#eq:bio-euler-tube-0)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-euler-tube-0`

$$
\chi_{\mathrm{2D}}(\mathrm{Tube}_R)
    = 6R - (16R - 10) + 10(R-1)
    \equiv 0 = \chi(S^1\times I),\quad
    \beta = (1,1,0). \tag{17}
$$

---

**[(18)](ch04.md#eq:bio-euler-column-41)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-euler-column-41`

$$
\chi_{\mathrm{2D}}(\mathrm{Col}_6)
    = V(6) - E(6) + F_\triangle(6)
    = 42 - 147 + 146
    = 41 = \Delta\varphi_{\mathrm{disc}}. \tag{18}
$$

---

**[(19)](ch04.md#eq:env-list-homomorphism)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:env-list-homomorphism`

$$
\begin{aligned}
    \mathrm{envSumMuListOp}(\mathcal{E}_1\mathbin{++}\mathcal{E}_2) &= \mathrm{envSumMuListOp}(\mathcal{E}_1) + \mathrm{envSumMuListOp}(\mathcal{E}_2),\\
    \mathrm{envZrListOp}(d,\mu_x,\mathcal{E}_1\mathbin{++}\mathcal{E}_2) &= \mathrm{envZrListOp}(d,\mu_x,\mathcal{E}_1) + \mathrm{envZrListOp}(d,\mu_x,\mathcal{E}_2),\\
    \mathrm{envZiListOp}(d,\mu_x,\mathcal{E}_1\mathbin{++}\mathcal{E}_2) &= \mathrm{envZiListOp}(d,\mu_x,\mathcal{E}_1) + \mathrm{envZiListOp}(d,\mu_x,\mathcal{E}_2).
  \end{aligned} \tag{19}
$$

---

**[(20)](ch04.md#eq:bio-operator-identities-clean)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:bio-operator-identities-clean`

$$
\begin{aligned}
    \mathrm{codonSpaceOp}(d) &= K_P(d),\\
    \mathrm{c0OverCSqOp}(d)\cdot\mathrm{aminoAcidClassesOp}(d) &= \mathrm{cuboctShellSizeOp}\bigl(d,\mathrm{c0OverCSqOp}(d)\bigr),\\
    \mathrm{c0OverCSqOp}(d)\cdot\mathrm{hBondDivisorOp}(d) &= d\cdot\mathrm{cuboctShellSizeOp}\bigl(d,\mathrm{c0OverCSqOp}(d)\bigr),
  \end{aligned} \tag{20}
$$

---

**[(21)](ch04.md#eq:ontogeny-genesis-operator-invariants)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:ontogeny-genesis-operator-invariants`

$$
\begin{aligned}
      \mathrm{tissueEuler2DOp}\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,0,0,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= \mathrm{c0OverCSqOp}(d),\\
      \mathrm{tissueEuler2DOp}\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,1,0,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= 0\quad (\forall R\in\mathbb{Z}),\\
      V\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,1,1,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= \mathrm{cuboctShellSizeOp}\bigl(d,\mathrm{c0OverCSqOp}(d)\bigr),\\
      V\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,1,1,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) - \mu_{\mathrm{vac}}(d) &= \Delta\varphi_{\mathrm{disc}}(d),\\
      E\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,1,1,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= \mathrm{cuboctBallOp}(d),\\
      \mathrm{tissueEuler2DOp}\bigl(\mathrm{ontogenyGenesisInEnvOp}(d,0,1,1,0,\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= \Delta\varphi_{\mathrm{disc}}(d).
    \end{aligned} \tag{21}
$$

---

**[(22)](ch04.md#eq:inverse-phenotype-compiler-identity)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:inverse-phenotype-compiler-identity`

$$
\begin{aligned}
    \forall m_{\mathrm{env}}\in\bigl\{-\mu_{\mathrm{vac}}(d),0,+\mu_{\mathrm{vac}}(d)\bigr\},\;\;
    \forall \chi_{\mathrm{target}}\in\bigl\{\mathrm{c0OverCSqOp}(d),0,\Delta\varphi_{\mathrm{disc}}(d)\bigr\},\qquad
    \mathrm{tissueEuler2DOp}\bigl(\mathrm{compilePhenotypeInEnvOp}(d,\chi_{\mathrm{target}},m_{\mathrm{env}},\Delta\varphi_{\mathrm{disc}}(d),R)\bigr) &= \chi_{\mathrm{target}},\\
    \forall b\in\mathbb{Z}_{d_{\mathrm{in}}(\square)},\qquad
    \mathrm{grooveReadOp}\bigl(d,\mathrm{grooveSynthOp}(d,b)\bigr) = b
    \;\wedge\;
    \mathrm{decodeFrameProtectedCodonOp}\bigl(d,\mathrm{encodeFrameProtectedCodonOp}(d,b)\bigr) &= b,
  \end{aligned} \tag{22}
$$

---

**[(23)](ch04.md#eq:generative-biometal-discovery)** · §4.2 — *Теорема об инвариантах 3D-органогенеза и шестислойной колонки коры мозга ($41,\ 42,\ 63,\ 147$)* · `eq:generative-biometal-discovery`

$$
\begin{aligned}
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{tetrapyrroleCageChargeOp}(d),\,0,\,\Delta\varphi_{\mathrm{disc}}(d)-\mu_{\mathrm{vac}}(d)\bigr) &= \bigl[\mathrm{zMagnesiumOp}(d)\bigr],\\
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{tetrapyrroleCageChargeOp}(d),\,0,\,\mathrm{cuboctBall2Op}(d)\bigr) &= \bigl[d^d\bigr],\\
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{tetrapyrroleCageChargeOp}(d),\,0,\,\mathrm{c0OverCSqOp}(d)\cdot\mathrm{nuclearMagicHighOp}(d,d_{\mathrm{in}}(\square))\bigr) &= \bigl[\mathrm{zNickelOp}(d)\bigr],\\
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{tetrapyrroleCageChargeOp}(d),\,\mathrm{c0OverCSqOp}(d)\cdot\mathrm{zOxygenOp}(d),\,K_P(d)+|\square(d)|\bigr) &= \bigl[\mathrm{zIronOp}(d)\bigr],\\
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{zSulfurOp}(d),\,0,\,\mathrm{cuboctShellSizeOp}(d,\mathrm{c0OverCSqOp}(d))\bigr) &= \bigl[\mathrm{zIronOp}(d)\bigr],\\
    \mathrm{discoverBioMetalInCageOp}\bigl(K_P(d),\,\mathrm{c0OverCSqOp}(d)\cdot\mathrm{zSulfurOp}(d),\,\mathrm{c0OverCSqOp}(d)\cdot\mathrm{zNitrogenOp}(d),\,K_P(d)+|N(d)|\bigr) &= \bigl[d\cdot\mathrm{zNeonOp}(d)\bigr],
  \end{aligned} \tag{23}
$$

---

## [Геометрическая фрустрация кубооктаэдра, законы генетики на $\mathbb{Z}_4$ и архитектура трёх планетарных типов жизни](ch05.md)

**[(24)](ch05.md#eq:bio-tet-oct-dihedral-complement)** · §5.1 — *Тождество угловой фрустрации $\arccos(+1/3)+\arccos(-1/3)=\pi$: периодический кристалл против тетраэдрической спирали Бурдейка и Коксетера* · `eq:bio-tet-oct-dihedral-complement`

$$
\begin{aligned}
    \arccos\!\left(+\frac{1}{d}\right) + \arccos\!\left(-\frac{1}{d}\right) &\equiv \pi\quad (180^\circ),\\
    \Delta\theta_{\mathrm{frust}} &= 2\pi - d_{\mathrm{out}}(E)\arccos\!\left(+\frac{1}{d}\right) \approx 7{,}3561^\circ > 0.
  \end{aligned} \tag{24}
$$

---

**[(25)](ch05.md#eq:bio-three-life-5-6-7-law)** · §5.1 — *Тождество угловой фрустрации $\arccos(+1/3)+\arccos(-1/3)=\pi$: периодический кристалл против тетраэдрической спирали Бурдейка и Коксетера* · `eq:bio-three-life-5-6-7-law`

$$
\begin{aligned}
    R_{\mathrm{bond}}^{(m)} &= \left(d_{\mathrm{in}}(\square) + m\,\frac{d-1}{d}\right) \kappa a_0
    = \frac{2\bigl(|\square| + m\bigr)}{d}\, \kappa a_0
    \in \left\{\frac{10}{3},\; 4,\; \frac{14}{3}\right\} \kappa a_0,\\
    L_{\mathrm{TM}}^{(m)} &= \bigl( N_{12} + |\square|\bigr) R_{\mathrm{bond}}^{(m)}
    = \bigl(|\square| + m\bigr)\, N_{12} \, \kappa a_0
    \in \bigl\{5,\; 6,\; 7\bigr\}\cdot 12 \kappa a_0 = \bigl\{60,\; 72,\; 84\bigr\} \kappa a_0,\\
    h_{\mathrm{stack}}^{(m)} &= \frac{\mathrm{mod\_bits}}{d_{\mathrm{in}}(\square)}\,R_{\mathrm{bond}}^{(m)}
    = \frac{3\bigl(|\square| + m\bigr)}{2}\, \kappa a_0
    \in \bigl\{7{,}5,\; 9{,}0,\; 10{,}5\bigr\} \kappa a_0,
  \end{aligned} \tag{25}
$$

---

**[(26)](ch05.md#eq:bio-synonymous-transition-fractions)** · §5.2 — *Вывод законов классической, молекулярной и эпигенетической генетики из регистра $\mathbb{Z}_4$* · `eq:bio-synonymous-transition-fractions`

$$
\begin{aligned}
    f_{\mathrm{stems}}(\mathrm{Ti}_3) &= \frac{2d_{\mathrm{out}}(V)}{2 N_{\mathrm{hier}} } = \frac{14}{16} = \frac{7}{8} = 87{,}5\%,\\
    f_{\mathrm{codons}}(\mathrm{Ti}_3) &= \frac{d_{\mathrm{out}}(E) N_{12} }{2^{\mathrm{frac\_bits}}} = \frac{60}{64} = \frac{15}{16} = 93{,}75\%.
  \end{aligned} \tag{26}
$$

---

**[(27)](ch05.md#eq:bio-kleiber-allometry-exponents)** · §5.3 — *Универсальная аллометрия Клейбера $3/4$, температурный гомеостаз и биоэнергетика трёх планетарных типов жизни ($m\in\{-1,0,+1\}$)* · `eq:bio-kleiber-allometry-exponents`

$$
\begin{aligned}
    \alpha_{\mathrm{Kleiber}} &= \frac{d}{d_{\mathrm{in}}(\square)} = \frac{3}{4} = 0{,}75,\qquad
    \beta_{\mathrm{freq}} = -\frac{d_{\mathrm{in}}(V)}{d_{\mathrm{in}}(\square)} = -\frac{1}{4},\\
    \gamma_{\mathrm{life}} &= +\frac{d_{\mathrm{in}}(V)}{d_{\mathrm{in}}(\square)} = +\frac{1}{4},\qquad
    \beta_{\mathrm{freq}} + \gamma_{\mathrm{life}} \equiv 0 \implies f\cdot \tau_{\mathrm{life}} \propto M^0 = \mathrm{const}.
  \end{aligned} \tag{27}
$$

---

**[(28)](ch05.md#eq:bio-homeothermy-setpoint)** · §5.3 — *Универсальная аллометрия Клейбера $3/4$, температурный гомеостаз и биоэнергетика трёх планетарных типов жизни ($m\in\{-1,0,+1\}$)* · `eq:bio-homeothermy-setpoint`

$$
\begin{aligned}
    T_{\mathrm{homeo}}^{(m)} &= T_{\mathrm{melt}}^{(m)} + \frac{T_{\mathrm{boil}}^{(m)} - T_{\mathrm{melt}}^{(m)}}{d}
    = \frac{ N_{12} - 2}{d^4}\,T_{\mathrm{soft}}^{(m)}
    = \frac{10}{81}\,T_{\mathrm{soft}}^{(m)}\\[0.3em]
    &\approx \begin{cases}
      88{,}40\ \text{К}\ (-184{,}8\,^\circ\text{C}), & m = -1\ (\text{Титан: моря } \mathrm{CH_4}\text{--}\mathrm{C_2H_6},\ 90{,}6\text{--}93{,}7\ \text{К}),\\
      309{,}40\ \text{К}\ (+36{,}25\,^\circ\text{C}), & m = 0\ (\text{Земля: гомойотермия } 36\text{--}38\,^\circ\text{C}),\\
      618{,}81\ \text{К}\ (+345{,}7\,^\circ\text{C}), & m = +1\ (\text{Венера / конденсированные расплавы}).
    \end{cases}
  \end{aligned} \tag{28}
$$

---

**[(29)](ch05.md#eq:bio-atp-synthase-stoichiometry-energy)** · §5.3 — *Универсальная аллометрия Клейбера $3/4$, температурный гомеостаз и биоэнергетика трёх планетарных типов жизни ($m\in\{-1,0,+1\}$)* · `eq:bio-atp-synthase-stoichiometry-energy`

$$
\begin{aligned}
    \bigl|\Delta G_{0}^{(m)}\bigr| &= d\,s_0\,E_{\mathrm{soft}}^{(m)} \;=\; \frac{3}{2}E_{\mathrm{soft}}^{(m)} \;\approx\; \{8{,}93,\ 31{,}26,\ 62{,}51\}\ \text{кДж}\cdot\text{моль}^{-1}, \\
    \bigl|\Delta G_{\mathrm{vivo}}^{(m)}\bigr| &= \frac{ N_{\mathrm{hier}} }{d}\,E_{\mathrm{soft}}^{(m)} \;=\; \frac{8}{3}E_{\mathrm{soft}}^{(m)} \;\approx\; \{15{,}88,\ 55{,}57,\ 111{,}13\}\ \text{кДж}\cdot\text{моль}^{-1}, \\
    \frac{\bigl|\Delta G_{\mathrm{vivo}}^{(m)}\bigr|}{\Theta_{\mathrm{homeo}}^{(m)}}
    &= \frac{ N_{\mathrm{hier}} / d}{( N_{12} - 2)/d^4}
    = \frac{8/3}{10/81}
    \equiv \frac{108}{5} = 21{,}6.
  \end{aligned} \tag{29}
$$

---

**[(30)](ch05.md#eq:bio-hodgkin-huxley-potentials)** · §5.4 — *Электрофизиология мембран, фотосинтетические окна трёх миров ($m\in\{-1,0,+1\}$) и самосборка капсидов по оболочкам $N_{\mathrm{shell}}(m) = 10m^2+2$* · `eq:bio-hodgkin-huxley-potentials`

$$
\begin{aligned}
    V_{\mathrm{rest}}^{(m)} &= -\frac{d^3}{ N_{12} - 2}\,V_T^{(m)}
    = -\frac{27}{10}\cdot\frac{10}{81}\,V_{\mathrm{soft}}^{(m)}
    \equiv -\frac{V_{\mathrm{soft}}^{(m)}}{d}
    \approx \bigl\{-20{,}6,\ -72{,}0,\ -144{,}0\bigr\}\ \text{мВ},\\
    V_{\mathrm{peak}}^{(m)} &= +\frac{V_{\mathrm{soft}}^{(m)}}{|\square|}
    \approx \bigl\{+10{,}3,\ +36{,}0,\ +72{,}0\bigr\}\ \text{мВ},\quad
    \Delta V_{\mathrm{spike}}^{(m)} = s_0 V_{\mathrm{soft}}^{(m)}
    \approx \bigl\{30{,}9,\ 108{,}0,\ 216{,}0\bigr\}\ \text{мВ}
  \end{aligned} \tag{30}
$$

---

**[(31)](ch05.md#eq:bio-three-worlds-photosynthesis-windows)** · §5.4 — *Электрофизиология мембран, фотосинтетические окна трёх миров ($m\in\{-1,0,+1\}$) и самосборка капсидов по оболочкам $N_{\mathrm{shell}}(m) = 10m^2+2$* · `eq:bio-three-worlds-photosynthesis-windows`

$$
\bigl[\lambda_{13}^{(m)},\; \lambda_{8}^{(m)}\bigr] = \begin{cases}
      \bigl[1{,}55,\; 2{,}51\bigr]\ \text{мкм}, & m = -1\ (\text{Титан: ИК-окна смога } 1{,}5\text{ и } 2{,}0\text{--}2{,}5\ \text{мкм}),\\
      \bigl[441{,}6,\; 717{,}6\bigr]\ \text{нм}, & m = 0\ (\text{Земля: пик Соре } 440\ \text{нм и край } P_{700}),\\
      \bigl[220{,}8,\; 358{,}8\bigr]\ \text{нм}, & m = +1\ (\text{Венера: УФ-поглотитель облаков } 220\text{--}360\ \text{нм}).
    \end{cases} \tag{31}
$$

---

**[(32)](ch05.md#eq:bio-caspar-klug-shells)** · §5.4 — *Электрофизиология мембран, фотосинтетические окна трёх миров ($m\in\{-1,0,+1\}$) и самосборка капсидов по оболочкам $N_{\mathrm{shell}}(m) = 10m^2+2$* · `eq:bio-caspar-klug-shells`

$$
\begin{aligned}
    N_{\mathrm{capsomers}}(T) &= ( N_{12} - 2)T + 2 = 10T + 2,\\
    N_{\mathrm{capsomers}}(n^2) &\equiv N_{\mathrm{shell}}(n) = 10n^2 + 2 \in \{12,\ 42,\ 92,\ 162,\ 252\}\quad (n=1\ldots 5)
  \end{aligned} \tag{32}
$$

---

**[(33)](ch05.md#eq:bio-burgi-dunitz-angle)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-burgi-dunitz-angle`

$$
\theta_{\mathrm{BD}} = \theta_{\mathrm{oct}} = \arccos\!\left(-\frac{1}{d}\right) = \arccos\!\left(-\frac{1}{3}\right) \approx 109{,}47^\circ, \tag{33}
$$

---

**[(34)](ch05.md#eq:bio-catalytic-barrier-ladder)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-catalytic-barrier-ladder`

$$
\begin{aligned}
    E_a^{(0\text{ замков})} &=  N_{\mathrm{hier}} E_{\mathrm{soft}}^{(m)} = \mathbf{8\,E_{\mathrm{soft}}^{(m)}}
    \approx \bigl\{47{,}6,\ \mathbf{166{,}7},\ 333{,}4\bigr\}\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{без фермента}),\\
    E_a^{(1\text{ замок})} &= ( N_{\mathrm{hier}} - d)E_{\mathrm{soft}}^{(m)} = \mathbf{5\,E_{\mathrm{soft}}^{(m)}}
    \approx \bigl\{29{,}8,\ \mathbf{104{,}2},\ 208{,}4\bigr\}\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{одна триада}),\\
    E_a^{(2\text{ замка})} &= d\,E_{\mathrm{soft}}^{(m)} = \mathbf{3\,E_{\mathrm{soft}}^{(m)}}
    \approx \bigl\{17{,}9,\ \mathbf{62{,}5},\ 125{,}0\bigr\}\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{протеазы и рибосома}),\\
    E_a^{(3\text{ замка})} &= s_0 E_{\mathrm{soft}}^{(m)} = \mathbf{\frac{1}{2}\,E_{\mathrm{soft}}^{(m)}}
    \approx \bigl\{2{,}98,\ \mathbf{10{,}42},\ 20{,}84\bigr\}\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{металлоферменты}).
  \end{aligned} \tag{34}
$$

---

**[(35)](ch05.md#eq:bio-richards-fusion-invariants)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-richards-fusion-invariants`

$$
\Sigma_{\mathrm{I\to II}}^{(\mathrm{iso})} = \frac{\mathrm{mod\_bits}}{d_{\mathrm{out}}(V)} = \mathbf{\frac{9}{7} \approx 1{,}286},\qquad
      \Sigma_{\mathrm{I\to II}}^{(K_4)} = \frac{(d-1)\,\mathrm{mod\_bits}}{d_{\mathrm{out}}(V)} = \mathbf{\frac{18}{7} \approx 2{,}571} \tag{35}
$$

---

**[(36)](ch05.md#eq:bio-trouton-vaporization-invariants)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-trouton-vaporization-invariants`

$$
\Sigma_{\mathrm{II\to III}}^{(\mathrm{assoc})} = \frac{d-1}{4/27} = \frac{d^3}{d_{\mathrm{in}}(E)} = \mathbf{\frac{27}{2} = 13{,}5},\qquad
      \Sigma_{\mathrm{II\to III}}^{(\mathrm{iso})} = \frac{27}{2} - d = \mathbf{\frac{21}{2} = 10{,}5} \tag{36}
$$

---

**[(37)](ch05.md#eq:bio-guldberg-and-critical-z)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-guldberg-and-critical-z`

$$
\frac{\theta_{\mathrm{lock}}^{(2)}}{\theta_{\mathrm{crit}}} = \mathbf{\frac{31}{54} \approx 0{,}574},\qquad
      Z_c \in \left\{\frac{d}{ N_{\mathrm{hier}} },\; \frac{d_{\mathrm{out}}(V)}{2 N_{12} },\; \frac{d}{N_\varphi}\right\}
      = \left\{\mathbf{\frac{3}{8}},\; \mathbf{\frac{7}{24} \approx 0{,}2917},\; \mathbf{\frac{3}{13} \approx 0{,}2308}\right\} \tag{37}
$$

---

**[(38)](ch05.md#eq:bio-pitzer-acentric-and-lee-kesler)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-pitzer-acentric-and-lee-kesler`

$$
\begin{aligned}
      \omega(k_{\mathrm{open}}) &= \frac{k_{\mathrm{open}}}{2\,N_\varphi} = \frac{k_{\mathrm{open}}}{26},\quad
      \omega(\mathrm{H_2O}) = \frac{\mathrm{mod\_bits}}{2\,N_\varphi} = \mathbf{\frac{9}{26} \approx 0{,}3462},\quad
      \frac{Z_c(\mathrm{H_2O})}{\omega(\mathrm{H_2O})} \equiv \mathbf{\frac{2}{3}},\\
      Z_c(\omega) &= \frac{d_{\mathrm{out}}(V)}{2 N_{12} } - \frac{1}{ N_{12} }\,\omega
      = \mathbf{\frac{7}{24} - \frac{1}{12}\,\omega} \approx 0{,}2917 - 0{,}0833\,\omega
    \end{aligned} \tag{38}
$$

---

**[(39)](ch05.md#eq:bio-3d-critical-exponents)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-3d-critical-exponents`

$$
\begin{aligned}
      \alpha_{\mathrm{crit}} &= \mathbf{\frac{1}{9} \approx 0{,}1111},\quad
      \nu = \mathbf{\frac{17}{27} \approx 0{,}6296},\quad
      \eta = \mathbf{\frac{2}{55} \approx 0{,}03636},\\
      \beta &= \mathbf{\frac{323}{990} \approx 0{,}3263},\quad
      \gamma = \mathbf{\frac{68}{55} \approx 1{,}2364},\quad
      \delta = \mathbf{\frac{91}{19} \approx 4{,}7895}
    \end{aligned} \tag{39}
$$

---

**[(40)](ch05.md#eq:bio-peroxide-disproportionation-enthalpy)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-peroxide-disproportionation-enthalpy`

$$
\begin{aligned}
    -\Delta H_{\mathrm{rxn}}^{\circ}(\text{г}) &= d_{\mathrm{out}}(E)\,E_{\mathrm{HB}} = \mathbf{5\,E_{\mathrm{HB}}} \approx 104{,}19\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{NIST: } 105{,}52),\\
    -\Delta H_{\mathrm{rxn}}^{\circ}(\text{ж}) &= \left(d_{\mathrm{out}}(E) - s_0\right)E_{\mathrm{HB}} = \mathbf{\frac{9}{2}\,E_{\mathrm{HB}}} \approx 93{,}77\ \text{кДж}\cdot\text{моль}^{-1}\quad (\text{NIST: } 98{,}05).
  \end{aligned} \tag{40}
$$

---

**[(41)](ch05.md#eq:bio-planetary-blanket-pauli-heisenberg)** · §5.5 — *Четыре класса элементарных механизмов химических реакций на кликах $\mathcal{C}_{13}$ и модульное гашение барьера ферментами в классе $\mathrm{P}$* · `eq:bio-planetary-blanket-pauli-heisenberg`

$$
\begin{aligned}
    \frac{F_{\mathrm{surf}}}{F_{\mathrm{trop}}} &= \frac{\Phi_{\mathrm{Pauli}}}{|\mathcal{E}_{\mathrm{Heis}}|} = \frac{256}{81} = \left(\frac{4}{3}\right)^{\!4}
    \implies \frac{T_{\mathrm{surf}}^{(m)}}{T_{\mathrm{trop}}^{(m)}} = \frac{d_{\mathrm{in}}(\square)}{d} = \mathbf{\frac{4}{3}},\\
    T_{\mathrm{trop}}^{(m)} &= \mathbf{\frac{7}{81}\,T_{\mathrm{soft}}^{(m)}} \approx \bigl\{61{,}9,\ \mathbf{216{,}58},\ 433{,}2\bigr\}\ \text{К},\\
    T_{\mathrm{surf}}^{(m)} &= \mathbf{\frac{28}{243}\,T_{\mathrm{soft}}^{(m)}} \approx \bigl\{82{,}5,\ \mathbf{288{,}77},\ 577{,}5\bigr\}\ \text{К}
  \end{aligned} \tag{41}
$$

---

## [Обработка результатов измерений](ch07.md)

**[(42)](ch07.md#eq:expanded-uncertainty)** · §7.2 — *Прямые измерения* · `eq:expanded-uncertainty`

$$
U(x) \;=\; k\,u(x), \qquad k \;\approx\; 2, \tag{42}
$$

---

**[(43)](ch07.md#eq:indirect-func-def)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:indirect-func-def`

$$
y \;=\; f(x_1, \dots, x_n) \tag{43}
$$

---

**[(44)](ch07.md#eq:gum-linear)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-linear`

$$
u^2(y) \;=\; \sum_{i=1}^{n}\left(\frac{\partial f}{\partial x_i}\right)^{\!2} u^2(x_i)
  + 2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\,r_{ij}\,u(x_i)\,u(x_j), \tag{44}
$$

---

**[(45)](ch07.md#eq:gum-relative)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:gum-relative`

$$
\left(\frac{u(y)}{|y|}\right)^{\!2}
  \;\approx\; \sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^{\!2}
  + 2\sum_{i<j} a_i a_j r_{ij}\frac{u(x_i)}{x_i}\frac{u(x_j)}{x_j}. \tag{45}
$$

---

**[(46)](ch07.md#eq:para-ps-tau)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:para-ps-tau`

$$
\tau \;=\; \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^{\,5}}. \tag{46}
$$

*где:*

- $\hbar$ — приведённая постоянная Планка `[Дж·с]`

- $m_e$ — масса покоя электрона `[кг]`

- $c$ — скорость света в вакууме `[м/с]`

- $\alpha_{\mathrm{fs}}$ — постоянная тонкой структуры `[1, безразм.]`

---

**[(47)](ch07.md#eq:tau-relative-unc)** · §7.3 — *Косвенные измерения и перенос неопределённости* · `eq:tau-relative-unc`

$$
\frac{u(\tau)}{\tau}
  \;\approx\; \frac{u(m_e)}{m_e} + 5\,\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}. \tag{47}
$$

---

**[(48)](ch07.md#eq:student-ci)** · §7.4 — *Выборка, стандартная ошибка и распределение Стьюдента* · `eq:student-ci`

$$
\bar{x} \;\pm\; t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}. \tag{48}
$$

---

**[(49)](ch07.md#eq:combined-unc)** · §7.5 — *Сравнение с эталоном* · `eq:combined-unc`

$$
u_{\mathrm{comb}} \;=\; \sqrt{u_{\mathrm{mod}}^2 + u_{\mathrm{ref}}^2}, \tag{49}
$$

---

**[(50)](ch07.md#eq:en-score)** · §7.5 — *Сравнение с эталоном* · `eq:en-score`

$$
E_n \;=\; \frac{|y_{\mathrm{mod}} - y_{\mathrm{ref}}|}{u_{\mathrm{comb}}}. \tag{50}
$$

---

**[(51)](ch07.md#eq:chi2-cov-metric)** · §7.6 — *Совместная проверка нескольких наблюдаемых* · `eq:chi2-cov-metric`

$$
\chi^2 \;=\; (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}})^{\mathsf{T}}
  \Sigma^{-1} (\mathbf{y}_{\mathrm{mod}} - \mathbf{y}_{\mathrm{ref}}). \tag{51}
$$

---
