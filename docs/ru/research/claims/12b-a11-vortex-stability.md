# 12b. Теорема A11: топологическая устойчивость вихрей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)

## Утверждение

Вихревые трубки с ненулевым числом намотки $n_f \in \mathbb{Z}$ топологически устойчивы и не могут «размазываться» непрерывной деформацией ($A_{11}$).

## Доказательство (`Machine`): [Машинное доказательство A11 (HolonomyMaxwell.lean)](../proofs/12b-a11-vortex-stability-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `shared_edge_charge_conservation`

Формальная верификация точного сохранения суммарного заряда $\Delta n_{f_+} + \Delta n_{f_-} = 0$ при перебросе общего ребра $e = f_+ \cap f_-$.

## Доказательство (`Text`): [Текстовое доказательство топологической устойчивости вихрей A11](../proofs/12b-a11-vortex-stability-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По [12a](../claims/12a-a10-flux-quantization.md) число намотки $n_f$ [вихря](../definitions/vortex-m.md) принимает строго целые значения $\mathbb{Z}$.
2. Целочисленный инвариант не способен изменяться малыми подпороговыми сдвигами внутри ячейки: изменение суммарного заряда области возможно исключительно при пересечении её границы вихревой линией (переброс $\Delta_t k_e = \pm 1$ на общем ребре).

## Следствия (где используется)

- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Сверка переброса фазовой ветви k_xy с КХД-инстантонами (ATLAS 3.5 sigma)](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md) | [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md) →
