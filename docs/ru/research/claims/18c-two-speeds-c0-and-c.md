# 18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [Тактовая скорость звена c_0 (сорт M)](../definitions/speed-of-light-m.md)
- [Макроскопическая скорость света c (сорт T)](../definitions/speed-of-light-t.md)
- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

## Утверждение

В ГЦК-модели с отношением сфер кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$:

1. тактовая скорость звена $c_0$ в $\mathcal{M}$ ([определение](../definitions/speed-of-light-m.md)) и макроскопическая скорость света $c$ в $\mathcal{T}$ ([определение](../definitions/speed-of-light-t.md)) связаны жёстким геометрическим отношением

    $$
    \frac{c_0}{c} = \frac{1}{\kappa} = \sqrt{2},
    $$

    причём $\kappa$ определяется геометрией $O_2(3)$, а не является свободным параметром;
2. неравенство $c_0 > c$ **не** порождает в $\mathcal{T}$ состояний со сверхсветовой групповой скоростью $v > c$, так как наблюдатель в $\mathcal{T}$ не имеет прямого кинематического доступа к отдельному тактовому звену в $\mathcal{M}$.

## Доказательство (`Machine`): [Машинное доказательство операторного отношения c_0/c (UnifiedOperators.lean)](../proofs/18c-two-speeds-c0-and-c-lean4.md)

*Lean 4:* [`lean/MtCarrier/UnifiedOperators.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/UnifiedOperators.lean) · `quantum_entanglement_c0_causal_holonomy_and_tsirelson_bound`

Формальная верификация операторного тождества `c0OverCSqOp(d) = d - 1` (`c_0^2 / c^2 = 2` при $d = 3$) и запрета сверхсветовой сигнализации (*no-signaling*) по `CatalanLaw`.

## Доказательство (`Text`): [Текстовое доказательство отношения c_0 / c = sqrt(2) и запрета доступа к c_0](../proofs/18c-two-speeds-c0-and-c-text.md)

*Источник:* [`book/sources/chapters/01-carrier/sec-two-c.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/01-carrier/sec-two-c.tex)

1. За один такт $\Delta t$ возмущение в $\mathcal{M}$ переносится по ребровым связям $O_2(3)$ длиной $\sqrt{2}$ (в единицах полуцелочисленной ГЦК-сетки) при радиусе вписанной изотропной сферы $1$, что задаёт отношение радиусов $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$. При сшивке с макроскопическим конусом ([18b](../claims/18b-planck-si-bridge.md)) $c = \kappa\,c_0$, откуда $c_0 / c = \sqrt{2}$.
2. Изотропный электромагнитный фронт, извлекаемый макроприбором после усреднения $\mathcal{B}_N$ на масштабах $\gg \Delta x$, ограничен вписанной сферой и движется со скоростью $c$. Замена $c \mapsto c_0$ при уменьшении масштаба не входит в допустимые проекции $\pi_{\mathcal{M}\to\mathcal{T}}$, поэтому макроскопический наблюдатель остаётся строго внутри светового конуса $c$.

## Следствия (где используется)

- [18d. Эталон секунды дискретной модели без атома цезия-133 и G](18d-second-without-cesium.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md) | [18d. Эталон секунды дискретной модели без атома цезия-133 и G](18d-second-without-cesium.md) →
