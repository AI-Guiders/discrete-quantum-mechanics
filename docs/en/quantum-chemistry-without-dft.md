# Квантовая химия без эмпирических функционалов DFT: полная операторная карточка валидации

**Назначение документа:** замкнутая сводка из Главы 5 Монографии I (`docs/ru/books/book1-monograph/ch06.md`), Главы 8 Книги III (`docs/ru/books/book3-engineering/ch08.md`), Тома 5 (`docs/ru/making-of/vol5-chemistry/`) и формальных модулей Lean 4 (`lean/MtCarrier/ChemicalBonding.lean`, `lean/MtCarrier/MendeleevPeriodicTable.lean`, `lean/MtCarrier/NuclearShells.lean`), построенная по схеме **Вход $\to$ Теорема $\to$ Выход (сверка с NIST и теоремами Lean 4)**.

---

## 0. В чём главное отличие от Кон–Шэмовского DFT (B3LYP / PBE0 / DM21)

В стандартном методе функционала плотности (DFT) пространство считается непрерывным $\mathbb{R}^3$, орбитали раскладываются по гауссовым базисам (`def2-TZVP`, `6-31G*`), а вся многочастичная физика прячется в неизвестный обменно-корреляционный функционал $E_{\mathrm{xc}}[\rho]$, который подгоняют под обучающие выборки (откуда растут ноги у проблемы дробного заряда/спина и переобучения нейросетевых функционалов вроде `DM21`).

В дискретной модели на решётке ГЦК (кубооктаэдр $O_2(3)$) и фазовом кольце $\mathbb{Z}_{512}$ никакого $E_{\mathrm{xc}}[\rho]$ нет. Модель состоит из **двух уровней**:

1. **Аналитические инварианты координационных сфер $S_k$ и графового оператора Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$:** дают в замкнутом виде (без вариационного цикла SCF) структуру периодов, ядерные магические числа, эффективные заряды экранирования $Z_{\mathrm{eff}}(Z)$, ковалентные радиусы $r_{\mathrm{cov}}^{(b)}(Z)$, валентные углы гидридов и квант водородной связи $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}}/63$.
2. **Полная многочастичная операторная динамика произвольного молекулярного окружения на $\mathbb{Z}^3 \times \mathbb{Z}_{512}$ (`lean/MtCarrier/ChemicalBonding.lean`, `MendeleevPeriodicTable.lean`, `NuclearShells.lean`):** для произвольного набора соседей/заместителей/растворителя $\mathrm{env} = [(\mu_1, d\varphi_1), \dots, (\mu_m, d\varphi_m)]$ и 3D-поля $\Psi \in \mathrm{FieldState}$ действуют точные билинейные операторы продольной и поперечной голономии $\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}$, разностный вронскиан связи и инкапсулированный 3D-автомат $\mathrm{runCarrierAutomatonOp}(d, t, \Psi_{\mathrm{in}})$.

---

## 1. ВХОД: геометрические константы из предыдущих звеньев цепи

> **Откуда берутся $d = 3$, кубооктаэдр $O_2(3)$ и кольцо $\mathbb{Z}_{512}$ без единого постулированного числа?**
> Полный вывод за 5 минут выделен в соседнюю карточку **[Звено 1. Откуда берутся $d=3$, кубооктаэдр $O_2(3)$ и фазовое кольцо $\mathbb{Z}_{512}$](origin-of-d3-and-z512.md)**: из отсутствия у неделимой ячейки внешней памяти следует равенство мощности множества состояний ветвления ячейки ($1 + 2^d$) и размерности матрицы осевых переходов $M_d(\mathbb{Q})$ ($d^2$), откуда $1 + 2^d = d^2 \implies d = 3$ (единственное решение в $\mathbb{N}_{>1}$), разрядность регистра $\mathrm{mod\_bits}(3) = d^2 = 9\text{ бит}$, а период фазового кольца равен $N_{\mathrm{ring}}(3) = 2^{3^2} = 2^9 = 512$ ($\mathbb{Z}_{512}$).

Ниже перечислены **все** константы, которые приходят в химическое звено сверху (из [Звена 1](origin-of-d3-and-z512.md) и Звена 4). Никаких свободных параметров в формулах ниже нет:

