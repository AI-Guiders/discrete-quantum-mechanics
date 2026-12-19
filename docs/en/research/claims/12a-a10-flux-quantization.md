# 12a. Теорема A10: целочисленное квантование потока и заряда

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](01-no-external-observer.md)
- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Число намотки (сорт M)](../definitions/winding-number-m.md)

## Утверждение

Деление с остатком на $N_{\mathrm{ring}} = 512$ квантует поток через грань и задаёт дискретный закон Гаусса сохранения целочисленного заряда ($A_{10}$).

## Доказательство (`Machine`): [Машинное доказательство A10 (HolonomyMaxwell.lean)](../proofs/12a-a10-flux-quantization-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `plaquette_flux_eq_512_mul_winding, discrete_gauss_cube_divergence_zero`

Формальная верификация тождества $(d_1 A)_f = 512\,n_f$ и дискретного закона Гаусса $\operatorname{div}_{\mathrm{cube}} n_f = 0$ в целых числах (без вещественных чисел и `sorry`).

## Доказательство (`Text`): [Текстовое доказательство квантования потока и закона Гаусса A10](../proofs/12a-a10-flux-quantization-text.md)

*Lean 4:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Целочисленное деление с остатком на $512$ расщепляет кограницу фазы на [связность](../definitions/gauge-connection-m.md) $A_e \in \mathbb{Z}_{512}$ и целое [число намотки](../definitions/winding-number-m.md) $k_e, n_f \in \mathbb{Z}$:

    $$
    (d_0 \varphi)_e = 512\,k_e + A_e, \qquad (d_1 A)_f = 512\,n_f, \qquad \operatorname{div}_{\mathrm{cube}} n_f = 0.
    $$

2. В силу нильпотентности $D_2 D_1 = 0$ ([01](../claims/01-no-external-observer.md)) дивергенция $n_f$ тождественно равна нулю, фиксируя квантование и сохранение топологического заряда.

## Следствия (где используется)

- [12b. Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md)
- [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)
- [12e. Дискретный закон Фарадея на гранях решётки](12e-discrete-faraday-law.md)
- [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md)
- [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Сверка переброса фазовой ветви k_xy с КХД-инстантонами (ATLAS 3.5 sigma)](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md) | [12b. Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md) →
