# 23b. Запрет частиц тёмной материи (D_dark = 0) и голономное гало 16/3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [22e. Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)

## Утверждение

На дискретном носителе $O_2(3) \times \mathbb{Z}_{512}$:

1. гравитационный знаменатель импеданса $D(x)$ полностью исчерпывается барионным вкладом и калибровочным дефицитом Бома на вакуумном полу $\mu_{\mathrm{vac}} = 1$ ([09a](09a-a5-vacuum-floor.md)), поэтому остаток калибровочно-стерильных частиц тёмной материи тождественно равен нулю ($D_{\mathrm{dark}}(x) \equiv 0$);
2. при $A_{\mathrm{coh}} = 139$ ([22e](22e-coherent-barrier-collapse-139.md)) чистая вакуумная ячейка испытывает ускорение за счёт снижения импеданса, а отношение канальной ёмкости кубооктаэдрального ореола голономии $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2048$ к ёмкости $3\mathrm{D}$-ядра $W_{\mathrm{core}} = d\,Q_\square = 384$ равно:

    $$
    \frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2|\triangle|}{d} = \frac{16}{3} \approx 5{,}333.
    $$

## Доказательство (`Empirical`): [CE-C-02 / CE-C-03: нулевой прогноз частиц тёмной материи и гало 16/3](../proofs/23b-no-dark-matter-and-halo-16-3-experimental.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Критерий фальсификации:* Прямое экспериментальное обнаружение калибровочно-стерильной частицы тёмной материи (mu > 1, delta K_xy = 0), либо выход космологических данных за пределы Omega_halo / Omega_b = 16/3 и eta_B = (45/208) alpha_fs^4.

*Дизайн (DoE):* `observational_cosmology_and_direct_detection`

*Погрешность / мера согласия:* 0.52 sigma (halo), null excess in direct detectors

Модель предсказывает строгое отсутствие калибровочно-стерильных частиц тёмной материи ($N_{\mathrm{DM\text{-}particles}} \equiv 0$) во всех прямых детекторах и воспроизводит по данным Planck 2018 отношение гало к барионам $\Omega_{\mathrm{halo}}/\Omega_b = 16/3 \approx 5{,}333$ (набл.: $5{,}364 \pm 0{,}06$).

## Доказательство (`Machine`): [Формальная верификация запрета тёмной материи и гало 16/3 в Lean 4](../proofs/23b-no-dark-matter-and-halo-16-3-lean4.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean) · `catalan_equivalence_halo_16_3_and_automaton_vacuum_acceleration, no_dark_matter_and_vacuum_holonomy_halo`



## Доказательство (`Text`): [Вывод запрета тёмной материи D_dark = 0 и отношения гало 16/3](../proofs/23b-no-dark-matter-and-halo-16-3-text.md)

*Источник:* [`book/sources/chapters/course/04-stage4-particles-cosmos.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/04-stage4-particles-cosmos.tex)

В $9$-битном регистре $\mathbb{Z}_{512}$ гравитационный знаменатель импеданса $D(x)$ полностью выражается через локальную барионную амплитуду $\mu \ge \mu_{\mathrm{vac}} = 1$ ([09a](../claims/09a-a5-vacuum-floor.md)) и калибровочный дефицит Бома по $12$ рёбрам $O_2(3)$ ([04c](../claims/04c-square-face-l1-identity.md)), не оставляя свободных разрядов для небарионного остатка ($D_{\mathrm{dark}}(x) \equiv 0$).

При когерентном градиенте фаз $A_{\mathrm{coh}} = 139$ ([22e](../claims/22e-coherent-barrier-collapse-139.md)) даже чистая вакуумная ячейка ($\mu = 1$) испытывает снижение импеданса ворот, создавая эффективное гравитационное ускорение.

Полная голономная ёмкость спинорного ореола кубооктаэдра равна $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2 \cdot 8 \cdot 128 = 2048$, а ёмкость $3\mathrm{D}$-ядра равна $W_{\mathrm{core}} = d\,Q_\square = 3 \cdot 128 = 384$. Их отношение даёт:

$$
\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2048}{384} = \frac{16}{3} \approx 5{,}333 \quad (\text{Planck 2018: } 5{,}364 \pm 0{,}06).
$$

## Следствия (где используется)

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [23a. Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](23a-iv263-t2-86-vortex-plaquettes.md) | [23c. Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](23c-baryon-asymmetry-eta-b.md) →