| Константа | Обозначение | Точное значение | Откуда пришла (предыдущие звенья) |
| :--- | :---: | :---: | :--- |
| Размерность пространства | $d$ | $3$ | Единственное решение $1 + 2^d = d^2$ в $\mathbb{N}_{>1}$ (`Spec.lean`) |
| Число вершин кубооктаэдра (1-я сфера) | $N_{12} = |O_2(3)|$ | $12$ | $2d(d-1) = 12$ ближайших соседей ГЦК |
| Причинное ядро (центр + 12 вершин) | $N_\varphi$ | $13$ | $1 + N_{12} = 13$ узлов (масса и спинор одетого электрона) |
| Число квадратных и треугольных граней | $|\square|,\; |\triangle|$ | $6,\; 8$ | 6 квадратных граней ($\pm X, \pm Y, \pm Z$) и 8 октантов кубооктаэдра |
| Внутренние и внешние степени каналов | $d_{\mathrm{in}}(V,E,\triangle,\square)$ | $(1, 2, 3, 4)$ | Число связей узла сферы $S_k$ со сферой $S_{k-1}$; внешние: $d_{\mathrm{out}}(E,V) = (5,7)$ |
| Период фазового кольца и седло связи | $N_{\mathrm{ring}},\; Q_\square$ | $512,\; 128$ | $N_{\mathrm{ring}} = 2^{d^2} = 512$; четверть кольца $Q_\square = 512/4 = 128$; Паули $\Phi_{\mathrm{Pauli}} = 256$ |
| Мантисса амплитуды и вакуумный пол | $K_P,\; \varepsilon(3)$ | $64,\; 8192$ | $K_P = 2^{|\square|} = 64$; защитный знаменатель $\varepsilon(3) = K_P \cdot Q_\square = 8192$ |
| Порог дискретности и делитель Н-связи | $\Delta\varphi_{\mathrm{disc}},\; N_{\mathrm{HB}}$ | $41,\; 63$ | $\Delta\varphi_{\mathrm{disc}} = (512+13+8)/13 = 41$; $N_{\mathrm{HB}} = 2^{|\square|} - 1 = 2^6 - 1 = 63$ |
| Отношение сфер кубооктаэдра и гекс-среза | $\kappa,\; \kappa_{\mathrm{hex}}$ | $\frac{1}{\sqrt{2}},\; \frac{\sqrt{3}}{2}$ | Вписанный/описанный радиус кубооктаэдра $\kappa = 1/\sqrt{2}$; срез $\{111\}$: $\kappa_{\mathrm{hex}} = \sqrt{3}/2$ |
| Квант упаковки кубооктаэдра | $\delta_{\mathrm{pack}}$ | $\frac{1}{24}$ | $\delta_{\mathrm{pack}} = \kappa^2 / N_{12} = (1/2)/12 = 1/24$ |
| Боровский радиус и Ридберг водорода | $a_0,\; \mathrm{BE}_{\mathrm{H}}$ | $0.529177\text{ \AA},\; 13.6057\text{ эВ}$ | Зафиксированы в Звене 4 через $\alpha_{\mathrm{fs}}^{-1} \in \mathbb{Q}(\sqrt{2})$ |

---

## 2. ШЕСТЬ ЗАМКНУТЫХ БЛОКОВ («ВХОД $\to$ ТЕОРЕМА $\to$ ВЫХОД»)

### Блок А. Графовый оператор Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$, периоды Маделунга и ядерные магические числа до $N=184$

**Вход:** координационные сферы ГЦК $S_k$ с числом узлов $N_{\mathrm{shell}}(0)=1$, $N_{\mathrm{shell}}(k) = 10k^2 + 2$ ($k \ge 1$) и 4 геометрических канала $(V, \square, E, \triangle)$ с пространственными рангами $g_\ell \in \{1, 3, 5, 7\}$.

**Теорема 1 (Дискретная функция Грина и самосопряжённый графовый оператор Дирака без особенности при $Z=137$):** число межсферных и внутрисферных рёбер на сфере $S_k$ равно:

$$
E(k-1 \leftrightarrow k) = 12(3k^2 - 3k + 1), \qquad E(k \leftrightarrow k) = 48k^2.
$$

По теореме Гаусса на графе ГЦК дискретная гармоническая функция Грина конечна во всех узлах, включая центр ядра $k=0$ (где скачок потенциала равен в точности размерности пространства $G_{\mathrm{FCC}}(0) - G_{\mathrm{FCC}}(1) = d = 3$):

$$
G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}, \qquad G_{\mathrm{FCC}}(1) \approx 0.9158425, \qquad G_{\mathrm{FCC}}(0) = 3 + G_{\mathrm{FCC}}(1) \approx 3.9158425 < \infty.
$$

Двухкомпонентный графовый оператор Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$ для спинора $\Psi = (u_k, v_k)^\top$ на сферах $S_k$ и пучках межсферных рёбер имеет вид:

$$
D_{k,k} = \sqrt{\frac{10}{3}\,\frac{k^3 - (k-1)^3}{10k^2+2}}, \qquad D_{k,k-1} = -\sqrt{\frac{10}{3}\,\frac{k^3 - (k-1)^3}{N_{\mathrm{shell}}(k-1)}}, \qquad \mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z) = \begin{pmatrix} I - Z\alpha_{\mathrm{fs}}\,G_{\mathrm{FCC}} & D^\dagger \\ D & -I - Z\alpha_{\mathrm{fs}}\,\overline{G}_{\mathrm{FCC}} \end{pmatrix}.
$$

Ввиду конечности $G_{\mathrm{FCC}}(0)$ оператор $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$ самосопряжён и имеет строго вещественный спектр при всех $Z \in \mathbb{N}$ (континуальное ветвление $\sqrt{1-(Z\alpha_{\mathrm{fs}})^2} \notin \mathbb{R}$ при $Z>137$ — артефакт предела $dh \to 0$). Истинным физическим ограничителем таблицы Менделеева служит пробой центральной моды ядра $E_{\mathrm{core}}^{(k=0)}(Z)$: она пересекает $E=0$ при $Z = 81\text{--}82$ (рубеж последнего абсолютно стабильного ядра $^{208}_{82}\mathrm{Pb}_{126}$) и достигает нижнего континуума $-m_e c^2$ при $Z = 122 \to 123 = 3\Delta\varphi_{\mathrm{disc}}$ внутри острова стабильности.

