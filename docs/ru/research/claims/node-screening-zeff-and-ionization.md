# Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `122/166` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Атомные номера благородных газов из инвариантов O_2(3) и 9-битного регистра](noble-gas-atomic-numbers.md)

Для первых двух периодов ($Z \in \{1,\dots,10\}$) с энергией Ридберга $\mathrm{BE}_{\mathrm{H}}$ и кластерным швом $\frac{1}{N_{12}N_\varphi} = \frac{1}{156}$:


1.  на первой сфере ($Z = 2$, $\mathrm{He}$) второй электрон перекрывает долю $\frac{1}{12} + \frac{1}{156}$, откуда


$$
\mathrm{IE}_1(\mathrm{He}) = 2\left(1 - \frac{1}{12} - \frac{1}{156}\right)\mathrm{BE}_{\mathrm{H}} = \frac{71}{39}\,\mathrm{BE}_{\mathrm{H}};
$$


2.  на второй сфере ($k = 2$, $\mathrm{IE}_1(Z) = (Z_{\mathrm{eff}}(Z)/2)^2\,\mathrm{BE}_{\mathrm{H}}$) эффективный заряд задаётся поузловым экранированием по каналам $V$ ($2s$) и $\square$ ($2p$):


$$
Z_{\mathrm{eff}}(\mathrm{Li}) = \frac{5}{4} + \frac{1}{156}, \qquad Z_{\mathrm{eff}}(\mathrm{Be}) = \frac{5}{3} - \frac{1}{156},
$$


$$
Z_{\mathrm{eff}}(Z) = \frac{25}{16} + (Z - 5)\cdot\frac{10}{39} \quad (Z \in \{5, 6, 7\}), \qquad Z_{\mathrm{eff}}(Z) = 2 + (Z - 8)\cdot\frac{10}{39} \quad (Z \in \{8, 9, 10\}),
$$


где на кислороде ($Z = 8$) $6$ квадратных граней экранируют $\sigma(\mathrm{O}) = |\square| = 6$, давая резонанс $\mathrm{IE}_1(\mathrm{O}) = \mathrm{BE}_{\mathrm{H}} = \mathrm{IE}_1(\mathrm{H})$.

## План эксперимента (`ExperimentPlan`): [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch02.md)

*Критерий фальсификации:* Относительное расхождение свыше 2% по IE_1(1..10) или r_cov(1..3), либо отклонение углов гидридов более 1° при нулевых подгоночных параметрах.

*Дизайн (DoE):* `reference_table_benchmark`

*Параметры:* параметры `Z in [1..10] for IE_1; Z in [1,4..9,14..16] for r_cov; m_LP in {0,1,2} for hydrides; H2O phase points`

Протокол предусматривает прямую сверку замкнутых рациональных и $\mathbb{Q}(\sqrt{2},\sqrt{3})$-формул со справочными данными NIST / CRC без подгоночных параметров:


1.  **Потенциалы ионизации $\mathrm{IE}_1(Z)$ ($Z = 1\dots 10$):** сравнение $\mathrm{IE}_1(\mathrm{He}) = \frac{71}{39}\mathrm{BE}_{\mathrm{H}}$ и $(Z_{\mathrm{eff}}(Z)/2)^2 \mathrm{BE}_{\mathrm{H}}$ со справочником NIST Atomic Spectra Database.
2.  **Ковалентные радиусы и кратные связи:** сравнение $r_{\mathrm{cov}}^{(b)}(Z)$ ($Z \in \{1, 4\dots 9, 14\dots 16\}$, $b \in \{1, 3/2, 2, 3\}$) и углов гидридов $\mathrm{CH}_4, \mathrm{NH}_3, \mathrm{H}_2\mathrm{O}$ с рентгеноструктурными и спектроскопическими данными.
3.  **Фазовые точки воды:** сравнение $T_{\mathrm{melt}}, T_{\mathrm{boil}}, T_{\mathrm{crit}}$ и $\Delta H_{\mathrm{vap}}, \Delta H_{\mathrm{fus}}$ со стандартными термодинамическими данными.

## Доказательство (`Empirical`): [Эмпирическая сверка потенциалов ионизации IE_1 (Z = 1..10) с NIST](../proofs/nist-ionization-benchmark-empirical.md)

*План эксперимента:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)

*Погрешность / мера согласия:* max |rel_err| = 0.80% (N), median <= 0.41%

