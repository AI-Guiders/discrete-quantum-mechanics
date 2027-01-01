# Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

## Предпосылки

- [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](../claims/no-sterile-dark-matter-particles.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](../claims/22e-coherent-barrier-collapse-139.md)

При $A_{\mathrm{coh}} = 139$ ([схлопывание барьера](../claims/22e-coherent-barrier-collapse-139.md)) чистая вакуумная ячейка испытывает ускорение за счёт снижения импеданса, а отношение канальной ёмкости кубооктаэдрального ореола голономии $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2048$ к ёмкости $3\mathrm{D}$-ядра $W_{\mathrm{core}} = d\,Q_\square = 384$ равно:

$$
\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2|\triangle|}{d} = \frac{16}{3} \approx 5{,}333.
$$

## Открытый шаг и результаты стендовой 3D-проверки (причина статуса `draft`)

1.  **Геометрическая ревизия объёмов (`ConvexHull` / `Voronoi`):** евклидов объём $1$-тактового кубооктаэдра ребра $a$ равен $V_{\mathrm{cuboct}}(a) = \frac{5\sqrt{2}}{3}a^3$, а объём ромбододекаэдрической ячейки Вороного ГЦК-решётки при том же шаге $a$ равен $V_{\mathrm{Voronoi}}(a) = \frac{a^3}{\sqrt{2}}$, поэтому их истинное отношение объёмов составляет $\frac{V_{\mathrm{cuboct}}}{V_{\mathrm{Voronoi}}} = \frac{10}{3} \approx 3{,}333$, а **не** $16/3$ (отношение $\frac{16}{3}$ имеет объём октаэдра второй сферы $|x|+|y|+|z| \le \sqrt{2}a$ и алгебраическое отношение канальных констант $2048/384$ в `CosmologyHalo.lean`).

2.  **Прямой 3D-эксперимент в `mt_ca.app.lab` (`VOLUME_3P1`):**
    
    - вычитание фона `floor0_planckon - habitat_boil` ($26^3$, $t = 0\dots 52$) подтверждает существование бесчастичного голономного гало Бома на чистом вакуумном полу $\mu = 1$ ($\Delta(\delta K_{\mathrm{vac}}) = +7{,}99 \times 10^5 > 0$ при $b = 0$), а в `universe_iv_carrier_3d` ($36^3$, $t = 64\dots 512$) полный дефицит Бома выходит на вириальное равнораспределение с амплитудным избытком ядра $\delta K_{\mathrm{tot}} / \Delta D_{\mathrm{baryon}} = 0{,}988\dots 0{,}998 \to 1$;
    - однако в планковском объёме $26^3\text{–}36^3$ отношение внешнего вакуумного дефицита ($\mu = 1$) к ядру ($\mu > 1$) мало ($\delta K_{\mathrm{vac}} / \Delta D_{\mathrm{baryon}} \approx 0{,}0028\text{–}0{,}088 \ll 16/3$). Для вывода космологического отношения $\Omega_{\mathrm{halo}}/\Omega_b$ требуется проинтегрировать дальнодействующий $1/r$-хвост фазового градиента в вакууме ($\mu = 1$) до макроскопического радиуса обрезания мёртвой зоны Гейзенберга $|\Phi(R_{\mathrm{halo}})| = 41$.

## Доказательство (`Benchmark`): [CE-C-03: сверка отношения гало 16/3 с данными Planck 2018](../proofs/holonomic-halo-ratio-16-3-experimental.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Критерий фальсификации:* Выход космологических данных за пределы Omega_halo / Omega_b = 16/3.

*Погрешность / мера согласия:* 0.52 sigma

Модель воспроизводит отношение гало к барионам $\Omega_{\mathrm{halo}}/\Omega_b = 16/3 \approx 5{,}333$ против наблюдаемого по данным Planck 2018 значения $5{,}364 \pm 0{,}06$ (отклонение $0{,}52\,\sigma$).

## Доказательство (`Machine`): [Формальная верификация отношения гало 16/3 в Lean 4](../proofs/holonomic-halo-ratio-16-3-lean4.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean) · `catalan_equivalence_halo_16_3_and_automaton_vacuum_acceleration`

## Доказательство (`Text`): [Вывод отношения голономного гало Omega_halo / Omega_b = 16/3](../proofs/holonomic-halo-ratio-16-3-text.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean)

1.  **Параметры оболочки $O_2(3)$:** пространственная размерность $d = 3$, число треугольных граней $|\triangle| = 2^d = 8$, четверть фазового кольца $Q_\square = 128$ ([04c](../claims/04c-square-face-l1-identity.md)).

2.  **Расчёт канальных ёмкостей при когерентном сдвиге $A_{\mathrm{coh}} = 139$** ([22e](../claims/22e-coherent-barrier-collapse-139.md)):
    
    - ёмкость ореола голономии (два направления обхода по каждой из $|\triangle| = 8$ треугольных граней):
        $$W_{\mathrm{halo}} = 2\,|\triangle|\,Q_\square = 2 \cdot 8 \cdot 128 = 2048;$$
    
    - ёмкость $3\mathrm{D}$-ядра (барионные каналы по $d = 3$ осям):
        $$W_{\mathrm{core}} = d\,Q_\square = 3 \cdot 128 = 384.$$

3.  **Отношение (сокращение $Q_\square$):**
    $$\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2\,|\triangle|\,Q_\square}{d\,Q_\square} = \frac{2 \cdot 8}{3} = \frac{16}{3} \approx 5{,}333.$$

4.  **Статус (`draft`):** тождество проверено в `lean/MtCarrier/CosmologyHalo.lean`; космологическое отождествление отношения канальных ёмкостей с наблюдаемым $\Omega_{\mathrm{DM}} / \Omega_b$ требует отдельного вывода из эволюции крупномасштабной структуры.

## Следствия

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