**Теорема 2 (Ёмкости подоболочек, периоды Маделунга и ядерные магические числа):**

$$
(s, p, d, f) = 2 \times (1, 3, 5, 7) = (2, 6, 10, 14), \qquad L_p = 2\left\lfloor\frac{p+2}{2}\right\rfloor^2 \in \{2,\; 8,\; 8,\; 18,\; 18,\; 32,\; 32\},
$$

$$
M_{\mathrm{magic}}^{(\mathrm{low})}(k) = \frac{k(k+1)(k+2)}{3} \in \{2,\; 8,\; 20\} \quad (k=1,2,3), \qquad M_{\mathrm{magic}}^{(\mathrm{high})}(k) = \frac{k(k^2 + 5)}{3} \in \{28,\; 50,\; 82,\; 126,\; 184\} \quad (k=4\dots 8),
$$

$$
Z_{\max}^{\mathrm{stable}} = 2\,\Delta\varphi_{\mathrm{disc}} = 82, \qquad N_{\max}^{\mathrm{stable}} = 2\,N_{\mathrm{HB}} = 126, \qquad A_{\max}^{\mathrm{stable}} = 82 + 126 = 208 = 2\cdot |\triangle|\cdot N_\varphi.
$$

В 8-м периоде от оганесона ($Z=118$) до фейнмановского предела точечного ядра ($Z=137$) помещается ровно $19 = N_\varphi + |\square| = 2 + 14 + 3$ элементов, образующих строго упорядоченную цепь физических порогов (доказано в `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis` в `lean/MtCarrier/MendeleevPeriodicTable.lean`):

$$
Z(\mathrm{Pb}) = 82 < Z(\mathrm{U}) = 92 < Z(\mathrm{Fl}) = 114 < Z(\mathrm{Og}) = 118 < Z(\mathrm{Ubn}) = 120 < Z_{\mathrm{Dirac}}^{(0)} = 123 < Z_{\mathrm{fiss}} = 126 < Z_{\mathrm{Feyn}} = 137 < Z_{\mathrm{QED}} = 172 < N_{\mathrm{island}} = 184.
$$

---

### Блок Б. Поузловое экранирование $Z_{\mathrm{eff}}(Z)$ и первые потенциалы ионизации $\mathrm{IE}_1$ ($Z=1\dots 10$)

**Вход:** $N_{12}=12$, $N_\varphi=13$, $|\square|=6$, $|\triangle|=8$, $d_{\mathrm{in}}(\square)=4$, кластерный шов $\frac{1}{N_{12}N_\varphi} = \frac{1}{156}$, энергия Ридберга $\mathrm{BE}_{\mathrm{H}} = 13.6057\text{ эВ}$.

**Теорема (1 — Гелий, $Z=2$, сфера $k=1$):** второй электрон на 12-вершинной сфере перекрывает ровно $\frac{1}{12}$ потока звезды и один шов $\frac{1}{156}$, оставляя открытой долю $f_{\mathrm{open}} = 1 - \frac{1}{12} - \frac{1}{156} = \frac{71}{78}$:

$$
\mathrm{IE}_1(\mathrm{He}) = 2 \times \frac{71}{78}\,\mathrm{BE}_{\mathrm{H}} = \frac{71}{39}\,\mathrm{BE}_{\mathrm{H}} = 24.7693\text{ эВ} \quad (\text{NIST: } 24.5874\text{ эВ}).
$$

**Теорема (2 — Вторая сфера $k=2$, $\mathrm{IE}_1(Z) = (Z_{\mathrm{eff}}(Z)/2)^2\,\mathrm{BE}_{\mathrm{H}}$):**

- Канал вершин $V$ ($2s$): два внутренних $1s$-электрона экранируют по $1 - 1/|\triangle| = 7/8$ заряда ядра, давая $Z_{\mathrm{eff}}(\mathrm{Li}) = \frac{5}{4} + \frac{1}{156} = 1.2564$ и $Z_{\mathrm{eff}}(\mathrm{Be}) = \frac{5}{3} - \frac{1}{156} = 1.6603$.
- Одиночное заселение трёх ортогональных осей квадратного канала $\square$ ($2p^{1\dots 3}$: $\mathrm{B, C, N}$): старт на квадратной грани $Z_{\mathrm{eff}}(\mathrm{B}) = (5/4)^2 = 25/16$, шаг вдоль каждой новой оси $\Delta Z_\square = \frac{1}{d_{\mathrm{in}}(\square)} + \frac{1}{N_{12}N_\varphi} = \frac{1}{4} + \frac{1}{156} = \frac{10}{39}$:

$$
Z_{\mathrm{eff}}(Z) = \frac{25}{16} + (Z - 5)\cdot\frac{10}{39} \qquad (Z \in \{5, 6, 7\}).
$$