| $Z$ | Элемент | $Z_{\mathrm{eff}}$ (формула) | $\mathrm{IE}_1$ (модель), эВ | $\mathrm{IE}_1$ (NIST), эВ | Ошибка |  |  |
| ---: | :--- | :--- | ---: | ---: | ---: | --- | --- |
| 1 | **H** | $1$ | $13.6057$ | $13.5984$ | $+0.05\%$ |  |  |
| 2 | **He** | $\sqrt{71/39}$ ($k=1$) | $24.7693$ | $24.5874$ | $+0.74\%$ |  |  |
| 3 | **Li** | $5/4 + 1/156$ | $5.3694$ | $5.3917$ | $-0.41\%$ |  |  |
| 4 | **Be** | $5/3 - 1/156$ | $9.3759$ | $9.3227$ | $+0.57\%$ |  |  |
| 5 | **B** | $25/16$ | $8.3043$ | $8.2980$ | $+0.08\%$ |  |  |
| 6 | **C** | $25/16 + 10/39$ | $11.2534$ | $11.2603$ | $-0.06\%$ |  |  |
| 7 | **N** | $25/16 + 20/39$ | $14.6498$ | $14.5341$ | $+0.80\%$ |  |  |
| 8 | **O** | $8 - | \square | = 2$ | $13.6057$ | $13.6181$ | $-0.09\%$ |
| 9 | **F** | $2 + 10/39$ | $17.3180$ | $17.4228$ | $-0.60\%$ |  |  |
| 10 | **Ne** | $2 + 20/39$ | $21.4775$ | $21.5645$ | $-0.40\%$ |  |  |

## Доказательство (`Text`): [Вывод поузлового экранирования Z_eff и потенциалов ионизации 1–2 периодов](../proofs/node-screening-zeff-and-ionization-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch02.md)

1.  Для гелия ($Z = 2$, $k = 1$) второй электрон на $12$-вершинной сфере $O_2(3)$ перекрывает $\frac{1}{12}$ потока звезды и один кластерный шов $\frac{1}{N_{12}N_\varphi} = \frac{1}{156}$, оставляя открытой долю $1 - \frac{1}{12} - \frac{1}{156} = \frac{71}{78}$, откуда $\mathrm{IE}_1(\mathrm{He}) = 2 \cdot \frac{71}{78}\,\mathrm{BE}_{\mathrm{H}} = \frac{71}{39}\,\mathrm{BE}_{\mathrm{H}}$.
2.  На второй сфере ($k = 2$) два внутренних $1s$-электрона экранируют по $1 - \frac{1}{|\triangle|} = \frac{7}{8}$ заряда ядра, задавая $Z_{\mathrm{eff}}(\mathrm{Li}) = \frac{5}{4} + \frac{1}{156}$ и $Z_{\mathrm{eff}}(\mathrm{Be}) = \frac{5}{3} - \frac{1}{156}$ в канале вершин $V$ ($2s$).
3.  При последовательном заселении трёх ортогональных осей квадратной грани $\square$ ($2p^{1\dots 3}$: $\mathrm{B, C, N}$) старт равен $Z_{\mathrm{eff}}(\mathrm{B}) = (5/4)^2 = 25/16$, а шаг вдоль новой оси складывается из внутренней степени канала $\square$ ($1/d_{\mathrm{in}}(\square) = 1/4$) и кластерного шва $1/156$: $\Delta Z_\square = \frac{1}{4} + \frac{1}{156} = \frac{10}{39}$.
4.  При $Z = 8$ ($\mathrm{O}$) четвёртый $2p$-электрон впервые образует спиновую пару на уже занятой оси, и $6$ квадратных граней экранируют $\sigma(\mathrm{O}) = |\square| = 6$, откуда $Z_{\mathrm{eff}}(\mathrm{O}) = 8 - 6 = 2$ и $\mathrm{IE}_1(\mathrm{O}) = (2/2)^2\mathrm{BE}_{\mathrm{H}} = \mathrm{BE}_{\mathrm{H}}$; далее для $\mathrm{F, Ne}$ сохраняется шаг $\Delta Z_\square = \frac{10}{39}$.

## Следствия

- [Метод функционала плотности (DFT Кон–Шэма)](../theories/kohn-sham-dft.md)

*[DAG]: Ориентированный ациклический граф
*[DFT]: Метод функционала плотности (Density Functional Theory)
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
