# Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `153/190` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [67P/Чурюмова — Герасименко (`Q844672`)](https://www.wikidata.org/wiki/Q844672) · [БРЭ](https://old.bigenc.ru/text/kometa-churiumova-gerasimenko-f6c7a4)

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md)
- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)

В основном состоянии $1S_{1/2}$ атома водорода контактное спин-спиновое расщепление Ферми между магнитным моментом электрона $\mu_e = \mu_B\bigl(1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}\bigr)$ и магнитным моментом барионной клики протона $\frac{\mu_p}{\mu_N} = \frac{67}{24}$ ($g_p = \frac{67}{12}$, [17c](17c-baryon-clique-k3-and-ckm.md "")) при плотности волновой функции в нуле $|\psi_{1s}(0)|^2 = \frac{1}{\pi a_0^3 (1 + m_e/m_p)^3}$ и отношении масс $\frac{m_e}{m_p} = \frac{24}{325}\,\alpha_{\mathrm{fs}}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ ([лестница масс](proton-and-electron-mass-ladder.md "")) однозначно определяет отношение сверхтонкого кванта $E_{\mathrm{HI}}$ к энергии Ридберга $\mathrm{BE}_{\mathrm{H}}$ ([энергия Ридберга](hydrogen-rydberg-and-lyman-alpha.md "")):


$$
\frac{E_{\mathrm{HI}}}{\mathrm{BE}_{\mathrm{H}}}
= \frac{8}{3}\,g_p\,\frac{m_e}{m_p}\,\alpha_{\mathrm{fs}}^2\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3}
= \frac{1072}{975}\,\alpha_{\mathrm{fs}}^3\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3}
\approx 4{,}3491 \times 10^{-7},
$$


чему при якорении к ридберговской спектроскопии водорода без внешних ядерных или радиочастотных подгонок отвечают частота $f_{\mathrm{HI}}^{\mathrm{DQM}} \approx 1430{,}00\text{ МГц}$ и длина волны $\lambda_{\mathrm{HI}}^{\mathrm{DQM}} \approx 20{,}965\text{ см}$ (согласие $+0{,}675\%$ с эталоном $1420{,}4058\text{ МГц}$ / $21{,}106\text{ см}$, целиком определяемое древесной точностью $m_p/m_e$).

## Доказательство (`Benchmark`): [Сверка выведенного сверхтонкого отношения E_HI / BE_H со спектроскопическим эталоном HI 21 см (CODATA / NIST)](../proofs/hydrogen-21cm-hyperfine-splitting-from-mass-ladder-benchmark.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch05.md)

*Погрешность / мера согласия:* Relative model-to-experiment deviation +6.75e-3 (+0.675%), dominated by tree-level m_p/m_e = 1822.15 vs 1836.15 (-0.763%) and mu_p/mu_N = 67/24 (-0.042%)

Численный баланс строго по цепочке уже выведенных констант ДКМ без подстановки внешних значений $m_e$, $m_p$, $g_p$ или $f_{\mathrm{HI}}$:


-  $\alpha_{\mathrm{fs}}^{-1} = 4\pi^3 + \pi^2 + \pi \approx 137{,}0363038$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md ""));
-  $m_p / m_e = \frac{325}{24\,\alpha_{\mathrm{fs}}\sqrt{1 + 16\alpha_{\mathrm{fs}}/\pi}} \approx 1822{,}1487$ ($-0{,}763\%$ относительно CODATA $1836{,}1527$);
-  $\mu_p / \mu_N = 67/24 \approx 2{,}791667$ ($-0{,}042\%$ относительно CODATA $2{,}792847$);
-  $\bigl(E_{\mathrm{HI}} / \mathrm{BE}_{\mathrm{H}}\bigr)_{\mathrm{DQM}} = 4{,}34907 \times 10^{-7}$ против экспериментального $\frac{f_{\mathrm{HI}}}{c R_{\mathrm{H}}} = 4{,}31990 \times 10^{-7}$ (относительное расхождение $+0{,}675\%$, в точности отвечающее линейному переносу GUM $\frac{\delta E_{\mathrm{HI}}}{E_{\mathrm{HI}}} \approx \frac{\delta g_p}{g_p} - \frac{\delta(m_p/m_e)}{m_p/m_e} \approx -0{,}042\% + 0{,}763\% = +0{,}72\%$);
-  при пересчёте через ридберговскую частоту водорода $c R_{\mathrm{H}}$: $f_{\mathrm{HI}}^{\mathrm{DQM}} = 1429{,}997\text{ МГц}$ (эксперимент $1420{,}406\text{ МГц}$) и $\lambda_{\mathrm{HI}}^{\mathrm{DQM}} = 20{,}965\text{ см}$ (эксперимент $21{,}106\text{ см}$).

## Доказательство (`Text`): [Вывод безразмерного сверхтонкого отношения E_HI / BE_H = (1072/975) alpha_fs^3 sqrt(1 + 16 alpha_fs / pi)](../proofs/hydrogen-21cm-hyperfine-splitting-from-mass-ladder-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  В $s$-состоянии водорода с приведённой массой $\mu_{\mathrm{red}} = m_e / (1 + m_e/m_p)$ контактный матричный элемент спин-спинового взаимодействия Ферми между триплетом ($F = 1$) и синглетом ($F = 0$) равен:


$$
E_{\mathrm{HI}} = \frac{8\pi}{3}\,\frac{\mu_0}{4\pi}\,g_e \mu_B\,g_p \mu_N\,|\psi_{1s}(0)|^2
= \frac{4}{3}\,g_p\,\frac{m_e}{m_p}\,\alpha_{\mathrm{fs}}^4 m_e c^2\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3},
$$


где $g_e/2 = 1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}$ — однопетлевой аномальный момент Швингера, а $\mathrm{BE}_{\mathrm{H}} = \frac{1}{2}\alpha_{\mathrm{fs}}^2 m_e c^2 / (1 + m_e/m_p)$ (либо в отношении к $c R_{\mathrm{H}}$ остаётся куб приведённой массы в волновой функции).


2.  Из [электрослабой ступени](../claims/electroweak-scale-and-higgs-mass-ladder.md "") $m_H = \frac{v}{2}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ и [лестницы масс протона и электрона](../claims/proton-and-electron-mass-ladder.md "") $m_p = \frac{25}{48}\alpha_{\mathrm{fs}} v$, $m_e = \frac{\alpha_{\mathrm{fs}}^2 m_H}{13}$ следует:


$$
\frac{m_e}{m_p} = \frac{\frac{1}{26}\alpha_{\mathrm{fs}}^2 v \sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}}{\frac{25}{48}\alpha_{\mathrm{fs}} v} = \frac{24}{325}\,\alpha_{\mathrm{fs}}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}.
$$


3.  Подстановка $g_p = 2\,\frac{\mu_p}{\mu_N} = 2 \cdot \frac{67}{24} = \frac{67}{12}$ ([17c](../claims/17c-baryon-clique-k3-and-ckm.md "")) в $\frac{8}{3} g_p \frac{m_e}{m_p} \alpha_{\mathrm{fs}}^2$ даёт рациональный коэффициент $\frac{8}{3} \cdot \frac{67}{12} \cdot \frac{24}{325} = \frac{16 \cdot 67}{975} = \frac{1072}{975}$.

## Следствия

- [Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы](hydrogen-hyperfine-21cm-radio-markers.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ДКМ]: Дискретная квантовая механика