- Спаривание Паули на квадратных гранях $\square_6$ ($2p^{4\dots 6}$: $\mathrm{O, F, Ne}$): в кислороде ($Z=8$) четвёртый $2p$-электрон впервые садится второй спиновой компонентой на уже занятую ось, и 6 граней экранируют ровно $\sigma(\mathrm{O}) = |\square| = 6$ единиц заряда:

$$
Z_{\mathrm{eff}}(\mathrm{O}) = 8 - 6 = 2 \implies \mathrm{IE}_1(\mathrm{O}) = \left(\frac{2}{2}\right)^2 \mathrm{BE}_{\mathrm{H}} \equiv \mathrm{BE}_{\mathrm{H}} = \mathrm{IE}_1(\mathrm{H}), \qquad Z_{\mathrm{eff}}(Z) = 2 + (Z - 8)\cdot\frac{10}{39} \quad (Z \in \{8, 9, 10\}).
$$

**Выход (сверка с NIST по всем 10 элементам 1–2 периодов, 0 подгоночных параметров):**

| $Z$ | Элемент | Формула $Z_{\mathrm{eff}}$ | $Z_{\mathrm{eff}}$ | $\mathrm{IE}_1$ (модель), эВ | $\mathrm{IE}_1$ (NIST), эВ | Ошибка |
|---:|:---|:---|---:|---:|---:|---:|
| 1 | **H** | $1$ | $1.0000$ | $13.6057$ | $13.5984$ | $+0.05\%$ |
| 2 | **He** | $\sqrt{71/39}$ (на сфере $k=1$) | $1.3493$ | $24.7693$ | $24.5874$ | $+0.74\%$ |
| 3 | **Li** | $5/4 + 1/156$ | $1.2564$ | $5.3694$ | $5.3917$ | $-0.41\%$ |
| 4 | **Be** | $5/3 - 1/156$ | $1.6603$ | $9.3759$ | $9.3227$ | $+0.57\%$ |
| 5 | **B** | $25/16$ | $1.5625$ | $8.3043$ | $8.2980$ | $+0.08\%$ |
| 6 | **C** | $25/16 + 10/39$ | $1.8189$ | **$11.2534$** | **$11.2603$** | **$-0.06\%$** |
| 7 | **N** | $25/16 + 20/39$ | $2.0753$ | **$14.6498$** | **$14.5341$** | **$+0.80\%$** |
| 8 | **O** | $8 - |\square| = 2$ | $2.0000$ | **$13.6057$** | **$13.6181$** | **$-0.09\%$** |
| 9 | **F** | $2 + 10/39$ | $2.2564$ | $17.3180$ | $17.4228$ | $-0.60\%$ |
| 10 | **Ne** | $2 + 20/39$ | $2.5128$ | $21.4775$ | $21.5645$ | $-0.40\%$ |

---

### Блок В. Ковалентные радиусы 1–3 периодов, диофантов отбор полимерных хребтов ($Z_1+Z_2=13$), правило двойных связей ($\mathrm{CO}_2$ против $\mathrm{SiO}_2$) и углы гидридов

**Вход:** $d=3$, $N_{12}=12$, $N_\varphi=13$, $\kappa = 1/\sqrt{2}$, $\kappa_{\mathrm{hex}} = \sqrt{3}/2$, $\delta_{\mathrm{pack}} = 1/24$, $a_0 = 0.529177\text{ \AA}$.

**Теорема (1 — Ковалентные радиусы 1–3 периодов и кратные связи):**

$$
r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0 \approx 0.3742\text{ \AA}, \qquad R_e(\mathrm{H}_2) = \frac{a_0}{\kappa} = \sqrt{2}\,a_0 \approx 0.7484\text{ \AA}, \qquad D_0(\mathrm{H}_2) = \frac{\mathrm{BE}_{\mathrm{H}}}{3} \approx 4.535\text{ эВ},
$$

$$
r_{\mathrm{cov}}^{(1)}(Z) = \left(d - \frac{2Z}{N_\varphi}\right)\kappa\,a_0 = \frac{39 - 2Z}{13}\,\kappa\,a_0 \quad (Z \in \{4\dots 9\}), \qquad r_{\mathrm{cov}}^{(n=3)}(Z_3) = r_{\mathrm{cov}}^{(1)}(Z_3 - 8) + \frac{12}{13}\,\kappa\,a_0 \quad (Z_3 \in \{14,15,16\}),
$$

$$
r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{b-1}\,r_{\mathrm{cov}}^{(1)}(Z) = \left(\frac{\sqrt{3}}{2}\right)^{\!b-1} r_{\mathrm{cov}}^{(1)}(Z) \qquad \bigl(b \in \{1,\ \tfrac{3}{2},\ 2,\ 3\}\bigr).
$$

**Теорема (2 — Диофантова соизмеримость пептидного хребта и подавление $\pi$-связи в 3-м периоде):** длина одинарной гетероатомной связи $R(Z_1\text{--}Z_2) = r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)$ целочисленно соизмерима с шагом водорода $r_{\mathrm{cov}}(\mathrm{H}) = \kappa a_0$ без остатка по модулю $N_\varphi = 13$ тогда и только тогда, когда:

$$
\frac{r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)}{r_{\mathrm{cov}}(\mathrm{H})} = 6 - \frac{2(Z_1 + Z_2)}{13} \in \mathbb{Z} \quad\Longleftrightarrow\quad Z_1 + Z_2 = N_\varphi = 13,
$$

что выделяет в канале $\square_6$ ровно две пары с шагом $4\kappa a_0 = 2 R_e(\mathrm{H}_2)$: пептидный остов $\mathrm{C-N}$ ($6+7=13$) для водных миров и боро-кислородный остов $\mathrm{B-O}$ ($5+8=13$) для безводных высокотемпературных миров. При переходе от углерода ($Z=6$) к кремнию ($Z=14$) относительная энергия бокового $\pi$-перекрывания падает более чем вдвое:

$$
\frac{E_\pi(\mathrm{Si})/E_\sigma(\mathrm{Si})}{E_\pi(\mathrm{C})/E_\sigma(\mathrm{C})} = \left(\frac{r_{\mathrm{cov}}^{(1)}(\mathrm{C})}{r_{\mathrm{cov}}^{(1)}(\mathrm{Si})}\right)^{\!2} = \left(\frac{27}{39}\right)^{\!2} = \left(\frac{9}{13}\right)^{\!2} = \frac{81}{169} \approx 0.479 < \frac{1}{2},
$$

поэтому $\mathrm{CO}_2$ — мономерный газ с двойными связями в срезе $\{111\}$, а $\mathrm{SiO}_2$ полимеризуется в 3D-тетраэдрическую сетку кварца $K_4$.

**Теорема (3 — Валентные углы гидридов по числу неподелённых пар $m_{\mathrm{LP}} \in \{0, 1, 2\}$):**

$$
\cos\theta(m_{\mathrm{LP}}) = -\frac{1}{d} + m_{\mathrm{LP}}\,\delta_{\mathrm{pack}} = -\frac{8 - m_{\mathrm{LP}}}{24}.
$$

**Выход (сверка с рентгеноструктурными и спектроскопическими данными NIST / CRC):**

| Величина | Формула без параметров | Расчёт модели | Эксперимент (NIST / справочник) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $r_{\mathrm{cov}}(\mathrm{Be..F})$, $Z=4..9$ | $\frac{39-2Z}{13}\kappa a_0$ | $0.892,\ 0.835,\ 0.777,\ 0.720,\ 0.662,\ 0.604\text{ \AA}$ | $0.90,\ 0.84,\ 0.77,\ 0.715,\ 0.66,\ 0.60\text{ \AA}$ | $< 0.93\%$ |
| $r_{\mathrm{cov}}(\mathrm{Si, P, S})$, $Z=14..16$ | $\frac{39,\ 37,\ 35}{13}\kappa a_0$ | $1.123,\ 1.065,\ 1.007\text{ \AA}$ | $1.110,\ 1.070,\ 1.025\text{ \AA}$ | $0.47\text{--}1.7\%$ |
| Кратные связи $\mathrm{C=C},\ \mathrm{C=O},\ \mathrm{N\equiv N}$ | $r_{\mathrm{cov}}^{(b)} = \kappa_{\mathrm{hex}}^{b-1}r_{\mathrm{cov}}^{(1)}$ | $1.346,\ 1.246,\ 1.079\text{ \AA}$ | $1.339,\ 1.235,\ 1.098\text{ \AA}$ | $0.53\text{--}1.67\%$ |
| Три связи пептидного звена $\mathrm{C_\alpha-C'},\ \mathrm{C'-N},\ \mathrm{N-C_\alpha}$ | Поулинг–Кори в срезе $\{111\}$ ($b_{\mathrm{N}}=3/2$) | $1.450,\ 1.344,\ 1.449\text{ \AA}$ | $1.45\text{--}1.51,\ 1.330,\ 1.455\text{ \AA}$ | $0.44\text{--}1.08\%$ |
| Углы $\mathrm{CH}_4,\ \mathrm{NH}_3,\ \mathrm{H}_2\mathrm{O}$ ($m_{\mathrm{LP}}=0,1,2$) | $\arccos(-(8-m_{\mathrm{LP}})/24)$ | $109.47^\circ,\ 106.96^\circ,\ \mathbf{104.48^\circ}$ | $109.47^\circ,\ 107.28^\circ,\ \mathbf{104.45^\circ}$ | $0.00^\circ,\ -0.32^\circ,\ \mathbf{+0.03^\circ}$ |

---

### Блок Г. Квант водородной связи $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63$, фазовая диаграмма воды и три температурных окна биосфер

**Вход:** резонанс $\mathrm{IE}_1(\mathrm{O}) = \mathrm{IE}_1(\mathrm{H}) = \mathrm{BE}_{\mathrm{H}}$, вторая сфера $N_{\mathrm{shell}}(2) = 42$, делитель $N_{\mathrm{HB}} = d\,\kappa^2 N_{\mathrm{shell}}(2) = 63 = 2^6 - 1$, мягкая грань $d_{\mathrm{out}}(V) = 7$.

**Теорема:**

