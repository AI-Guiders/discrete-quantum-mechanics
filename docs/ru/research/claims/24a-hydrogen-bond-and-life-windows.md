# Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `66/183` · **Язык:** `ru-RU`

## Предпосылки

- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)

1.  Делитель водородной связи задаётся разностью потолка амплитуды $K_P = 64$ ([11a](11a-a7-density-ceiling.md "")) и вакуумного пола $\mu_{\mathrm{vac}} = 1$ ([04b](04b-vacuum-quantum-mu-vac.md "")):
   
       $$
       N_{\mathrm{HB}} = K_P - \mu_{\mathrm{vac}} = 63 = (2^3 - 1)\cdot d^2 = 7 \cdot 9.
       $$
2.  Для трёх допустимых режимов среды $m_{\mathrm{env}} \in \{-1, 0, +1\}$ безразмерный приведённый шаг мягкого фотона $\widehat{\Lambda}_{\mathrm{soft}}^{(m)}$ кратен $N_{\mathrm{HB}} = 63$ с коэффициентами $\{d_{\mathrm{out}}(V), (c_0/c)^2, \mu_{\mathrm{vac}}\} = \{7, 2, 1\}$:
   
       $$
       \widehat{\Lambda}_{\mathrm{soft}}^{(-1, 0, +1)} = (441, 126, 63) = 63 \cdot (7, 2, 1),
       $$
   
       а оптическое окно земного фотосинтеза ($m_{\mathrm{env}} = 0$, от $|\triangle| = 8$ до $N_\varphi = 13$ квантов) лежит в диапазоне $\bigl[\frac{126}{13},\, \frac{63}{4}\bigr]$ (пики $\approx 441{,}61\text{ нм}$ и $717{,}62\text{ нм}$ при ридберговском масштабе $2\pi a_0 \alpha_{\mathrm{fs}}^{-1} \approx 45{,}563\text{ нм}$).


## Открытый шаг (причина статуса `draft`)

Требуется вывести энергию водородной связи $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63$ напрямую из двухцентрового димерного потенциала $\mathrm{O\text{--}H\cdots O}$ на решётке $O_2(3)$ (без постулирования делителя $K_P - \mu_{\mathrm{vac}} = 63$) и получить полосы поглощения хлорофилла из спектра $\pi$-сопряжённого тетрапиррольного кольца.

## Доказательство (`Machine`): [Формальная верификация делителя N_HB = 63 и окон жизни (7:2:1) в Lean 4](../proofs/24a-hydrogen-bond-and-life-windows-lean4.md)

*Lean 4:* [`lean/MtCarrier/ReversibleComputing.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ReversibleComputing.lean) · `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator`

## Доказательство (`Text`): [Вывод делителя N_HB = 63 и трёх фотонных окон жизни](../proofs/24a-hydrogen-bond-and-life-windows-text.md)

*Источник:* [`book/sources/chapters/course/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/06-stage6-biology.tex)

По [11a](../claims/11a-a7-density-ceiling.md "") и [04b](../claims/04b-vacuum-quantum-mu-vac.md "") предельная амплитуда равна $K_P = 64$, а вакуумный пол равен $\mu_{\mathrm{vac}} = 1$, откуда делитель водородной связи составляет $N_{\mathrm{HB}} = 64 - 1 = 63 = 7 \cdot 9$.


Умножение $N_{\mathrm{HB}} = 63$ на инварианты $\{d_{\mathrm{out}}(V), (c_0/c)^2, \mu_{\mathrm{vac}}\} = \{7, 2, 1\}$ для режимов $m_{\mathrm{env}} \in \{-1, 0, +1\}$ даёт безразмерные шаги:


$$
\widehat{\Lambda}_{\mathrm{soft}}^{(-1)} = 7 \cdot 63 = 441, \qquad
\widehat{\Lambda}_{\mathrm{soft}}^{(0)} = 2 \cdot 63 = 126, \qquad
\widehat{\Lambda}_{\mathrm{soft}}^{(+1)} = 1 \cdot 63 = 63.
$$


Для земного режима $m_{\mathrm{env}} = 0$ ($\widehat{\Lambda}_{\mathrm{soft}}^{(0)} = 126$) когерентное деление на число квантов от $N_\varphi = 13$ до $|\triangle| = 8$ даёт границы оптического окна $\widehat{\Lambda}_{13}^{(0)} = 126/13$ и $\widehat{\Lambda}_8^{(0)} = 126/8 = 63/4$. При ридберговском масштабе $\lambda_{\mathrm{Ry}} = 2\pi a_0 \alpha_{\mathrm{fs}}^{-1} \approx 45{,}56335\text{ нм}$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")) они отвечают длинам волн $\frac{126}{13}\,\lambda_{\mathrm{Ry}} \approx 441{,}61\text{ нм}$ и $\frac{63}{4}\,\lambda_{\mathrm{Ry}} \approx 717{,}62\text{ нм}$.

## Следствия

- [Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма](atp-metabolic-quantum-and-metabolite-shells.md)
- [Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы](hydrogen-hyperfine-21cm-radio-markers.md)
- [Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули](singlet-fission-silicon-photovoltaics-128-lock.md)
- [Квант водородной связи и фазовая диаграмма воды](water-hydrogen-bond-phase-diagram.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