$$
E_{\mathrm{HB}} = \frac{\mathrm{BE}_{\mathrm{H}}}{63} \approx 0.21596\text{ эВ} \approx 20.84\text{ кДж/моль}, \qquad \Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O}) = 2 N_A E_{\mathrm{HB}} \approx 41.67\text{ кДж/моль}, \qquad \Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O}) = \frac{2}{7} N_A E_{\mathrm{HB}} \approx 5.954\text{ кДж/моль},
$$

$$
T_{\mathrm{melt}} = \frac{T_{\mathrm{HB}}}{9} = 278.5\text{ К}\ (273.15\text{ К}), \qquad T_{\mathrm{boil}} = \frac{4}{27}\,T_{\mathrm{HB}} = 371.3\text{ К}\ (373.15\text{ К}), \qquad T_{\mathrm{crit}} = \frac{8}{31}\,T_{\mathrm{HB}} = 646.7\text{ К}\ (647.1\text{ К}).
$$

Условие существования самовоспроизводящегося полимерного автомата ($E_{\mathrm{hard}}/E_{\mathrm{soft}} \ge N_{12} = 12$ и $\frac{1}{9} \le \frac{k_{\mathrm{B}}T}{E_{\mathrm{soft}}} \le \frac{4}{27}$) на трёх квантах мягкого замка $E_{\mathrm{soft}}^{(m)} \in \{\frac{2}{7}, 1, 2\}E_{\mathrm{HB}}$ выделяет ровно три температурных окна биосфер: криогенное $[79.6, 106.1]\text{ К}$ (Титан), водное $[278.5, 371.3]\text{ К}$ (Земля, хребет $\mathrm{C-N}$) и высокотемпературное безводное $[556.9, 742.6]\text{ К}$ (Венера, $\pi$-сопряжённый хребет $\mathrm{B-O} / \mathrm{B=N}$ с $E_{\mathrm{hard}} \ge 24 E_{\mathrm{HB}} \approx 500\text{ кДж/моль}$).

---

### Блок Д. Полная операторная алгебра химической связи, разностного вронскиана и многочастичного окружения (`lean/MtCarrier/ChemicalBonding.lean` и `MendeleevPeriodicTable.lean`)

**Вход:** кольцо $\mathbb{Z}_{512}$ с проекциями $\mathcal{C}_3(\varphi)$, $\mathcal{S}_3(\varphi)$, связь кратности $b \in \{1,2,3\}$ между узлами с валентными амплитудами $\mu_x, \mu_y \in [1, 64]$ и произвольный поток многочастичного окружения (заместителей/лигандов/растворителя) $\mathrm{env} = [(\mu_1, d\varphi_1), \dots, (\mu_m, d\varphi_m)]$.

**Теорема 1 (Четыре оператора связи и точное сохранение разностного вронскиана — `chemical_bond_holonomy_conservation_and_saddle_128`):** определим операторы связывающей энергии, деформационного дефицита Бома, реакционного тока переноса и энтальпии:

$$
\mathcal{E}_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) := b\,(\mu_x\mu_y)\,\mathcal{C}_3(d\varphi), \qquad \delta K_{\mathrm{bond}}(b,\mu_x,\mu_y,d\varphi) := b\,(\mu_x\mu_y)\,|\mathrm{wrap}_{512}(d\varphi)|,
$$

$$
\mathcal{J}_{\mathrm{rxn}}(b,\mu_x,\mu_y,d\varphi) := b\,(\mu_x\mu_y)\,\mathcal{S}_3(d\varphi), \qquad \Delta H_{\mathrm{rxn}}(H_{\mathrm{R}}, H_{\mathrm{P}}) := H_{\mathrm{R}} - H_{\mathrm{P}}.
$$

Тогда вдоль всей координаты реакции на кольце $\mathbb{Z}_{512}$ тождественно сохраняются бюджет связи, норма $L^1$ и **разностный вронскиан** между соседними шагами фазы $\varphi$ и $\varphi+1$:

$$
\mathcal{E}_{\mathrm{bond}} + \delta K_{\mathrm{bond}} \equiv 128\,b\,\mu_x\mu_y, \qquad |\mathcal{E}_{\mathrm{bond}}(1,1,1,d\varphi)| + |\mathcal{J}_{\mathrm{rxn}}(1,1,1,d\varphi)| \equiv Q_\square = 128,
$$

$$
\mathcal{E}_{\mathrm{bond}}(1,1,1,\varphi)\,\mathcal{J}_{\mathrm{rxn}}(1,1,1,\varphi+1) - \mathcal{J}_{\mathrm{rxn}}(1,1,1,\varphi)\,\mathcal{E}_{\mathrm{bond}}(1,1,1,\varphi+1) \equiv Q_\square = 128 \qquad (\forall \varphi \in \mathbb{Z}_{512}).
$$

В основном состоянии ($d\varphi=0$): $\mathcal{E}_{\mathrm{bond}} = +128$, $\mathcal{J}_{\mathrm{rxn}} = 0$. В **седловой точке переходного состояния** ($d\varphi = Q_\square = 128$): связывающая проекция обращается строго в нуль ($\mathcal{E}_{\mathrm{bond}} = 0$), а реакционный ток переноса электронной плотности максимален ($\mathcal{J}_{\mathrm{rxn}} = +128$). На полуобороте Паули ($d\varphi = \Phi_{\mathrm{Pauli}} = 256$): антисвязывающий полюс ($\mathcal{E}_{\mathrm{bond}} = -128$, $\mathcal{J}_{\mathrm{rxn}} = 0$). Сумма одношаговых разностей $\mathcal{E}_{\mathrm{bond}}(\varphi+1) - \mathcal{E}_{\mathrm{bond}}(\varphi)$ по любому замкнутому каталитическому циклу тождественно равна нулю (`hess_law_and_catalytic_cycle_zero_enthalpy`).

**Теорема 2 (Билинейные операторы произвольного молекулярного окружения и сокращение масштаба $K^2$ в уравнении ворот — `universal_operator_linearity_and_multilinearity` и `scale_invariance_of_holonomy_and_gate_operators`):** для центрального атома амплитуды $\mu_x$ в произвольном многочастичном окружении $\mathrm{env} = [(\mu_e, d\varphi_e)]_{e=1}^m$ продольная и поперечная голономии окружения, драйв ворот и знаменатель импеданса на этаже масштаба $K$ задаются точными билинейными операторами:

$$
\Sigma\mu(\mathrm{env}) = \sum_{e \in \mathrm{env}} \mu_e, \qquad \zeta_{\mathrm{real}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,\mathcal{C}_3(d\varphi_e), \qquad \zeta_{\mathrm{imag}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,\mathcal{S}_3(d\varphi_e),
$$

$$
\delta\zeta_{\mathrm{real}}(\mu_x, \Sigma\mu, \zeta_{\mathrm{real}}) = Q_\square\,\mu_x\,\Sigma\mu - \zeta_{\mathrm{real}}, \qquad z_{\mathrm{drive}}(s, \mu_x, \Sigma\mu, \zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}) = \zeta_{\mathrm{imag}} + s\cdot \delta\zeta_{\mathrm{real}},
$$

$$
D_{\mathrm{raw}}^{(K)}(\mu_x, \zeta_{\mathrm{real}}) = \zeta_{\mathrm{real}} + Q_\square\,\mu_x^2 + K^2\,\varepsilon(3), \qquad D^{(K)}(\mu_x, \zeta_{\mathrm{real}}) = \max\bigl(D_{\mathrm{raw}}^{(K)}(\mu_x, \zeta_{\mathrm{real}}),\ K^2\,\varepsilon(3)\bigr),
$$

где $\varepsilon(3) = 8192$, а фазовый отклик ворот за один шаг равен $\Phi_{\mathrm{raw}} = \bigl\lfloor K_P\,z_{\mathrm{drive}} / D^{(K)} \bigr\rfloor$ с пороговым затвором Гейзенберга при $|\Phi_{\mathrm{raw}}| \ge \Delta\varphi_{\mathrm{disc}} = 41$. При комбинировании двух окружений $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$ операторы $\zeta_{\mathrm{real}}$ и $\zeta_{\mathrm{imag}}$ строго линейны по потоку окружения, а при масштабировании этажа $(\mu_x, \Sigma\mu) \mapsto (K\mu_x, K\Sigma\mu)$ множитель $K^2$ тождественно сокращается между числителем и знаменателем ворот:

$$
z_{\mathrm{drive}}^{(K)} \cdot D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} \cdot D^{(K)}.
$$

**Теорема 3 (Селективность Хюккеля и Вудворда–Хоффмана $[4+2]$ против $[2+2]$ — `woodward_hoffmann_and_valence_123_stability_from_d3`):**

- Трёхквантовый тепловой сдвиг $3\Delta\varphi_{\mathrm{disc}} = 123 < 128$ остаётся в связывающей яме ($\mathcal{C}_3(123) = +5 > 0$), а четырёхквантовый сдвиг $4\Delta\varphi_{\mathrm{disc}} = 164 > 128$ перебрасывает фазу через седло в режим разрыва ($\mathcal{C}_3(164) = -36 < 0$).
- На сопряжённом кольце $\Phi_{\mathrm{ring}}(N_\pi) \equiv 128\,N_\pi + 256 \pmod{512}$ даёт связывающий максимум $+128$ при $N_\pi = 4n+2$ (шестивершинное кольцо гексагонального среза $\{111\}$ кубооктаэдра `hex111RingSize 3 = 6`, термически разрешённый переход Дильса–Альдера $[4+2]$) и антисвязывающий полюс $-128$ при $N_\pi = 4n$ (четырёхцентровый переход $[2+2]$ на квадратной грани $\square$, требующий фотохимического поглощения $6$ пороговых квантов).

---

### Блок Е. Инкапсулированный 3D-автомат $\mathrm{runCarrierAutomatonOp}$ и открытие каталитических ворот (`lean/MtCarrier/NuclearShells.lean`)

**Вход:** 3D-состояние поля на решётке $\mathbb{Z}^3$: $\Psi_{\mathrm{in}} = (\mu, p_0, p_1, q_0, q_1) \in \mathrm{FieldState}$, кодирующее как реагирующую молекулу в начале координат $(0,0,0)$ с амплитудой $\mu_{\mathrm{center}} = N_\varphi = 13$, так и всё окружающее 3D-пространство (растворитель или координационную полость катализатора $O_2(3)$) с фазой $\varphi_{\mathrm{env}}$.

**Теорема (`catalytic_reaction_gate_opening_on_cuboctahedron` и `encapsulated_automaton_input_output_theorem`):** подадим начальное 3D-поле $\Psi_{\mathrm{in}} = \mathrm{reactantIn3DEnvFieldOp}(\mu_{\mathrm{center}}, \mu_{\mathrm{env}}, \varphi_{\mathrm{env}})$ на вход инкапсулированного 3D-автомата $\Psi_{\mathrm{out}} = \mathrm{runCarrierAutomatonOp}(3, t, \Psi_{\mathrm{in}})$:

1. **В инертной тепловой оболочке растворителя ($\varphi_{\mathrm{env}} = \Delta\varphi_{\mathrm{disc}} = 41$, первый квадрант, $\mathcal{C}_3(41) = +87$):** продольная голономия 12 лучей кубооктаэдра положительна и складывается с собственным барьером узла:

$$
D_{\mathrm{uncat}}(13) = 8192 + 128\cdot 13^2 + 12\cdot 13^2\cdot 87 = 206\,260 \implies |\Phi_{\mathrm{raw}}| = \left\lfloor \frac{64\cdot 12\cdot 169\cdot 41}{206\,260} \right\rfloor = 25 < \Delta\varphi_{\mathrm{disc}} = 41.
$$

Затвор ворот остаётся закрытым ($\Phi_{\mathrm{gate}} = 0$), и на выходе 3D-автомата состояние реагента в $(0,0,0)$ не меняется: $\mathrm{automatonPhaseShiftOutOp} = 0$ ($\mathrm{Output} = \mathrm{Input}$).

2. **В координационной полости кубооктаэдра $O_2(3)$ катализатора ($\mathrm{Pt, Pd, Ni, Cu, Au}$ или активный центр фермента, создающий фазу второго квадранта $\varphi_{\mathrm{env}} = A_{\mathrm{coh}} = Q_\square + N_{12} - 1 = 139$, где $\mathcal{C}_3(139) = -11$, $\mathcal{S}_3(139) = +117$):** двенадцать отрицательных косинусных вкладов ($12 \times (-11) = -132 < -128$) компенсируют собственный барьер центральной ячейки, снижая импеданс в $27.4$ раза при $\mu=13$ (и в $587$ раз при $\mu=K_P=64$, где $D_{\mathrm{thermal}}(64)/\varepsilon(3) = 4\,808\,704 / 8192 = 587$):

$$
D_{\mathrm{cat}}(13) = 8192 + 128\cdot 13^2 + 12\cdot 13^2\cdot(-11) = 7516 \implies |\Phi_{\mathrm{gate}}| = 160 > Q_\square = 128.
$$

На выходе инкапсулированного 3D-автомата за $t=1$ такт фаза в $(0,0,0)$ перебрасывается через седло переходного состояния $Q_\square = 128$ в область перестройки связей ($\mathcal{C}_3(\Phi_{\mathrm{gate}}) = 128 - 160 = -32 < 0$)!

---

## 3. Где проверить каждую строчку в коде (Python и Lean 4)

1. **Машинно-проверяемые теоремы в Lean 4 (`0 sorryAx`, `0 Classical.choice`, `0 native_decide`):**
   - `lean/MtCarrier/ChemicalBonding.lean` — операторы `bondEnergyOp`, `bondStrainOp`, `reactionCurrentOp`, `reactionEnthalpyOp` и теоремы `chemical_bond_holonomy_conservation_and_saddle_128`, `hess_law_and_catalytic_cycle_zero_enthalpy`, `woodward_hoffmann_and_valence_123_stability_from_d3`, `catalytic_reaction_gate_opening_on_cuboctahedron`;
   - `lean/MtCarrier/MendeleevPeriodicTable.lean` — многочастичные операторы окружения `envZrListOp`, `envZiListOp`, билинейность `universal_operator_linearity_and_multilinearity`, инвариантность масштаба этажа `scale_invariance_of_holonomy_and_gate_operators` и полная периодическая таблица до 8-го периода `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`;
   - `lean/MtCarrier/NuclearShells.lean` — инкапсулированный 3D-автомат `runCarrierAutomatonOp`, `reactantIn3DEnvFieldOp`, теорема `encapsulated_automaton_input_output_theorem` и рецепты синтеза элементов $Z=119, 120$ и острова стабильности $N=184$;
   - `lean/Constructive/AxiomGuard.lean` — компиляторный страж, проверяющий отсутствие аксиом выбора, `sorry` и `native_decide`.
2. **Симуляция и лабораторные зонды в Python (`python-physics`):**

```bash
git clone --recurse-submodules https://github.com/KarataevDmitry/discrete-quantum-mechanics.git
cd discrete-quantum-mechanics/python-physics
python3 verify_principles.py --suite floor1 alpha qm_experiments
python3 tools/floor1_shell_probe.py
python3 tools/floor1_two_body_probe.py
python3 tools/floor1_n_body_probe.py
```
